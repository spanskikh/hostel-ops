from __future__ import annotations

import z3

from hostel_ops.contracts import (
    CheckInEventProposal,
    ExistingBooking,
    HostelAuditVerdict,
    RoomCleanState,
)


def verify_checkin_event(
    event: CheckInEventProposal,
    existing_bookings: list[ExistingBooking],
    db_room_state: RoomCleanState | None = None,
) -> HostelAuditVerdict:
    """Verify triple-entry balance, interval disjointness, and clean state via Z3."""
    solver = z3.Solver()
    solver.set(unsat_core=True)
    reasons: dict[str, str] = {}

    leg_vars = [z3.Int(f"leg_{i}") for i in range(len(event.ledger_legs))]
    for var, leg in zip(leg_vars, event.ledger_legs, strict=True):
        solver.add(var == leg.amount_cents)
    balance = sum(leg.amount_cents for leg in event.ledger_legs)
    p_bal = z3.Bool("inv_balance")
    reasons["inv_balance"] = f"Triple-entry imbalance: sum(amount_cents)={balance} != 0"
    solver.assert_and_track(z3.Sum(leg_vars) == 0, p_bal)

    positive_volume = sum(max(0, leg.amount_cents) for leg in event.ledger_legs)
    vol_var = z3.Int("positive_volume")
    solver.add(vol_var == positive_volume)
    p_vol = z3.Bool("inv_volume")
    reasons["inv_volume"] = "Zero-volume ledger entry is forbidden"
    solver.assert_and_track(vol_var > 0, p_vol)

    authoritative_state = db_room_state if db_room_state is not None else event.room_status
    is_clean = z3.Bool("room_is_clean")
    both_clean = authoritative_state == "CLEAN" and event.room_status == "CLEAN"
    solver.add(is_clean == z3.BoolVal(both_clean))
    p_clean = z3.Bool("inv_clean")
    reasons["inv_clean"] = (
        f"Housekeeping violation: bed '{event.bed_id}' is {authoritative_state} "
        f"(req={event.room_status})"
    )
    solver.assert_and_track(is_clean, p_clean)

    ci, co = z3.Ints("ci co")
    solver.add(ci == event.check_in_day, co == event.check_out_day)
    p_int = z3.Bool("inv_interval")
    reasons["inv_interval"] = (
        f"Invalid interval: in={event.check_in_day} >= out={event.check_out_day}"
    )
    solver.assert_and_track(ci < co, p_int)

    for idx, b in enumerate(b for b in existing_bookings if b.bed_id == event.bed_id):
        b_ci, b_co = z3.Ints(f"b_ci_{idx} b_co_{idx}")
        solver.add(b_ci == b.check_in_day, b_co == b.check_out_day)
        tag = f"inv_overlap_{idx}"
        reasons[tag] = (
            f"Overbooking conflict on '{event.bed_id}' with '{b.booking_id}' "
            f"[{b.check_in_day}, {b.check_out_day})"
        )
        solver.assert_and_track(z3.Or(co <= b_ci, ci >= b_co), z3.Bool(tag))

    if solver.check() == z3.sat:
        return HostelAuditVerdict(
            status="SAT",
            event_id=event.event_id,
            total_volume_cents=positive_volume,
        )
    violations: list[str] = []
    if balance != 0:
        violations.append(reasons["inv_balance"])
    if positive_volume <= 0:
        violations.append(reasons["inv_volume"])
    if not both_clean:
        violations.append(
            f"Housekeeping violation: bed '{event.bed_id}' is {authoritative_state} "
            f"(db={authoritative_state}, req={event.room_status})"
        )
    if event.check_in_day >= event.check_out_day:
        violations.append(reasons["inv_interval"])
    for idx, b in enumerate(b for b in existing_bookings if b.bed_id == event.bed_id):
        if not (event.check_out_day <= b.check_in_day or event.check_in_day >= b.check_out_day):
            violations.append(reasons[f"inv_overlap_{idx}"])
    return HostelAuditVerdict(
        status="UNSAT",
        event_id=event.event_id,
        total_volume_cents=positive_volume,
        violations=violations,
    )
