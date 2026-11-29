from __future__ import annotations

import json
from typing import Any

from fastmcp import FastMCP

from hostel_ops.cegis import process_checkin_note
from hostel_ops.contracts import CheckInEventProposal
from hostel_ops.storage import HostelClusterStore
from hostel_ops.verifier import verify_checkin_event

mcp = FastMCP("hostel-ops-ledger")


@mcp.tool()
def audit_hostel_checkin(event_json: dict[str, Any]) -> dict[str, Any]:
    """Verify check-in event and triple-entry legs via Z3 against live PostgreSQL state."""
    event = CheckInEventProposal.model_validate(event_json)
    store = HostelClusterStore()
    store.init_schemas()
    db_state, bookings = store.fetch_bed_state_and_bookings(event.bed_id)
    verdict = verify_checkin_event(
        event,
        bookings,
        db_room_state=db_state,
        expected_bed_id=event.bed_id,
    )
    vol = verdict.total_volume_cents
    store.log_audit(event.event_id, event.bed_id, verdict.status, vol, len(verdict.violations))
    return verdict.model_dump()


@mcp.tool()
async def ingest_operator_checkin_note(note: str, bed_id: str) -> dict[str, Any]:
    """Parse operator check-in note, verify invariants in Z3, and commit to PostgreSQL."""
    store = HostelClusterStore()
    store.init_schemas()
    state, bookings = store.fetch_bed_state_and_bookings(bed_id)
    res = await process_checkin_note(note, bed_id, state, bookings)
    if res.converged and res.event and res.verdict:
        if res.event.bed_id != bed_id:
            msg = (
                f"Bed-binding violation: event bed "
                f"'{res.event.bed_id}' != '{bed_id}'"
            )
            detail_json = json.dumps(
                {
                    "verdict": "UNSAT",
                    "violations": [msg],
                    "unsat_cores": ["inv_bed_binding"],
                },
                sort_keys=True,
            )
            store.log_audit(
                res.event.event_id,
                bed_id,
                "REJECTED",
                res.verdict.total_volume_cents,
                1,
                details=detail_json,
            )
            raise ValueError(msg)
        store.commit_verified_checkin(res.event)
        vol = res.verdict.total_volume_cents
        store.log_audit(res.event.event_id, bed_id, "SAT", vol, 0)
    else:
        event_id = (
            res.verdict.event_id
            if res.verdict is not None
            else (
                res.event.event_id
                if res.event is not None
                else "rejected_unparsed"
            )
        )
        vol = res.verdict.total_volume_cents if res.verdict is not None else 0
        violations = (
            list(res.verdict.violations)
            if res.verdict is not None and res.verdict.violations
            else ["Check-in note rejected: CEGIS failed to converge"]
        )
        unsat_cores = (
            list(res.verdict.unsat_cores) if res.verdict is not None else []
        )
        detail_json = json.dumps(
            {
                "verdict": res.verdict.status if res.verdict is not None else "UNSAT",
                "violations": violations,
                "unsat_cores": unsat_cores,
            },
            sort_keys=True,
        )
        store.log_audit(
            event_id,
            bed_id,
            "REJECTED",
            vol,
            len(violations),
            details=detail_json,
        )
    return {
        "converged": res.converged,
        "iterations": res.iterations,
        "verdict": res.verdict.model_dump() if res.verdict else None,
    }


@mcp.tool()
def mark_bed_cleaned(bed_id: str) -> dict[str, str]:
    """Transition a DIRTY bed back to CLEAN in PostgreSQL after housekeeping."""
    store = HostelClusterStore()
    store.init_schemas()
    new_state = store.complete_housekeeping_cleaning(bed_id)
    return {"bed_id": bed_id, "clean_state": new_state}


if __name__ == "__main__":
    mcp.run(transport="stdio")
