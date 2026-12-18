"""Zero-CDN Starlette UI for cyclic 6-state room and crew ops (FEAT-037)."""

from __future__ import annotations

import html
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, TypeGuard

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import HTMLResponse, JSONResponse, Response
from starlette.routing import Route

from hostel_ops.reporting import compute_room_metrics, export_hostel_report
from hostel_ops.room_workflow import (
    CleaningCrewAssignment,
    RoomRecord,
    RoomWorkflowSpec,
    build_default_room_spec,
    compile_room_mermaid,
    verify_crew_allocation_z3,
    verify_room_capacity_z3,
    verify_room_workflow_z3,
)

_INLINE_CSS = (
    "body{font-family:system-ui,sans-serif;margin:1.5rem;color:#111;}"
    "table{border-collapse:collapse;width:100%;margin-top:1rem;}"
    "th,td{border:1px solid #ccc;padding:0.4rem 0.6rem;text-align:left;}"
    "th{background:#f3f4f6;}pre{background:#f8fafc;padding:0.75rem;}"
)


@dataclass
class _RoomRuntime:
    """In-memory runtime state scoped to one Starlette app instance."""

    spec: RoomWorkflowSpec
    report_db_path: Path | None
    current_state: str
    rooms: dict[str, RoomRecord]
    crew_assignments: list[CleaningCrewAssignment]
    history: list[dict[str, Any]] = field(default_factory=list)
    idempotency: dict[str, tuple[str, dict[str, Any]]] = field(
        default_factory=dict
    )


def _render_html_page(title: str, body_html: str) -> HTMLResponse:
    """Render a zero-CDN self-contained HTML5 page with inline CSS."""
    safe_title = html.escape(title)
    doc = (
        "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>"
        f"<title>{safe_title}</title><style>{_INLINE_CSS}</style>"
        f"</head><body><h1>{safe_title}</h1>{body_html}</body></html>"
    )
    return HTMLResponse(doc)


def _request_fingerprint(payload: dict[str, Any]) -> str:
    """Return canonical JSON fingerprint for idempotency conflict checks."""
    canonical = {
        "role": payload.get("role"),
        "transition_id": payload.get("transition_id"),
        "room_id": payload.get("room_id"),
        "headcount": payload.get("headcount"),
        "crew_id": payload.get("crew_id"),
        "shift_start_min": payload.get("shift_start_min"),
        "shift_end_min": payload.get("shift_end_min"),
        "brigade_size": payload.get("brigade_size"),
    }
    return json.dumps(canonical, sort_keys=True, separators=(",", ":"))


def _is_strict_int(value: object) -> TypeGuard[int]:
    """Return True if value is an int and not a bool."""
    return isinstance(value, int) and not isinstance(value, bool)


