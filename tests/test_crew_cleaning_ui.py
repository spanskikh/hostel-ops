"""Red-phase tests for FEAT-037 Room & Crew Cleaning UI (CR-053 / AC-06)."""

from __future__ import annotations

import ast
import hashlib
import inspect
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

import duckdb
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st
from pydantic import ValidationError
from starlette.testclient import TestClient

from hostel_ops import room_ui, room_workflow, server
from hostel_ops.room_ui import create_room_app
from hostel_ops.room_workflow import (
    PROPERTY_SUBTYPES,
    ROOM_ROLES,
    ROOM_STATES,
    CapacityCheckResult,
    CleaningCrewAssignment,
    CrewAllocationResult,
    RoomRecord,
    RoomVerificationResult,
    RoomWorkflowSpec,
    build_default_room_spec,
    compile_room_mermaid,
    verify_crew_allocation_z3,
    verify_room_capacity_z3,
    verify_room_workflow_z3,
)

_EXTERNAL_CDN_RE = re.compile(r"(?:https?://|//cdn\.)", re.IGNORECASE)
_SHA256_HEADER_RE = re.compile(r"^%%\s+sha256:\s+[0-9a-f]{64}$")
_EXPECTED_MCP_TOOLS: frozenset[str] = frozenset(
    {
        "audit_hostel_checkin",
        "ingest_operator_checkin_note",
        "mark_bed_cleaned",
    }
)


def _sha256_file(path: Path) -> str:
    """Return hex SHA-256 digest of a file for read-only invariance checks.

    Args:
        path: Path to the file to hash.

    Returns:
        Lowercase 64-character SHA-256 hex digest.
    """
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _seed_room_duckdb(db_path: Path) -> None:
    """Create a minimal room/crew DuckDB fixture for read-only report tests.

    Args:
        db_path: Destination path for the temporary DuckDB database.
    """
    con = duckdb.connect(str(db_path))
    try:
        con.execute(
            "CREATE TABLE room_cleaning_ledger ("
            "room_id VARCHAR, property_id VARCHAR, subtype VARCHAR, "
            "status VARCHAR, bed_count INTEGER, occupied_beds INTEGER, "
            "cleaning_sla_minutes INTEGER, cleaning_elapsed_minutes INTEGER, "
            "maintenance_downtime_minutes INTEGER, "
            "capacity_violation BOOLEAN)"
        )
        con.executemany(
            "INSERT INTO room_cleaning_ledger VALUES "
            "(?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                (
                    "RM-HTL-101",
                    "PROP-HTL-01",
                    "hotel-like",
                    "occupied",
                    2,
                    2,
                    45,
                    30,
                    0,
                    False,
                ),
                (
                    "RM-DRM-201",
                    "PROP-DRM-01",
                    "dormitory",
                    "available_clean",
                    6,
                    0,
                    60,
                    40,
                    0,
                    False,
                ),
                (
                    "RM-APT-301",
                    "PROP-APT-01",
                    "apartment",
                    "out_of_service",
                    4,
                    0,
                    90,
                    0,
                    120,
                    False,
                ),
            ],
        )
    finally:
        con.close()


