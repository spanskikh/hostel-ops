from pathlib import Path

root = Path(__file__).resolve().parents[2]
(root / "tests/test_bug006_clean_state_gate.py").write_text(
    '''from __future__ import annotations

from hostel_ops.contracts import CheckInEventProposal
from hostel_ops.verifier import verify_checkin_event


def test_db_dirty_state_overrides_caller_clean_claim() -> None:
    proposal = CheckInEventProposal.model_validate({
        "event_id": "evt_bug006_01",
        "guest_name": "Elena Vance",
        "bed_id": "B-102-1",
        "check_in_day": 10,
        "check_out_day": 12,
        "room_status": "CLEAN",
        "ledger_legs": [
            {"account": "CASH_REGISTER", "amount_cents": 9000, "memo": "Cash"},
            {"account": "ACCOMMODATION_REVENUE", "amount_cents": -9000, "memo": "Stay"},
        ],
    })
    verdict = verify_checkin_event(proposal, [], db_room_state="DIRTY")
    assert verdict.status == "UNSAT"
    assert any("db=DIRTY" in item for item in verdict.violations)
''',
    encoding="utf-8",
)
