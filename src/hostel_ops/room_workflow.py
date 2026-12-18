"""Standalone cyclic 6-state room lifecycle and Z3 verifiers (FEAT-037)."""

from __future__ import annotations

import hashlib
from collections.abc import Sequence
from typing import Literal, Self

import z3
from pydantic import BaseModel, ConfigDict, Field, model_validator

ROOM_STATES: tuple[str, ...] = (
    "available_clean",
    "reserved",
    "occupied",
    "vacant_dirty",
    "cleaning_in_progress",
    "out_of_service",
)

PROPERTY_SUBTYPES: tuple[str, ...] = (
    "hotel-like",
    "shelter",
    "dormitory",
    "apartment",
    "cottage",
)

ROOM_ROLES: tuple[str, ...] = (
    "prospective_client",
    "booking_manager",
    "cleaning_manager",
)

PropertySubtype = Literal[
    "hotel-like",
    "shelter",
    "dormitory",
    "apartment",
    "cottage",
]


class RoomStateSpec(BaseModel):
    """Frozen workflow state definition for the cyclic room lifecycle."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str = Field(min_length=1, max_length=64)
    label: str = Field(min_length=1, max_length=128)
    is_maintenance: bool = False


class RoomRoleSpec(BaseModel):
    """Frozen RBAC role definition for room and cleaning transitions."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str = Field(min_length=1, max_length=64)
    label: str = Field(min_length=1, max_length=128)
    description: str = Field(default="", max_length=256)


class RoomTransitionSpec(BaseModel):
    """Frozen state transition edge with RBAC and guard metadata."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str = Field(min_length=1, max_length=64)
    source: str = Field(min_length=1, max_length=64)
    target: str = Field(min_length=1, max_length=64)
    action: str = Field(min_length=1, max_length=64)
    allowed_roles: list[str] = Field(min_length=1)
    requires_capacity_check: bool = False
    requires_crew_check: bool = False


class PropertyRecord(BaseModel):
    """Frozen hospitality property master record."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    property_id: str = Field(min_length=1, max_length=64)
    name: str = Field(min_length=1, max_length=128)
    subtype: PropertySubtype
    location: str = Field(default="", max_length=128)


class RoomRecord(BaseModel):
    """Frozen room record bound to a property_id and bed capacity cap."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    room_id: str = Field(min_length=1, max_length=64)
    property_id: str = Field(min_length=1, max_length=64)
    subtype: PropertySubtype
    bed_count: int = Field(ge=1)
    current_headcount: int = Field(default=0, ge=0)
    status: str = Field(min_length=1, max_length=64)
    cleaning_sla_minutes: int = Field(default=45, ge=1)


class CleaningCrewAssignment(BaseModel):
    """Frozen cleaning brigade shift assignment bound to one room."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    crew_id: str = Field(min_length=1, max_length=64)
    property_id: str = Field(min_length=1, max_length=64)
    room_id: str = Field(min_length=1, max_length=64)
    shift_start_min: int = Field(ge=0)
    shift_end_min: int = Field(ge=1)
    brigade_size: int = Field(default=1, ge=1)

    @model_validator(mode="after")
    def _validate_shift_window(self) -> Self:
        """Ensure shift_end_min strictly exceeds shift_start_min."""
        if self.shift_end_min <= self.shift_start_min:
            msg = "shift_end_min must be greater than shift_start_min."
            raise ValueError(msg)
        return self