@pytest.mark.ac("AC-06")
def test_default_room_spec_cyclic_6_states_subtypes_and_mermaid() -> None:
    """Verify cyclic 6-state lifecycle, 5 subtypes, roles, and Mermaid."""
    expected_states = (
        "available_clean",
        "reserved",
        "occupied",
        "vacant_dirty",
        "cleaning_in_progress",
        "out_of_service",
    )
    expected_subtypes = (
        "hotel-like",
        "shelter",
        "dormitory",
        "apartment",
        "cottage",
    )
    expected_roles = (
        "prospective_client",
        "booking_manager",
        "cleaning_manager",
    )
    assert len(ROOM_STATES) == 6
    assert tuple(ROOM_STATES) == expected_states
    assert len(PROPERTY_SUBTYPES) == 5
    assert set(PROPERTY_SUBTYPES) == set(expected_subtypes)
    assert set(ROOM_ROLES) == set(expected_roles)

    spec = build_default_room_spec()
    assert isinstance(spec, RoomWorkflowSpec)
    assert spec.initial_state == "available_clean"
    assert {s.id for s in spec.states} == set(expected_states)
    assert {r.id for r in spec.roles} == set(expected_roles)
    assert {p.subtype for p in spec.properties} == set(expected_subtypes)
    assert {rm.subtype for rm in spec.rooms} == set(expected_subtypes)
    assert len(spec.crew_assignments) >= 2
    assert len(spec.master_data) >= 1

    # INVARIANT: every room and assignment belongs to a declared property.
    declared_props = {p.property_id for p in spec.properties}
    room_prop_map = {rm.room_id: rm.property_id for rm in spec.rooms}
    assert all(rm.property_id in declared_props for rm in spec.rooms)
    for assign in spec.crew_assignments:
        assert assign.property_id in declared_props
        assert room_prop_map[assign.room_id] == assign.property_id

    mmd_first = compile_room_mermaid(spec)
    mmd_second = compile_room_mermaid(spec)
    assert mmd_first == mmd_second
    lines = mmd_first.splitlines()
    assert _SHA256_HEADER_RE.match(lines[0]) is not None
    assert "stateDiagram-v2" in lines
    for state_id in expected_states:
        assert state_id in mmd_first
    assert all(len(line) <= 85 for line in lines)


@pytest.mark.ac("AC-06")
def test_room_spec_strict_validation_and_property_isolation() -> None:
    """Verify extra=forbid, unique IDs, and property_id isolation checks."""
    spec = build_default_room_spec()
    raw = spec.model_dump(mode="python")

    # INVARIANT: extra fields must be rejected by Pydantic extra="forbid".
    bad_extra = dict(raw)
    bad_extra["unexpected_field"] = True
    with pytest.raises(ValidationError):
        RoomWorkflowSpec.model_validate(bad_extra)

    # INVARIANT: duplicate room IDs must fail spec validation.
    bad_dup = spec.model_dump(mode="python")
    bad_dup["rooms"].append(dict(bad_dup["rooms"][0]))
    with pytest.raises(ValidationError):
        RoomWorkflowSpec.model_validate(bad_dup)

    # INVARIANT: cross-property crew assignment must fail isolation check.
    bad_iso = spec.model_dump(mode="python")
    first_room = spec.rooms[0]
    other_prop = next(
        p.property_id
        for p in spec.properties
        if p.property_id != first_room.property_id
    )
    bad_iso["crew_assignments"].append(
        {
            "crew_id": "CREW-CROSS-01",
            "property_id": other_prop,
            "room_id": first_room.room_id,
            "shift_start_min": 600,
            "shift_end_min": 660,
            "brigade_size": 2,
        }
    )
    with pytest.raises(ValidationError):
        RoomWorkflowSpec.model_validate(bad_iso)

    # INVARIANT: invalid property subtype or zero bed_count fails validation.
    with pytest.raises(ValidationError):
        RoomRecord(
            room_id="RM-BAD-01",
            property_id=first_room.property_id,
            subtype="spaceship",  # type: ignore[arg-type]
            bed_count=2,
            current_headcount=0,
            status="available_clean",
            cleaning_sla_minutes=45,
        )

    with pytest.raises(ValidationError):
        RoomRecord(
            room_id="RM-BAD-02",
            property_id=first_room.property_id,
            subtype="hotel-like",
            bed_count=0,
            current_headcount=0,
            status="available_clean",
            cleaning_sla_minutes=45,
        )


