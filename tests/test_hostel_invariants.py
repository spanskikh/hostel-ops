from __future__ import annotations

from hypothesis import given, settings
from hypothesis import strategies as st

from hostel_ops.contracts import (
    CheckInEventProposal,
    ExistingBooking,
    LedgerLeg,
    RoomCleanState,
)
from hostel_ops.verifier import verify_checkin_event

ROOM_STATES: tuple[RoomCleanState, ...] = ("CLEAN", "DIRTY", "MAINTENANCE")


def test_blocks_dirty_room_overbooking_and_imbalance() -> None:
    bad_event = CheckInEventProposal(
        event_id="evt_bad",
        guest_name="Test Guest",
        bed_id="B-101-1",
        check_in_day=10,
        check_out_day=14,
        room_status="DIRTY",
        ledger_legs=[
            LedgerLeg(account="CASH_REGISTER", amount_cents=10000, memo="Cash"),
            LedgerLeg(account="ACCOMMODATION_REVENUE", amount_cents=-9500, memo="Short by 5 EUR"),
        ],
    )
    existing = [
        ExistingBooking(booking_id="b_prev", bed_id="B-101-1", check_in_day=12, check_out_day=15)
    ]
    verdict = verify_checkin_event(bad_event, existing)
    assert verdict.status == "UNSAT"
    assert verdict.unsat_cores == ["inv_balance", "inv_clean", "inv_overlap_0"]
    assert any("imbalance" in v for v in verdict.violations)
    assert any("DIRTY" in v for v in verdict.violations)
    assert any("Overbooking" in v for v in verdict.violations)


@settings(max_examples=80, deadline=None)
@given(
    amount=st.integers(min_value=100, max_value=100_000),
    new_ci=st.integers(min_value=1, max_value=20),
    stay_len=st.integers(min_value=1, max_value=7),
)
def test_property_z3_enforces_disjoint_intervals_and_zero_sum(
    amount: int, new_ci: int, stay_len: int
) -> None:
    new_co = new_ci + stay_len
    existing = [
        ExistingBooking(booking_id="b_locked", bed_id="B-1", check_in_day=10, check_out_day=15)
    ]
    event = CheckInEventProposal(
        event_id="evt_prop",
        guest_name="Guest",
        bed_id="B-1",
        check_in_day=new_ci,
        check_out_day=new_co,
        room_status="CLEAN",
        ledger_legs=[
            LedgerLeg(account="CASH_REGISTER", amount_cents=amount, memo="Debit"),
            LedgerLeg(account="ACCOMMODATION_REVENUE", amount_cents=-amount, memo="Credit"),
        ],
    )
    verdict = verify_checkin_event(event, existing, expected_bed_id="B-1")
    disjoint = (new_co <= 10) or (new_ci >= 15)
    assert (verdict.status == "SAT") is disjoint
    if disjoint:
        assert verdict.unsat_cores == []
    else:
        assert verdict.unsat_cores == ["inv_overlap_0"]


@settings(max_examples=80, deadline=None)
@given(
    amount=st.integers(min_value=0, max_value=50_000),
    imbalance=st.integers(min_value=-5_000, max_value=5_000),
)
def test_property_z3_fuzzes_ledger_imbalance_and_zero_volume(
    amount: int, imbalance: int
) -> None:
    legs = [
        LedgerLeg(account="CASH_REGISTER", amount_cents=amount, memo="Debit"),
        LedgerLeg(
            account="ACCOMMODATION_REVENUE",
            amount_cents=-amount + imbalance,
            memo="Credit",
        ),
    ]
    event = CheckInEventProposal(
        event_id="evt_fuzz_ledger",
        guest_name="Guest",
        bed_id="B-1",
        check_in_day=20,
        check_out_day=22,
        room_status="CLEAN",
        ledger_legs=legs,
    )
    verdict = verify_checkin_event(event, [], db_room_state="CLEAN", expected_bed_id="B-1")
    pos_vol = sum(max(0, leg.amount_cents) for leg in legs)
    expected_cores: list[str] = []
    if imbalance != 0:
        expected_cores.append("inv_balance")
    if pos_vol <= 0:
        expected_cores.append("inv_volume")

    assert verdict.unsat_cores == expected_cores
    assert (verdict.status == "SAT") is (not expected_cores)


@settings(max_examples=80, deadline=None)
@given(
    ci=st.integers(min_value=1, max_value=20),
    co=st.integers(min_value=2, max_value=22),
    req_state=st.sampled_from(ROOM_STATES),
    db_state=st.sampled_from(ROOM_STATES),
    same_bed=st.booleans(),
)
def test_property_z3_fuzzes_intervals_room_states_and_bed_binding(
    ci: int,
    co: int,
    req_state: RoomCleanState,
    db_state: RoomCleanState,
    same_bed: bool,
) -> None:
    expected_bed = "B-1"
    event_bed = expected_bed if same_bed else "B-2"
    event = CheckInEventProposal(
        event_id="evt_fuzz_state",
        guest_name="Guest",
        bed_id=event_bed,
        check_in_day=ci,
        check_out_day=co,
        room_status=req_state,
        ledger_legs=[
            LedgerLeg(account="CASH_REGISTER", amount_cents=5000, memo="Debit"),
            LedgerLeg(account="ACCOMMODATION_REVENUE", amount_cents=-5000, memo="Credit"),
        ],
    )
    verdict = verify_checkin_event(
        event,
        [],
        db_room_state=db_state,
        expected_bed_id=expected_bed,
    )
    expected_cores: list[str] = []
    if not (db_state == "CLEAN" and req_state == "CLEAN"):
        expected_cores.append("inv_clean")
    if ci >= co:
        expected_cores.append("inv_interval")
    if not same_bed:
        expected_cores.append("inv_bed_binding")

    assert verdict.unsat_cores == expected_cores
    assert (verdict.status == "SAT") is (not expected_cores)