class RoomMasterDataEntry(BaseModel):
    """Frozen read-only reference catalog entry for the room UI."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    id: str = Field(min_length=1, max_length=64)
    category: str = Field(min_length=1, max_length=64)
    label: str = Field(min_length=1, max_length=128)
    value: str = Field(min_length=1, max_length=256)


class RoomWorkflowSpec(BaseModel):
    """Frozen cyclic 6-state room and cleaning crew workflow spec."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    workflow_id: str = Field(
        default="hostel-room-crew-lifecycle",
        min_length=1,
        max_length=64,
    )
    initial_state: str = Field(
        default="available_clean",
        min_length=1,
        max_length=64,
    )
    states: list[RoomStateSpec] = Field(min_length=1)
    roles: list[RoomRoleSpec] = Field(min_length=1)
    transitions: list[RoomTransitionSpec] = Field(min_length=1)
    properties: list[PropertyRecord] = Field(min_length=1)
    rooms: list[RoomRecord] = Field(min_length=1)
    crew_assignments: list[CleaningCrewAssignment] = Field(
        default_factory=list
    )
    master_data: list[RoomMasterDataEntry] = Field(min_length=1)

    @model_validator(mode="after")
    def _validate_integrity(self) -> Self:
        """Enforce unique IDs, valid refs, and property_id isolation."""
        _assert_unique_ids([s.id for s in self.states], "states")
        _assert_unique_ids([r.id for r in self.roles], "roles")
        _assert_unique_ids([t.id for t in self.transitions], "transitions")
        _assert_unique_ids(
            [p.property_id for p in self.properties], "properties"
        )
        _assert_unique_ids([rm.room_id for rm in self.rooms], "rooms")
        _assert_unique_ids([m.id for m in self.master_data], "master_data")

        state_ids = {s.id for s in self.states}
        role_ids = {r.id for r in self.roles}
        prop_ids = {p.property_id for p in self.properties}
        room_map = {rm.room_id: rm for rm in self.rooms}

        if self.initial_state not in state_ids:
            msg = f"Unknown initial_state: {self.initial_state}"
            raise ValueError(msg)

        for trans in self.transitions:
            if trans.source not in state_ids or trans.target not in state_ids:
                msg = f"Transition {trans.id} references unknown state."
                raise ValueError(msg)
            for role in trans.allowed_roles:
                if role not in role_ids:
                    msg = f"Transition {trans.id} references unknown role."
                    raise ValueError(msg)

        for rm in self.rooms:
            if rm.property_id not in prop_ids:
                msg = (
                    f"Room {rm.room_id} references unknown property "
                    f"{rm.property_id}."
                )
                raise ValueError(msg)
            if rm.status not in state_ids:
                msg = f"Room {rm.room_id} references unknown status."
                raise ValueError(msg)

        for assign in self.crew_assignments:
            if assign.property_id not in prop_ids:
                msg = (
                    f"Crew {assign.crew_id} references unknown property "
                    f"{assign.property_id}."
                )
                raise ValueError(msg)
            room = room_map.get(assign.room_id)
            if room is None:
                msg = (
                    f"Crew {assign.crew_id} references unknown room "
                    f"{assign.room_id}."
                )
                raise ValueError(msg)
            if room.property_id != assign.property_id:
                msg = (
                    f"Property isolation breach: crew {assign.crew_id} "
                    f"in {assign.property_id} assigned to room "
                    f"{assign.room_id} in {room.property_id}."
                )
                raise ValueError(msg)

        return self


class RoomVerificationResult(BaseModel):
    """Z3 verification verdict for cyclic room workflow and RBAC proofs."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    sat: bool
    unsat_cores: list[str] = Field(default_factory=list)
    violations: list[str] = Field(default_factory=list)
    checked_invariants: list[str] = Field(default_factory=list)


class CapacityCheckResult(BaseModel):
    """Z3 verification verdict for room headcount <= bed_count cap."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    sat: bool
    room_id: str
    bed_count: int
    requested_headcount: int
    unsat_cores: list[str] = Field(default_factory=list)
    violations: list[str] = Field(default_factory=list)