@pytest.mark.ac("AC-06")
def test_z3_cyclic_reachability_rbac_capacity_and_crew_invariants() -> None:
    """Verify Z3 cyclic reachability, RBAC, capacity cap, and crew proofs."""
    spec = build_default_room_spec()
    ok = verify_room_workflow_z3(spec)
    assert isinstance(ok, RoomVerificationResult)
    assert ok.sat is True
    assert ok.unsat_cores == []

    # INVARIANT: shallow max_depth fails cyclic reachability (HST-INV-01).
    too_shallow = verify_room_workflow_z3(spec, max_depth=2)
    assert too_shallow.sat is False
    assert len(too_shallow.unsat_cores) >= 1
    assert len(too_shallow.violations) >= 1

    # INVARIANT: irreversible out_of_service lock fails reversibility proof.
    raw_irrev = spec.model_dump(mode="python")
    raw_irrev["transitions"] = [
        t for t in raw_irrev["transitions"] if t["source"] != "out_of_service"
    ]
    irrev_res = verify_room_workflow_z3(
        RoomWorkflowSpec.model_validate(raw_irrev)
    )
    assert irrev_res.sat is False
    assert len(irrev_res.unsat_cores) >= 1

    # INVARIANT: direct check-in from vacant_dirty or out_of_service fails.
    for bad_src in ("vacant_dirty", "out_of_service"):
        raw_dirty = spec.model_dump(mode="python")
        raw_dirty["transitions"].append(
            {
                "id": f"t_illegal_checkin_{bad_src}",
                "source": bad_src,
                "target": "occupied",
                "action": "bypass_checkin",
                "allowed_roles": ["booking_manager"],
            }
        )
        dirty_res = verify_room_workflow_z3(
            RoomWorkflowSpec.model_validate(raw_dirty)
        )
        assert dirty_res.sat is False
        assert len(dirty_res.unsat_cores) >= 1

    # INVARIANT: broken cycle (no cleaning_in_progress -> available_clean).
    raw_broken = spec.model_dump(mode="python")
    raw_broken["transitions"] = [
        t
        for t in raw_broken["transitions"]
        if not (
            t["source"] == "cleaning_in_progress"
            and t["target"] == "available_clean"
        )
    ]
    broken_res = verify_room_workflow_z3(
        RoomWorkflowSpec.model_validate(raw_broken)
    )
    assert broken_res.sat is False
    assert len(broken_res.unsat_cores) >= 1

    # INVARIANT: fail-closed RBAC denies unauthorized roles (HST-INV-02).
    denied_client = verify_room_workflow_z3(
        spec,
        role="prospective_client",
        transition_id="t_reserved_to_occupied",
    )
    assert denied_client.sat is False
    assert len(denied_client.unsat_cores) >= 1

    denied_booking = verify_room_workflow_z3(
        spec,
        role="booking_manager",
        transition_id="t_cleaning_to_available",
    )
    assert denied_booking.sat is False
    assert len(denied_booking.unsat_cores) >= 1

    denied_clean = verify_room_workflow_z3(
        spec,
        role="cleaning_manager",
        transition_id="t_reserved_to_occupied",
    )
    assert denied_clean.sat is False
    assert len(denied_clean.unsat_cores) >= 1

    # INVARIANT: Z3 capacity cap enforces headcount <= bed_count (HST-INV-03).
    room = spec.rooms[0]
    cap_ok = verify_room_capacity_z3(room, room.bed_count)
    assert isinstance(cap_ok, CapacityCheckResult)
    assert cap_ok.sat is True
    assert cap_ok.unsat_cores == []

    cap_over = verify_room_capacity_z3(room, room.bed_count + 1)
    assert cap_over.sat is False
    assert len(cap_over.unsat_cores) >= 1
    assert len(cap_over.violations) >= 1

    # INVARIANT: Z3 crew allocation enforces non-overlap (HST-INV-04).
    crew_ok = verify_crew_allocation_z3(spec.crew_assignments, spec.rooms)
    assert isinstance(crew_ok, CrewAllocationResult)
    assert crew_ok.sat is True
    assert crew_ok.unsat_cores == []

    rm_a = spec.rooms[0]
    rm_b = next(
        (
            r
            for r in spec.rooms[1:]
            if r.property_id == rm_a.property_id
        ),
        rm_a,
    )
    overlapping = [
        CleaningCrewAssignment(
            crew_id="CREW-ALPHA",
            property_id=rm_a.property_id,
            room_id=rm_a.room_id,
            shift_start_min=540,
            shift_end_min=630,
            brigade_size=2,
        ),
        CleaningCrewAssignment(
            crew_id="CREW-ALPHA",
            property_id=rm_b.property_id,
            room_id=rm_b.room_id,
            shift_start_min=600,
            shift_end_min=690,
            brigade_size=2,
        ),
    ]
    crew_overlap = verify_crew_allocation_z3(overlapping, spec.rooms)
    assert crew_overlap.sat is False
    assert len(crew_overlap.unsat_cores) >= 1
    assert len(crew_overlap.violations) >= 1


