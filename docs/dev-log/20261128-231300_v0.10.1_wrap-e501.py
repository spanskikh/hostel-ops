from pathlib import Path

root = Path(__file__).resolve().parents[2]
for rel, old, new in [
    ("src/hostel_ops/cegis.py",
     '    print(f"Offline Z3 Demo -> clean={ok.status} vol={ok.total_volume_cents} | dirty={bad.status} {bad.violations}")',
     '    print(f"Offline Demo -> clean={ok.status} vol={ok.total_volume_cents} | dirty={bad.status}")'),
    ("src/hostel_ops/storage.py",
     '                    "UPDATE beds SET clean_state = \'DIRTY\' WHERE bed_id = %s AND clean_state = \'CLEAN\';",',
     '                    "UPDATE beds SET clean_state = \'DIRTY\' "\n'
     '                    "WHERE bed_id = %s AND clean_state = \'CLEAN\';",'),
    ("src/hostel_ops/verifier.py",
     '    solver.add(is_clean == z3.BoolVal(authoritative_state == "CLEAN" and event.room_status == "CLEAN"))',
     '    both_clean = authoritative_state == "CLEAN" and event.room_status == "CLEAN"\n'
     '    solver.add(is_clean == z3.BoolVal(both_clean))'),
    ("src/hostel_ops/verifier.py",
     '        f"Housekeeping violation: bed \'{event.bed_id}\' db={authoritative_state} req={event.room_status}"',
     '        f"Housekeeping violation: {event.bed_id} db={authoritative_state} req={event.room_status}"'),
    ("src/hostel_ops/verifier.py",
     '    reasons["inv_interval"] = f"Invalid interval: in={event.check_in_day} >= out={event.check_out_day}"',
     '    reasons["inv_interval"] = (\n'
     '        f"Invalid interval: in={event.check_in_day} >= out={event.check_out_day}"\n    )'),
    ("tests/test_docs_quality.py",
     '            violations.append(DocViolation(code=ViolationCode.LANGUAGE_DRIFT_CYRILLIC, file=str(pyf.relative_to(root)), detail="Cyrillic in Python source"))',
     '            violations.append(DocViolation(\n'
     '                code=ViolationCode.LANGUAGE_DRIFT_CYRILLIC,\n'
     '                file=str(pyf.relative_to(root)),\n'
     '                detail="Cyrillic in Python source",\n            ))'),
]:
    p = root / rel
    p.write_text(p.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")