def create_room_app(
    spec: RoomWorkflowSpec | None = None,
    report_db_path: Path | str | None = None,
) -> Starlette:
    """Create the zero-CDN Starlette ASGI app for room and crew workflows."""
    active_spec = spec if spec is not None else build_default_room_spec()
    db_path = Path(report_db_path) if report_db_path is not None else None
    runtime = _RoomRuntime(
        spec=active_spec,
        report_db_path=db_path,
        current_state=active_spec.initial_state,
        rooms={rm.room_id: rm for rm in active_spec.rooms},
        crew_assignments=list(active_spec.crew_assignments),
    )
    role_ids = {r.id for r in active_spec.roles}
    trans_map = {t.id: t for t in active_spec.transitions}

    async def health(_request: Request) -> Response:
        return JSONResponse(
            {
                "status": "ok",
                "workflow_id": runtime.spec.workflow_id,
                "current_state": runtime.current_state,
                "state_count": len(runtime.spec.states),
                "history_count": len(runtime.history),
            }
        )

    async def actions(request: Request) -> Response:
        role = request.query_params.get("role", "").strip()
        if not role:
            return JSONResponse(
                {
                    "error": "MISSING_ROLE",
                    "detail": "Query parameter 'role' is required.",
                },
                status_code=400,
            )
        if role not in role_ids:
            return JSONResponse(
                {
                    "error": "UNKNOWN_ROLE",
                    "detail": f"Unknown role: {role}",
                },
                status_code=400,
            )
        allowed = [
            {
                "transition_id": trans.id,
                "action": trans.action,
                "source": trans.source,
                "target": trans.target,
                "requires_capacity_check": trans.requires_capacity_check,
                "requires_crew_check": trans.requires_crew_check,
            }
            for trans in runtime.spec.transitions
            if trans.source == runtime.current_state
            and role in trans.allowed_roles
        ]
        return JSONResponse(
            {
                "role": role,
                "current_state": runtime.current_state,
                "allowed_actions": allowed,
            }
        )

    async def transition(request: Request) -> Response:
        try:
            raw_body = await request.json()
        except Exception:
            return JSONResponse(
                {"error": "INVALID_JSON", "detail": "Malformed JSON body."},
                status_code=400,
            )
        if not isinstance(raw_body, dict):
            return JSONResponse(
                {"error": "INVALID_BODY", "detail": "JSON object required."},
                status_code=400,
            )

        idem_key = raw_body.get("idempotency_key")
        fingerprint = _request_fingerprint(raw_body)
        if isinstance(idem_key, str) and idem_key:
            cached = runtime.idempotency.get(idem_key)
            if cached is not None:
                prev_fp, prev_resp = cached
                if prev_fp == fingerprint:
                    replay_body = dict(prev_resp)
                    replay_body["idempotent_replay"] = True
                    return JSONResponse(replay_body, status_code=200)
                return JSONResponse(
                    {
                        "error": "IDEMPOTENCY_CONFLICT",
                        "idempotency_key": idem_key,
                        "detail": "Key reused with different payload.",
                    },
                    status_code=409,
                )

        role = raw_body.get("role")
        transition_id = raw_body.get("transition_id")
        if not isinstance(role, str) or not isinstance(transition_id, str):
            return JSONResponse(
                {
                    "error": "MISSING_FIELDS",
                    "detail": "Fields 'role' and 'transition_id' required.",
                },
                status_code=400,
            )

        rbac_res = verify_room_workflow_z3(
            runtime.spec,
            role=role,
            transition_id=transition_id,
        )
        if not rbac_res.sat:
            return JSONResponse(
                {
                    "error": "FORBIDDEN",
                    "role": role,
                    "transition_id": transition_id,
                    "unsat_cores": rbac_res.unsat_cores,
                    "violations": rbac_res.violations,
                },
                status_code=403,
            )

        trans = trans_map[transition_id]
        if trans.source != runtime.current_state:
            return JSONResponse(
                {
                    "error": "INVALID_STATE_TRANSITION",
                    "current_state": runtime.current_state,
                    "expected_source": trans.source,
                },
                status_code=409,
            )

        room_id = raw_body.get("room_id")
        if isinstance(room_id, str) and room_id:
            room = runtime.rooms.get(room_id)
            if room is None:
                return JSONResponse(
                    {"error": "ROOM_NOT_FOUND", "room_id": room_id},
                    status_code=404,
                )
        else:
            room = next(iter(runtime.rooms.values()))

        new_headcount = room.current_headcount
        if trans.requires_capacity_check or "headcount" in raw_body:
            raw_hc = raw_body.get("headcount")
            if raw_hc is None:
                req_hc = max(1, room.current_headcount)
            elif _is_strict_int(raw_hc):
                req_hc = int(raw_hc)
            else:
                return JSONResponse(
                    {
                        "error": "INVALID_HEADCOUNT",
                        "detail": "'headcount' must be an integer.",
                    },
                    status_code=400,
                )
            cap_res = verify_room_capacity_z3(room, req_hc)
            if not cap_res.sat:
                return JSONResponse(
                    {
                        "error": "CAPACITY_EXCEEDED",
                        "room_id": room.room_id,
                        "bed_count": room.bed_count,
                        "requested_headcount": req_hc,
                        "unsat_cores": cap_res.unsat_cores,
                        "violations": cap_res.violations,
                    },
                    status_code=422,
                )
            new_headcount = req_hc

        new_assignment: CleaningCrewAssignment | None = None
        if trans.requires_crew_check and "crew_id" in raw_body:
            raw_crew = raw_body.get("crew_id")
            raw_start = raw_body.get("shift_start_min")
            raw_end = raw_body.get("shift_end_min")
            raw_size = raw_body.get("brigade_size", 2)
            if (
                not isinstance(raw_crew, str)
                or not raw_crew.strip()
                or not _is_strict_int(raw_start)
                or not _is_strict_int(raw_end)
                or not _is_strict_int(raw_size)
                or int(raw_start) < 0
                or int(raw_end) <= int(raw_start)
                or int(raw_size) < 1
            ):
                return JSONResponse(
                    {
                        "error": "INVALID_CREW_PAYLOAD",
                        "detail": "Valid crew_id and shift window required.",
                    },
                    status_code=400,
                )
            candidate = CleaningCrewAssignment(
                crew_id=raw_crew.strip(),
                property_id=room.property_id,
                room_id=room.room_id,
                shift_start_min=int(raw_start),
                shift_end_min=int(raw_end),
                brigade_size=int(raw_size),
            )
            crew_res = verify_crew_allocation_z3(
                [*runtime.crew_assignments, candidate],
                list(runtime.rooms.values()),
            )
            if not crew_res.sat:
                return JSONResponse(
                    {
                        "error": "CREW_CONFLICT",
                        "room_id": room.room_id,
                        "crew_id": candidate.crew_id,
                        "unsat_cores": crew_res.unsat_cores,
                        "violations": crew_res.violations,
                    },
                    status_code=422,
                )
            new_assignment = candidate

        prev_state = runtime.current_state
        runtime.current_state = trans.target

        if trans.target in {
            "vacant_dirty",
            "cleaning_in_progress",
            "available_clean",
            "out_of_service",
        }:
            new_headcount = 0

        updated_room = room.model_copy(
            update={
                "status": runtime.current_state,
                "current_headcount": new_headcount,
            }
        )
        runtime.rooms[room.room_id] = updated_room
        if new_assignment is not None:
            runtime.crew_assignments.append(new_assignment)

        event = {
            "previous_state": prev_state,
            "current_state": runtime.current_state,
            "transition_id": trans.id,
            "action": trans.action,
            "role": role,
            "room_id": room.room_id,
            "property_id": room.property_id,
        }
        runtime.history.append(event)

        resp_body: dict[str, Any] = {
            "previous_state": prev_state,
            "current_state": runtime.current_state,
            "transition_id": trans.id,
            "action": trans.action,
            "role": role,
            "room_id": room.room_id,
            "property_id": room.property_id,
            "history_count": len(runtime.history),
            "idempotent_replay": False,
        }
        if isinstance(idem_key, str) and idem_key:
            runtime.idempotency[idem_key] = (fingerprint, dict(resp_body))
        return JSONResponse(resp_body, status_code=200)

    async def rbac_matrix(request: Request) -> Response:
        matrix_rows = [
            {
                "transition_id": t.id,
                "source": t.source,
                "target": t.target,
                "action": t.action,
                "allowed_roles": list(t.allowed_roles),
                "requires_capacity_check": t.requires_capacity_check,
                "requires_crew_check": t.requires_crew_check,
            }
            for t in runtime.spec.transitions
        ]
        mermaid = compile_room_mermaid(runtime.spec)
        if request.query_params.get("format") == "html":
            rows_html = "".join(
                "<tr>"
                f"<td>{html.escape(t.id)}</td>"
                f"<td>{html.escape(t.source)}</td>"
                f"<td>{html.escape(t.target)}</td>"
                f"<td>{html.escape(t.action)}</td>"
                f"<td>{html.escape(', '.join(t.allowed_roles))}</td>"
                "</tr>"
                for t in runtime.spec.transitions
            )
            body = (
                "<table><thead><tr><th>Transition</th><th>Source</th>"
                "<th>Target</th><th>Action</th><th>Roles</th></tr></thead>"
                f"<tbody>{rows_html}</tbody></table>"
                f"<h2>Workflow Mermaid</h2><pre>{html.escape(mermaid)}</pre>"
            )
            return _render_html_page("Room & Crew RBAC Matrix", body)

        return JSONResponse(
            {
                "workflow_id": runtime.spec.workflow_id,
                "roles": [r.model_dump(mode="json") for r in runtime.spec.roles],
                "states": [
                    s.model_dump(mode="json") for s in runtime.spec.states
                ],
                "matrix": matrix_rows,
                "mermaid": mermaid,
            }
        )

    async def master_data(request: Request) -> Response:
        prop_filter = request.query_params.get("property_id", "").strip()
        props = list(runtime.spec.properties)
        rooms = list(runtime.rooms.values())
        crews = list(runtime.crew_assignments)

        if prop_filter:
            props = [p for p in props if p.property_id == prop_filter]
            rooms = [r for r in rooms if r.property_id == prop_filter]
            crews = [c for c in crews if c.property_id == prop_filter]

        if request.query_params.get("format") == "html":
            rows_html = "".join(
                "<tr>"
                f"<td>{html.escape(r.room_id)}</td>"
                f"<td>{html.escape(r.property_id)}</td>"
                f"<td>{html.escape(r.subtype)}</td>"
                f"<td>{r.bed_count}</td>"
                f"<td>{html.escape(r.status)}</td>"
                "</tr>"
                for r in rooms
            )
            body = (
                "<p>Read-only room and property master data.</p>"
                "<table><thead><tr><th>Room</th><th>Property</th>"
                "<th>Subtype</th><th>Beds</th><th>Status</th></tr></thead>"
                f"<tbody>{rows_html}</tbody></table>"
            )
            return _render_html_page("Hostel Room Master Data", body)

        return JSONResponse(
            {
                "read_only": True,
                "property_id_filter": prop_filter or None,
                "properties": [p.model_dump(mode="json") for p in props],
                "rooms": [r.model_dump(mode="json") for r in rooms],
                "crew_assignments": [c.model_dump(mode="json") for c in crews],
                "master_data": [
                    m.model_dump(mode="json") for m in runtime.spec.master_data
                ],
            }
        )

    async def room_reports(request: Request) -> Response:
        if runtime.report_db_path is not None:
            report = export_hostel_report(runtime.report_db_path)
        else:
            mem_rows = [
                {
                    "room_id": r.room_id,
                    "property_id": r.property_id,
                    "subtype": r.subtype,
                    "status": r.status,
                    "bed_count": r.bed_count,
                    "occupied_beds": r.current_headcount,
                    "cleaning_sla_minutes": r.cleaning_sla_minutes,
                    "cleaning_elapsed_minutes": 0,
                    "maintenance_downtime_minutes": 0,
                    "capacity_violation": r.current_headcount > r.bed_count,
                }
                for r in runtime.rooms.values()
            ]
            metrics = compute_room_metrics(mem_rows)
            report = export_hostel_report(room_snapshot=metrics)

        payload: dict[str, Any] = {
            "read_only_db": True,
            "schema_version": report.schema_version,
            "repo": report.repo,
            "domain": report.domain,
            "generated_at_utc": report.generated_at_utc,
            "status": report.status,
            "alerts": list(report.alerts),
            **report.metrics,
        }

        if request.query_params.get("format") == "html":
            rows_html = "".join(
                "<tr>"
                f"<td>{html.escape(str(k))}</td>"
                f"<td>{html.escape(str(v))}</td>"
                "</tr>"
                for k, v in report.metrics.items()
            )
            body = (
                f"<p>Status: {html.escape(report.status)}</p>"
                "<table><thead><tr><th>Metric</th><th>Value</th></tr></thead>"
                f"<tbody>{rows_html}</tbody></table>"
            )
            return _render_html_page("Hostel Room & Cleaning Report", body)

        return JSONResponse(payload)

    routes = [
        Route("/health", health, methods=["GET"]),
        Route("/actions", actions, methods=["GET"]),
        Route("/transition", transition, methods=["POST"]),
        Route("/rbac-matrix", rbac_matrix, methods=["GET"]),
        Route("/master-data", master_data, methods=["GET"]),
        Route("/reports/rooms", room_reports, methods=["GET"]),
    ]
    return Starlette(routes=routes)