@pytest.mark.ac("AC-06")
@settings(max_examples=15, deadline=None)
@given(
    bed_count=st.integers(min_value=1, max_value=12),
    headcount=st.integers(min_value=0, max_value=16),
)
def test_hypothesis_z3_capacity_cap_invariant(
    bed_count: int,
    headcount: int,
) -> None:
    """Property: Z3 capacity check is SAT iff 1 <= headcount <= bed_count."""
    room = RoomRecord(
        room_id="RM-HYP-01",
        property_id="PROP-HYP-01",
        subtype="dormitory",
        bed_count=bed_count,
        current_headcount=0,
        status="available_clean",
        cleaning_sla_minutes=45,
    )
    res = verify_room_capacity_z3(room, headcount)
    if 1 <= headcount <= bed_count:
        assert res.sat is True
        assert res.unsat_cores == []
    else:
        assert res.sat is False
        assert len(res.unsat_cores) >= 1


@pytest.mark.ac("AC-06")
@settings(max_examples=15, deadline=None)
@given(
    start_a=st.integers(min_value=0, max_value=600),
    dur_a=st.integers(min_value=15, max_value=120),
    start_b=st.integers(min_value=0, max_value=600),
    dur_b=st.integers(min_value=15, max_value=120),
)
def test_hypothesis_z3_crew_non_overlap_invariant(
    start_a: int,
    dur_a: int,
    start_b: int,
    dur_b: int,
) -> None:
    """Property: Z3 crew check is SAT iff same-crew intervals are disjoint."""
    end_a = start_a + dur_a
    end_b = start_b + dur_b
    rooms = [
        RoomRecord(
            room_id="RM-HYP-A",
            property_id="PROP-HYP-01",
            subtype="hotel-like",
            bed_count=2,
            current_headcount=0,
            status="vacant_dirty",
            cleaning_sla_minutes=45,
        ),
        RoomRecord(
            room_id="RM-HYP-B",
            property_id="PROP-HYP-01",
            subtype="hotel-like",
            bed_count=2,
            current_headcount=0,
            status="vacant_dirty",
            cleaning_sla_minutes=45,
        ),
    ]
    assignments = [
        CleaningCrewAssignment(
            crew_id="CREW-HYP",
            property_id="PROP-HYP-01",
            room_id="RM-HYP-A",
            shift_start_min=start_a,
            shift_end_min=end_a,
            brigade_size=2,
        ),
        CleaningCrewAssignment(
            crew_id="CREW-HYP",
            property_id="PROP-HYP-01",
            room_id="RM-HYP-B",
            shift_start_min=start_b,
            shift_end_min=end_b,
            brigade_size=2,
        ),
    ]
    res = verify_crew_allocation_z3(assignments, rooms)
    disjoint = (end_a <= start_b) or (end_b <= start_a)
    if disjoint:
        assert res.sat is True
        assert res.unsat_cores == []
    else:
        assert res.sat is False
        assert len(res.unsat_cores) >= 1


