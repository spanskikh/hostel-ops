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
    expected_bed_id: str | None = None,
) -> HostelAuditVerdict:
    """Verify ledger balance, volume, interval, clean state, and bed binding via Z3."""
    solver = z3.Solver()
    solver.set(unsat_core=True)

    reasons: dict[str, str] = {}
    order: list[str] = []
    assumptions: list[z3.BoolRef] = []

    def _track(tag: str, expr: z3.BoolRef, reason: str) -> None:
        atom = z3.Bool(tag)
        solver.add(z3.Implies(atom, expr))
        assumptions.append(atom)
        reasons[tag] = reason
        order.append(tag)

    leg_vars = [z3.Int(f"leg_{i}") for i in range(len(event.ledger_legs))]
    for var, leg in zip(leg_vars, event.ledger_legs, strict=True):
        solver.add(var == leg.amount_cents)
    balance = sum(leg.amount_cents for leg in event.ledger_legs)
    _track(
        "inv_balance",
        z3.Sum(leg_vars) == 0,
        f"Triple-entry imbalance: sum(amount_cents)={balance} != 0",
    )

    positive_volume = sum(max(0, leg.amount_cents) for leg in event.ledger_legs)
    vol_var = z3.Int("positive_volume")
    solver.add(vol_var == z3.Sum([z3.If(var > 0, var, 0) for var in leg_vars]))
    _track("inv_volume", vol_var > 0, "Zero-volume ledger entry is forbidden")

    authoritative_state = db_room_state if db_room_state is not None else event.room_status
    db_clean = z3.Bool("db_room_clean")
    req_clean = z3.Bool("req_room_clean")
    solver.add(
        db_clean == z3.BoolVal(authoritative_state == "CLEAN"),
        req_clean == z3.BoolVal(event.room_status == "CLEAN"),
    )
    _track(
        "inv_clean",
        z3.And(db_clean, req_clean),
        (
            f"Housekeeping violation: bed '{event.bed_id}' is {authoritative_state} "
            f"(db={authoritative_state}, req={event.room_status})"
        ),
    )

    ci, co = z3.Ints("ci co")
    solver.add(ci == event.check_in_day, co == event.check_out_day)
    _track(
        "inv_interval",
        ci < co,
        f"Invalid interval: in={event.check_in_day} >= out={event.check_out_day}",
    )

    if expected_bed_id is not None:
        ev_bed = z3.String("event_bed_id")
        exp_bed = z3.String("expected_bed_id")
        solver.add(
            ev_bed == z3.StringVal(event.bed_id),
            exp_bed == z3.StringVal(expected_bed_id),
        )
        _track(
            "inv_bed_binding",
            ev_bed == exp_bed,
            (
                f"Bed-binding violation: event bed '{event.bed_id}' "
                f"!= expected '{expected_bed_id}'"
            ),
        )

    for idx, b in enumerate(b for b in existing_bookings if b.bed_id == event.bed_id):
        b_ci, b_co = z3.Ints(f"b_ci_{idx} b_co_{idx}")
        solver.add(b_ci == b.check_in_day, b_co == b.check_out_day)
        _track(
            f"inv_overlap_{idx}",
            z3.Or(co <= b_ci, ci >= b_co),
            (
                f"Overbooking conflict on '{event.bed_id}' with '{b.booking_id}' "
                f"[{b.check_in_day}, {b.check_out_day})"
            ),
        )

    active = list(assumptions)
    if solver.check(*active) == z3.sat:
        return HostelAuditVerdict(
            status="SAT",
            event_id=event.event_id,
            total_volume_cents=positive_volume,
        )

    found_cores: set[str] = set()
    while True:
        core = {str(atom) for atom in solver.unsat_core()}
        if not core:
            break
        found_cores.update(core)
        active = [atom for atom in active if str(atom) not in core]
        if not active or solver.check(*active) == z3.sat:
            break

    ordered_cores = [tag for tag in order if tag in found_cores]
    violations = [reasons[tag] for tag in ordered_cores]
    return HostelAuditVerdict(
        status="UNSAT",
        event_id=event.event_id,
        total_volume_cents=positive_volume,
        violations=violations,
        unsat_cores=ordered_cores,
    )
