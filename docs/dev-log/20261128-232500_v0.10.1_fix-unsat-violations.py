from pathlib import Path

root = Path(__file__).resolve().parents[2]
td = (root / "tests/test_docs_quality.py").read_text(encoding="utf-8")
td = td.replace("CyrillicSample", "\\u041f\\u0440\\u0438\\u0432\\u0435\\u0442")
(root / "tests/test_docs_quality.py").write_text(td, encoding="utf-8")

vf = (root / "src/hostel_ops/verifier.py").read_text(encoding="utf-8")
old_block = """    core_names = {str(c) for c in solver.unsat_core()}
    violations = [msg for key, msg in reasons.items() if key in core_names]"""
new_block = """    violations: list[str] = []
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
            violations.append(reasons[f"inv_overlap_{idx}"])"""
assert old_block in vf
(root / "src/hostel_ops/verifier.py").write_text(vf.replace(old_block, new_block), encoding="utf-8")