@pytest.mark.ac("AC-06")
def test_starlette_cyclic_room_flow_maintenance_lock_and_guards() -> None:
    """Verify full cyclic UI flow, out_of_service lock, RBAC, and guards."""
    spec = build_default_room_spec()
    room = spec.rooms[0]
    client = TestClient(create_room_app(spec=spec))

    health = client.get("/health")
    assert health.status_code == 200
    assert health.json()["current_state"] == "available_clean"
    assert health.json()["state_count"] == 6

    assert client.get("/actions").status_code == 400
    client_acts = client.get("/actions", params={"role": "prospective_client"})
    assert client_acts.status_code == 200
    assert len(client_acts.json()["allowed_actions"]) >= 1

    # INVARIANT: unauthorized role fails closed with 403 and zero mutation.
    denied = client.post(
        "/transition",
        json={
            "role": "prospective_client",
            "transition_id": "t_available_to_out_of_service",
            "room_id": room.room_id,
        },
    )
    assert denied.status_code == 403
    denied_body = denied.json()
    assert denied_body["error"] == "FORBIDDEN"
    assert len(denied_body["unsat_cores"]) >= 1
    assert client.get("/health").json()["current_state"] == "available_clean"

    # INVARIANT: headcount > bed_count fails closed (422), zero mutation.
    over_cap = client.post(
        "/transition",
        json={
            "role": "prospective_client",
            "transition_id": "t_available_to_reserved",
            "room_id": room.room_id,
            "headcount": room.bed_count + 2,
        },
    )
    assert over_cap.status_code == 422
    over_body = over_cap.json()
    assert over_body["error"] == "CAPACITY_EXCEEDED"
    assert len(over_body["unsat_cores"]) >= 1
    assert client.get("/health").json()["current_state"] == "available_clean"

    # Full 5-step cyclic loop back to available_clean.
    cycle_steps: list[tuple[dict[str, Any], str]] = [
        (
            {
                "role": "prospective_client",
                "transition_id": "t_available_to_reserved",
                "room_id": room.room_id,
                "headcount": room.bed_count,
            },
            "reserved",
        ),
        (
            {
                "role": "booking_manager",
                "transition_id": "t_reserved_to_occupied",
                "room_id": room.room_id,
                "headcount": room.bed_count,
            },
            "occupied",
        ),
        (
            {
                "role": "booking_manager",
                "transition_id": "t_occupied_to_vacant_dirty",
                "room_id": room.room_id,
            },
            "vacant_dirty",
        ),
        (
            {
                "role": "cleaning_manager",
                "transition_id": "t_vacant_dirty_to_cleaning",
                "room_id": room.room_id,
                "crew_id": "CREW-CYCLE-01",
                "shift_start_min": 800,
                "shift_end_min": 845,
            },
            "cleaning_in_progress",
        ),
        (
            {
                "role": "cleaning_manager",
                "transition_id": "t_cleaning_to_available",
                "room_id": room.room_id,
            },
            "available_clean",
        ),
    ]
    for payload, expected_state in cycle_steps:
        resp = client.post("/transition", json=payload)
        assert resp.status_code == 200, f"Cycle step failed: {resp.text}"
        assert resp.json()["current_state"] == expected_state

    # Reversible out_of_service maintenance lock and recovery to available.
    lock_resp = client.post(
        "/transition",
        json={
            "role": "cleaning_manager",
            "transition_id": "t_available_to_out_of_service",
            "room_id": room.room_id,
        },
    )
    assert lock_resp.status_code == 200
    assert lock_resp.json()["current_state"] == "out_of_service"

    unlock_resp = client.post(
        "/transition",
        json={
            "role": "cleaning_manager",
            "transition_id": "t_out_of_service_to_vacant_dirty",
            "room_id": room.room_id,
        },
    )
    assert unlock_resp.status_code == 200
    assert unlock_resp.json()["current_state"] == "vacant_dirty"

    # INVARIANT: overlapping crew shift fails closed (422), zero mutation.
    crew_conflict = client.post(
        "/transition",
        json={
            "role": "cleaning_manager",
            "transition_id": "t_vacant_dirty_to_cleaning",
            "room_id": room.room_id,
            "crew_id": "CREW-CYCLE-01",
            "shift_start_min": 810,
            "shift_end_min": 860,
        },
    )
    assert crew_conflict.status_code == 422
    conflict_body = crew_conflict.json()
    assert conflict_body["error"] == "CREW_CONFLICT"
    assert len(conflict_body["unsat_cores"]) >= 1
    assert client.get("/health").json()["current_state"] == "vacant_dirty"

    recovery_steps: list[tuple[dict[str, Any], str]] = [
        (
            {
                "role": "cleaning_manager",
                "transition_id": "t_vacant_dirty_to_cleaning",
                "room_id": room.room_id,
                "crew_id": "CREW-CYCLE-01",
                "shift_start_min": 900,
                "shift_end_min": 945,
            },
            "cleaning_in_progress",
        ),
        (
            {
                "role": "cleaning_manager",
                "transition_id": "t_cleaning_to_available",
                "room_id": room.room_id,
            },
            "available_clean",
        ),
    ]
    for payload, expected_state in recovery_steps:
        resp = client.post("/transition", json=payload)
        assert resp.status_code == 200, f"Lock step failed: {resp.text}"
        assert resp.json()["current_state"] == expected_state


