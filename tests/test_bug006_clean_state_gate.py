from __future__ import annotations

from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from hostel_ops import server
from hostel_ops.cegis import HostelCegisResult
from hostel_ops.contracts import (
    CheckInEventProposal,
    ExistingBooking,
    HostelAuditVerdict,
)
from hostel_ops.verifier import verify_checkin_event


def _base_proposal(bed_id: str = "B-102-1") -> CheckInEventProposal:
    return CheckInEventProposal.model_validate({
        "event_id": "evt_bug006_01",
        "guest_name": "Elena Vance",
        "bed_id": bed_id,
        "check_in_day": 10,
        "check_out_day": 12,
        "room_status": "CLEAN",
        "ledger_legs": [
            {"account": "CASH_REGISTER", "amount_cents": 9000, "memo": "Cash"},
            {"account": "ACCOMMODATION_REVENUE", "amount_cents": -9000, "memo": "Stay"},
        ],
    })


def test_db_dirty_state_overrides_caller_clean_claim() -> None:
    proposal = _base_proposal()
    verdict = verify_checkin_event(proposal, [], db_room_state="DIRTY")
    assert verdict.status == "UNSAT"
    assert "inv_clean" in verdict.unsat_cores
    assert any("db=DIRTY" in item for item in verdict.violations)


def test_bug010_cross_bed_binding_rejected_by_z3() -> None:
    proposal = _base_proposal(bed_id="BED-B2")
    verdict = verify_checkin_event(
        proposal,
        [],
        db_room_state="CLEAN",
        expected_bed_id="BED-A1",
    )
    assert verdict.status == "UNSAT"
    assert verdict.unsat_cores == ["inv_bed_binding"]
    assert any("BED-B2" in item and "BED-A1" in item for item in verdict.violations)


@pytest.mark.asyncio
async def test_bug010_server_ingest_blocks_mismatched_bed_before_commit() -> None:
    spoofed_event = _base_proposal(bed_id="BED-B2")
    fake_verdict = HostelAuditVerdict(
        status="SAT",
        event_id=spoofed_event.event_id,
        total_volume_cents=9000,
    )
    fake_result = HostelCegisResult(
        converged=True,
        iterations=1,
        verdict=fake_verdict,
        event=spoofed_event,
    )

    mock_store = MagicMock()
    mock_store.fetch_bed_state_and_bookings.return_value = ("CLEAN", [])

    with (
        patch.object(server, "HostelClusterStore", return_value=mock_store),
        patch.object(
            server,
            "process_checkin_note",
            new=AsyncMock(return_value=fake_result),
        ),
    ):
        with pytest.raises(ValueError, match="Bed-binding violation"):
            await server.ingest_operator_checkin_note("spoofed note", "BED-A1")

    mock_store.commit_verified_checkin.assert_not_called()
    mock_store.log_audit.assert_not_called()


def test_bug011_extracts_all_minimal_unsat_cores_deterministically() -> None:
    proposal = CheckInEventProposal.model_validate({
        "event_id": "evt_bug011_multi",
        "guest_name": "Clara Novak",
        "bed_id": "BED-B2",
        "check_in_day": 15,
        "check_out_day": 12,
        "room_status": "CLEAN",
        "ledger_legs": [
            {"account": "CASH_REGISTER", "amount_cents": 0, "memo": "Zero debit"},
            {"account": "ACCOMMODATION_REVENUE", "amount_cents": -100, "memo": "Unbal"},
        ],
    })
    existing = [
        ExistingBooking(
            booking_id="bk_existing",
            bed_id="BED-B2",
            check_in_day=10,
            check_out_day=20,
        )
    ]
    verdict = verify_checkin_event(
        proposal,
        existing,
        db_room_state="DIRTY",
        expected_bed_id="BED-A1",
    )
    assert verdict.status == "UNSAT"
    assert verdict.unsat_cores == [
        "inv_balance",
        "inv_volume",
        "inv_clean",
        "inv_interval",
        "inv_bed_binding",
        "inv_overlap_0",
    ]
    assert len(verdict.violations) == len(verdict.unsat_cores)