class CrewAllocationResult(BaseModel):
    """Z3 verification verdict for cleaning crew non-overlap allocation."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    sat: bool
    unsat_cores: list[str] = Field(default_factory=list)
    violations: list[str] = Field(default_factory=list)


def _assert_unique_ids(ids: list[str], field_name: str) -> None:
    """Raise ValueError when a collection contains duplicate identifiers."""
    seen: set[str] = set()
    for item in ids:
        if item in seen:
            msg = f"Duplicate ID '{item}' in {field_name}."
            raise ValueError(msg)
        seen.add(item)


def build_default_room_spec() -> RoomWorkflowSpec:
    """Construct the canonical cyclic 6-state room and crew workflow."""
    states = [
        RoomStateSpec(id="available_clean", label="Available Clean"),
        RoomStateSpec(id="reserved", label="Reserved"),
        RoomStateSpec(id="occupied", label="Occupied"),
        RoomStateSpec(id="vacant_dirty", label="Vacant Dirty"),
        RoomStateSpec(
            id="cleaning_in_progress", label="Cleaning In Progress"
        ),
        RoomStateSpec(
            id="out_of_service",
            label="Out Of Service",
            is_maintenance=True,
        ),
    ]
    roles = [
        RoomRoleSpec(
            id="prospective_client",
            label="Prospective Client",
            description="Reserves clean rooms within bed capacity limits.",
        ),
        RoomRoleSpec(
            id="booking_manager",
            label="Booking Manager",
            description="Manages guest check-in and check-out operations.",
        ),
        RoomRoleSpec(
            id="cleaning_manager",
            label="Cleaning Manager",
            description="Dispatches crews and manages maintenance locks.",
        ),
    ]
    transitions = [
        RoomTransitionSpec(
            id="t_available_to_reserved",
            source="available_clean",
            target="reserved",
            action="reserve_room",
            allowed_roles=["prospective_client", "booking_manager"],
            requires_capacity_check=True,
        ),
        RoomTransitionSpec(
            id="t_reserved_to_occupied",
            source="reserved",
            target="occupied",
            action="check_in_guest",
            allowed_roles=["booking_manager"],
            requires_capacity_check=True,
        ),
        RoomTransitionSpec(
            id="t_occupied_to_vacant_dirty",
            source="occupied",
            target="vacant_dirty",
            action="check_out_guest",
            allowed_roles=["booking_manager"],
        ),
        RoomTransitionSpec(
            id="t_vacant_dirty_to_cleaning",
            source="vacant_dirty",
            target="cleaning_in_progress",
            action="start_cleaning",
            allowed_roles=["cleaning_manager"],
            requires_crew_check=True,
        ),
        RoomTransitionSpec(
            id="t_cleaning_to_available",
            source="cleaning_in_progress",
            target="available_clean",
            action="complete_cleaning",
            allowed_roles=["cleaning_manager"],
        ),
        RoomTransitionSpec(
            id="t_available_to_out_of_service",
            source="available_clean",
            target="out_of_service",
            action="lock_maintenance",
            allowed_roles=["cleaning_manager"],
        ),
        RoomTransitionSpec(
            id="t_out_of_service_to_vacant_dirty",
            source="out_of_service",
            target="vacant_dirty",
            action="release_maintenance",
            allowed_roles=["cleaning_manager"],
        ),
    ]
    properties = [
        PropertyRecord(
            property_id="PROP-HTL-01",
            name="Harbor View Hotel",
            subtype="hotel-like",
            location="Hamburg",
        ),
        PropertyRecord(
            property_id="PROP-SHL-01",
            name="Alpine Trail Shelter",
            subtype="shelter",
            location="Garmisch",
        ),
        PropertyRecord(
            property_id="PROP-DRM-01",
            name="Central Youth Dorm",
            subtype="dormitory",
            location="Berlin",
        ),
        PropertyRecord(
            property_id="PROP-APT-01",
            name="Riverfront Lofts",
            subtype="apartment",
            location="Munich",
        ),
        PropertyRecord(
            property_id="PROP-COT-01",
            name="Pinewood Cottages",
            subtype="cottage",
            location="Luebeck",
        ),
    ]
    rooms = [
        RoomRecord(
            room_id="RM-HTL-101",
            property_id="PROP-HTL-01",
            subtype="hotel-like",
            bed_count=2,
            current_headcount=0,
            status="available_clean",
            cleaning_sla_minutes=45,
        ),
        RoomRecord(
            room_id="RM-HTL-102",
            property_id="PROP-HTL-01",
            subtype="hotel-like",
            bed_count=3,
            current_headcount=0,
            status="available_clean",
            cleaning_sla_minutes=45,
        ),
        RoomRecord(
            room_id="RM-SHL-101",
            property_id="PROP-SHL-01",
            subtype="shelter",
            bed_count=8,
            current_headcount=0,
            status="available_clean",
            cleaning_sla_minutes=60,
        ),
        RoomRecord(
            room_id="RM-DRM-201",
            property_id="PROP-DRM-01",
            subtype="dormitory",
            bed_count=6,
            current_headcount=0,
            status="available_clean",
            cleaning_sla_minutes=60,
        ),
        RoomRecord(
            room_id="RM-APT-301",
            property_id="PROP-APT-01",
            subtype="apartment",
            bed_count=4,
            current_headcount=0,
            status="available_clean",
            cleaning_sla_minutes=90,
        ),
        RoomRecord(
            room_id="RM-COT-401",
            property_id="PROP-COT-01",
            subtype="cottage",
            bed_count=5,
            current_headcount=0,
            status="available_clean",
            cleaning_sla_minutes=90,
        ),
    ]
    crew_assignments = [
        CleaningCrewAssignment(
            crew_id="CREW-HTL-01",
            property_id="PROP-HTL-01",
            room_id="RM-HTL-101",
            shift_start_min=480,
            shift_end_min=525,
            brigade_size=2,
        ),
        CleaningCrewAssignment(
            crew_id="CREW-HTL-01",
            property_id="PROP-HTL-01",
            room_id="RM-HTL-102",
            shift_start_min=540,
            shift_end_min=585,
            brigade_size=2,
        ),
        CleaningCrewAssignment(
            crew_id="CREW-DRM-01",
            property_id="PROP-DRM-01",
            room_id="RM-DRM-201",
            shift_start_min=540,
            shift_end_min=600,
            brigade_size=3,
        ),
    ]
    master_data = [
        RoomMasterDataEntry(
            id="md-property-subtypes",
            category="taxonomy",
            label="Property Subtypes",
            value="hotel-like,shelter,dormitory,apartment,cottage",
        ),
        RoomMasterDataEntry(
            id="md-room-states",
            category="lifecycle",
            label="Cyclic Room States",
            value="available_clean,reserved,occupied,vacant_dirty,"
            "cleaning_in_progress,out_of_service",
        ),
        RoomMasterDataEntry(
            id="md-cleaning-sla",
            category="sla",
            label="Default Cleaning SLA Minutes",
            value="45-90",
        ),
    ]
    return RoomWorkflowSpec(
        workflow_id="hostel-room-crew-lifecycle",
        initial_state="available_clean",
        states=states,
        roles=roles,
        transitions=transitions,
        properties=properties,
        rooms=rooms,
        crew_assignments=crew_assignments,
        master_data=master_data,
    )


def _clamp_line(text: str, limit: int = 85) -> str:
    """Truncate a Mermaid line deterministically to stay within limit."""
    if len(text) <= limit:
        return text
    return text[: limit - 3] + "..."


def compile_room_mermaid(spec: RoomWorkflowSpec) -> str:
    """Compile a deterministic <= 85-char Mermaid stateDiagram-v2 with hash."""
    body_lines: list[str] = [
        "stateDiagram-v2",
        _clamp_line(f"    [*] --> {spec.initial_state}"),
    ]
    for state in spec.states:
        body_lines.append(_clamp_line(f"    {state.id}: {state.label}"))
    for trans in spec.transitions:
        edge = f"    {trans.source} --> {trans.target}: {trans.action}"
        body_lines.append(_clamp_line(edge))
    body = "\n".join(body_lines)
    digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
    return f"%% sha256: {digest}\n{body}"


def _check_cyclic_reachability_z3(
    spec: RoomWorkflowSpec,
    max_depth: int,
) -> tuple[list[str], list[str]]:
    """Verify HST-INV-01 cyclic reachability and maintenance reversibility."""
    depth = max(0, max_depth)
    solver = z3.Solver()
    solver.set("unsat_core", True)

    state_ids = [s.id for s in spec.states]
    incoming: dict[str, list[str]] = {sid: [] for sid in state_ids}
    outgoing: dict[str, list[str]] = {sid: [] for sid in state_ids}
    for trans in spec.transitions:
        incoming[trans.target].append(trans.source)
        outgoing[trans.source].append(trans.target)

    # Forward bounded reachability from initial_state.
    fwd: dict[tuple[str, int], z3.BoolRef] = {}
    for step in range(depth + 1):
        for sid in state_ids:
            fwd[(sid, step)] = z3.Bool(f"fwd_{sid}_{step}")

    for sid in state_ids:
        solver.add(fwd[(sid, 0)] == z3.BoolVal(sid == spec.initial_state))

    for step in range(1, depth + 1):
        for sid in state_ids:
            preds = [fwd[(sid, step - 1)]]
            for src in incoming[sid]:
                preds.append(fwd[(src, step - 1)])
            solver.add(fwd[(sid, step)] == z3.Or(*preds))

    for sid in state_ids:
        label = f"HST-INV-01:forward_unreachable:{sid}:depth_{depth}"
        solver.assert_and_track(fwd[(sid, depth)], label)

    # Backward bounded return to initial_state (cyclic + reversible lock).
    ret: dict[tuple[str, int], z3.BoolRef] = {}
    for step in range(depth + 1):
        for sid in state_ids:
            ret[(sid, step)] = z3.Bool(f"ret_{sid}_{step}")

    for sid in state_ids:
        solver.add(ret[(sid, 0)] == z3.BoolVal(sid == spec.initial_state))

    for step in range(1, depth + 1):
        for sid in state_ids:
            succs = [ret[(sid, step - 1)]]
            for tgt in outgoing[sid]:
                succs.append(ret[(tgt, step - 1)])
            solver.add(ret[(sid, step)] == z3.Or(*succs))

    for sid in state_ids:
        if sid == spec.initial_state:
            continue
        if sid == "out_of_service":
            label = f"HST-INV-01:irreversible_maintenance:{sid}"
        else:
            label = f"HST-INV-01:broken_cycle_return:{sid}"
        solver.assert_and_track(ret[(sid, depth)], label)

    # Initial state must also have a >= 1 step return cycle.
    init_succs = outgoing.get(spec.initial_state, [])
    if depth >= 1 and init_succs:
        cycle_expr = z3.Or(*[ret[(tgt, depth - 1)] for tgt in init_succs])
    else:
        cycle_expr = z3.BoolVal(False)
    solver.assert_and_track(
        cycle_expr,
        f"HST-INV-01:no_return_cycle:{spec.initial_state}:depth_{depth}",
    )

    if solver.check() == z3.sat:
        return [], []

    cores = [str(atom) for atom in solver.unsat_core()]
    violations = [
        f"HST-INV-01 cyclic reachability failed (max_depth={depth}): "
        f"{', '.join(cores)}"
    ]
    return cores, violations


def _check_clean_checkin_safety_z3(
    spec: RoomWorkflowSpec,
) -> tuple[list[str], list[str]]:
    """Verify no direct check-in from vacant_dirty or out_of_service."""
    solver = z3.Solver()
    solver.set("unsat_core", True)

    forbidden_sources = {"vacant_dirty", "out_of_service"}
    for trans in spec.transitions:
        bad_src = z3.Bool(f"dirty_src_{trans.id}")
        occ_tgt = z3.Bool(f"occ_tgt_{trans.id}")
        solver.add(bad_src == z3.BoolVal(trans.source in forbidden_sources))
        solver.add(occ_tgt == z3.BoolVal(trans.target == "occupied"))
        label = (
            f"HST-INV-01:dirty_checkin_bypass:{trans.id}:"
            f"{trans.source}_to_{trans.target}"
        )
        solver.assert_and_track(z3.Not(z3.And(bad_src, occ_tgt)), label)

    if solver.check() == z3.sat:
        return [], []

    cores = [str(atom) for atom in solver.unsat_core()]
    violations = [
        f"HST-INV-01 dirty/out_of_service check-in bypass: {', '.join(cores)}"
    ]
    return cores, violations


def _check_rbac_z3(
    spec: RoomWorkflowSpec,
    *,
    role: str | None,
    transition_id: str | None,
) -> tuple[list[str], list[str]]:
    """Verify HST-INV-02 fail-closed RBAC authorization via Z3."""
    if role is None and transition_id is None:
        return [], []

    solver = z3.Solver()
    solver.set("unsat_core", True)

    role_set = {r.id for r in spec.roles}
    trans_map = {t.id: t for t in spec.transitions}
    trans = trans_map.get(transition_id or "")

    role_known = z3.Bool("rbac_role_known")
    trans_known = z3.Bool("rbac_trans_known")
    role_allowed = z3.Bool("rbac_role_allowed")

    is_role_ok = role is not None and role in role_set
    is_trans_ok = trans is not None
    is_allowed = is_trans_ok and is_role_ok and (
        role in (trans.allowed_roles if trans is not None else [])
    )

    solver.add(role_known == z3.BoolVal(is_role_ok))
    solver.add(trans_known == z3.BoolVal(is_trans_ok))
    solver.add(role_allowed == z3.BoolVal(is_allowed))

    label = f"HST-INV-02:rbac_denied:{role}:{transition_id}"
    solver.assert_and_track(
        z3.And(role_known, trans_known, role_allowed),
        label,
    )

    if solver.check() == z3.sat:
        return [], []

    cores = [str(atom) for atom in solver.unsat_core()]
    violations = [
        f"HST-INV-02 RBAC denied role='{role}' on '{transition_id}'."
    ]
    return cores, violations


def verify_room_workflow_z3(
    spec: RoomWorkflowSpec,
    *,
    max_depth: int = 8,
    role: str | None = None,
    transition_id: str | None = None,
) -> RoomVerificationResult:
    """Verify HST-INV-01..02 cyclic safety and RBAC using Z3 unsat cores."""
    checked = [
        "HST-INV-01:cyclic_reachability",
        "HST-INV-01:clean_checkin_safety",
        "HST-INV-02:rbac_fail_closed",
    ]
    cores: list[str] = []
    violations: list[str] = []

    cyc_cores, cyc_viol = _check_cyclic_reachability_z3(spec, max_depth)
    cores.extend(cyc_cores)
    violations.extend(cyc_viol)

    safe_cores, safe_viol = _check_clean_checkin_safety_z3(spec)
    cores.extend(safe_cores)
    violations.extend(safe_viol)

    rbac_cores, rbac_viol = _check_rbac_z3(
        spec, role=role, transition_id=transition_id
    )
    cores.extend(rbac_cores)
    violations.extend(rbac_viol)

    return RoomVerificationResult(
        sat=len(cores) == 0,
        unsat_cores=cores,
        violations=violations,
        checked_invariants=checked,
    )


def verify_room_capacity_z3(
    room: RoomRecord,
    requested_headcount: int,
) -> CapacityCheckResult:
    """Prove HST-INV-03 1 <= requested_headcount <= room.bed_count via Z3."""
    solver = z3.Solver()
    solver.set("unsat_core", True)

    hc = z3.Int("requested_headcount")
    beds = z3.Int("bed_count")
    solver.add(hc == requested_headcount)
    solver.add(beds == room.bed_count)

    solver.assert_and_track(
        hc >= 1,
        f"HST-INV-03:headcount_min:{room.room_id}:{requested_headcount}",
    )
    solver.assert_and_track(
        hc <= beds,
        f"HST-INV-03:capacity_cap:{room.room_id}:"
        f"{requested_headcount}_gt_{room.bed_count}",
    )

    if solver.check() == z3.sat:
        return CapacityCheckResult(
            sat=True,
            room_id=room.room_id,
            bed_count=room.bed_count,
            requested_headcount=requested_headcount,
            unsat_cores=[],
            violations=[],
        )

    cores = [str(atom) for atom in solver.unsat_core()]
    violations = [
        f"HST-INV-03 capacity check failed for {room.room_id}: "
        f"headcount={requested_headcount}, bed_count={room.bed_count}."
    ]
    return CapacityCheckResult(
        sat=False,
        room_id=room.room_id,
        bed_count=room.bed_count,
        requested_headcount=requested_headcount,
        unsat_cores=cores,
        violations=violations,
    )


def verify_crew_allocation_z3(
    assignments: Sequence[CleaningCrewAssignment],
    rooms: Sequence[RoomRecord],
) -> CrewAllocationResult:
    """Prove HST-INV-04 crew non-overlap and property isolation via Z3."""
    solver = z3.Solver()
    solver.set("unsat_core", True)

    room_map = {rm.room_id: rm for rm in rooms}
    starts: list[z3.ArithRef] = []
    ends: list[z3.ArithRef] = []
    violations: list[str] = []

    for idx, assign in enumerate(assignments):
        room = room_map.get(assign.room_id)
        room_ok = room is not None and room.property_id == assign.property_id
        prop_var = z3.Bool(f"crew_prop_iso_{idx}")
        solver.add(prop_var == z3.BoolVal(room_ok))
        solver.assert_and_track(
            prop_var,
            f"HST-INV-04:property_isolation:{assign.crew_id}:"
            f"{assign.room_id}:{idx}",
        )
        if not room_ok:
            violations.append(
                f"Crew {assign.crew_id} property mismatch on {assign.room_id}."
            )

        s_var = z3.Int(f"crew_start_{idx}")
        e_var = z3.Int(f"crew_end_{idx}")
        solver.add(s_var == assign.shift_start_min)
        solver.add(e_var == assign.shift_end_min)
        solver.assert_and_track(
            s_var < e_var,
            f"HST-INV-04:invalid_window:{assign.crew_id}:{idx}",
        )
        starts.append(s_var)
        ends.append(e_var)

    total = len(assignments)
    for i in range(total):
        for j in range(i + 1, total):
            a_i = assignments[i]
            a_j = assignments[j]
            if a_i.crew_id != a_j.crew_id:
                continue
            disjoint = z3.Or(ends[i] <= starts[j], ends[j] <= starts[i])
            label = f"HST-INV-04:crew_overlap:{a_i.crew_id}:{i}_{j}"
            solver.assert_and_track(disjoint, label)
            if not (
                a_i.shift_end_min <= a_j.shift_start_min
                or a_j.shift_end_min <= a_i.shift_start_min
            ):
                violations.append(
                    f"Crew {a_i.crew_id} overlap: "
                    f"[{a_i.shift_start_min},{a_i.shift_end_min}) vs "
                    f"[{a_j.shift_start_min},{a_j.shift_end_min})."
                )

    if solver.check() == z3.sat:
        return CrewAllocationResult(sat=True, unsat_cores=[], violations=[])

    cores = [str(atom) for atom in solver.unsat_core()]
    if not violations:
        violations.append(f"HST-INV-04 crew allocation UNSAT: {cores}")
    return CrewAllocationResult(
        sat=False,
        unsat_cores=cores,
        violations=violations,
    )