@pytest.mark.ac("AC-06")
def test_idempotent_duplicate_transition_replay_and_409_conflict() -> None:
    """Verify duplicate transition replay is idempotent and conflict is 409."""
    spec = build_default_room_spec()
    room = spec.rooms[0]
    client = TestClient(create_room_app(spec=spec))

    payload: dict[str, Any] = {
        "role": "prospective_client",
        "transition_id": "t_available_to_reserved",
        "room_id": room.room_id,
        "headcount": 1,
        "idempotency_key": "idem-room-001",
    }
    first = client.post("/transition", json=payload)
    assert first.status_code == 200
    first_body = first.json()
    assert first_body["current_state"] == "reserved"
    assert first_body["history_count"] == 1
    assert first_body["idempotent_replay"] is False

    # INVARIANT: identical replay must not double-mutate state or history.
    replay = client.post("/transition", json=payload)
    assert replay.status_code == 200
    replay_body = replay.json()
    assert replay_body["current_state"] == "reserved"
    assert replay_body["history_count"] == 1
    assert replay_body["idempotent_replay"] is True

    # INVARIANT: reusing key with mismatched payload returns 409 conflict.
    conflict = client.post(
        "/transition",
        json={
            "role": "booking_manager",
            "transition_id": "t_reserved_to_occupied",
            "room_id": room.room_id,
            "headcount": 1,
            "idempotency_key": "idem-room-001",
        },
    )
    assert conflict.status_code == 409
    assert conflict.json()["error"] == "IDEMPOTENCY_CONFLICT"
    assert client.get("/health").json()["current_state"] == "reserved"


@pytest.mark.ac("AC-06")
def test_zero_cdn_master_data_property_filter_and_readonly_reports(
    tmp_path: Path,
) -> None:
    """Verify zero CDN, property_id isolation filter, and read-only DB."""
    db_file = tmp_path / "rooms.duckdb"
    _seed_room_duckdb(db_file)
    sha_before = _sha256_file(db_file)

    spec = build_default_room_spec()
    target_prop = spec.properties[0].property_id
    client = TestClient(create_room_app(spec=spec, report_db_path=db_file))

    # INVARIANT: write verbs on master-data and reports must return 405.
    assert client.post("/master-data", json={"id": "x"}).status_code == 405
    assert client.delete("/master-data").status_code == 405
    assert client.post("/reports/rooms", json={}).status_code == 405
    assert client.delete("/reports/rooms").status_code == 405

    md_resp = client.get("/master-data")
    assert md_resp.status_code == 200
    md_body = md_resp.json()
    assert md_body["read_only"] is True
    assert len(md_body["properties"]) == 5
    assert len(md_body["rooms"]) >= 5
    assert len(md_body["crew_assignments"]) >= 2

    # Verify property_id filter isolates properties, rooms, and crews.
    iso_resp = client.get(
        "/master-data", params={"property_id": target_prop}
    )
    assert iso_resp.status_code == 200
    iso_body = iso_resp.json()
    assert len(iso_body["properties"]) == 1
    assert iso_body["properties"][0]["property_id"] == target_prop
    assert len(iso_body["rooms"]) >= 1
    assert all(
        r["property_id"] == target_prop for r in iso_body["rooms"]
    )
    assert all(
        c["property_id"] == target_prop
        for c in iso_body["crew_assignments"]
    )

    rep_resp = client.get("/reports/rooms")
    assert rep_resp.status_code == 200
    rep_body = rep_resp.json()
    assert rep_body["read_only_db"] is True
    for key in (
        "total_rooms",
        "by_status",
        "by_subtype",
        "bed_utilization_pct",
        "cleaning_sla_breaches",
        "out_of_service_count",
        "maintenance_downtime_minutes",
    ):
        assert key in rep_body, f"Missing room report metric: {key}"
    assert rep_body["total_rooms"] == 3
    assert rep_body["out_of_service_count"] == 1
    assert rep_body["maintenance_downtime_minutes"] == 120

    # INVARIANT: read_only=True DuckDB read must preserve byte SHA-256.
    assert _sha256_file(db_file) == sha_before

    # INVARIANT: missing DuckDB path must not create a file on disk.
    missing_db = tmp_path / "missing_rooms.duckdb"
    fallback_client = TestClient(create_room_app(report_db_path=missing_db))
    assert fallback_client.get("/reports/rooms").status_code == 200
    assert not missing_db.exists()

    endpoints: tuple[tuple[str, dict[str, str]], ...] = (
        ("/health", {}),
        ("/actions", {"role": "booking_manager"}),
        ("/rbac-matrix", {}),
        ("/rbac-matrix", {"format": "html"}),
        ("/master-data", {}),
        ("/master-data", {"format": "html"}),
        ("/master-data", {"property_id": target_prop, "format": "html"}),
        ("/reports/rooms", {}),
        ("/reports/rooms", {"format": "html"}),
    )
    for path, params in endpoints:
        resp = client.get(path, params=params)
        assert resp.status_code == 200
        assert _EXTERNAL_CDN_RE.search(resp.text) is None, f"CDN in {path}"


@pytest.mark.ac("AC-06")
def test_room_ui_rss_under_250_mb_no_sandbox_init_and_mcp_intact() -> None:
    """Verify RSS < 250 MB, zero sandbox_init imports, and 3 MCP tools."""
    for mod in (room_workflow, room_ui):
        source = Path(inspect.getsourcefile(mod) or "").read_text("utf-8")
        tree = ast.parse(source)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    assert not alias.name.startswith("sandbox_init")
            elif isinstance(node, ast.ImportFrom) and node.module:
                assert not node.module.startswith("sandbox_init")

    # INVARIANT: all 3 existing FastMCP tools in server.py remain unchanged.
    server_src = Path(inspect.getsourcefile(server) or "").read_text("utf-8")
    for tool_name in _EXPECTED_MCP_TOOLS:
        assert f"def {tool_name}(" in server_src

    probe_code = "\n".join(
        (
            "import pathlib, re, resource, sys",
            "from starlette.testclient import TestClient",
            "from hostel_ops.room_ui import create_room_app",
            "client = TestClient(create_room_app())",
            "assert client.get('/health').status_code == 200",
            "r = client.get('/actions?role=booking_manager')",
            "assert r.status_code == 200",
            "assert client.get('/rbac-matrix?format=html').status_code == 200",
            "assert client.get('/master-data?format=html').status_code == 200",
            "assert client.get('/reports/rooms').status_code == 200",
            "proc_status = pathlib.Path('/proc/self/status')",
            "hwm_kb = None",
            "if proc_status.is_file():",
            "    txt = proc_status.read_text()",
            "    m = re.search(r'^VmHWM:\\s+(\\d+)\\s+kB$', txt, re.M)",
            "    hwm_kb = int(m.group(1)) if m else None",
            "if hwm_kb is not None:",
            "    rss_mb = hwm_kb / 1024.0",
            "else:",
            "    raw = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss",
            "    div = (1024.0 ** 2) if sys.platform == 'darwin' else 1024.0",
            "    rss_mb = raw / div",
            "print(f'{rss_mb:.2f}')",
        )
    )
    # WORKAROUND: Linux fork() inherits parent ru_maxrss across execve();
    # reading /proc/self/status VmHWM isolates true child peak RSS.
    out = subprocess.check_output(
        [sys.executable, "-c", probe_code],
        text=True,
    )
    rss_mb = float(out.strip())
    assert 0.0 < rss_mb < 250.0, f"Room UI RSS {rss_mb:.2f} MB >= 250 MB"
