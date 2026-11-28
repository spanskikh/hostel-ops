from pathlib import Path

root = Path(__file__).resolve().parents[2]
vf = (root / "src/hostel_ops/verifier.py").read_text(encoding="utf-8")
vf = vf.replace(
    '        f"Housekeeping violation: bed \'{event.bed_id}\' is {authoritative_state} (req={event.room_status})"',
    '        f"Housekeeping violation: bed \'{event.bed_id}\' is {authoritative_state} "\n'
    '        f"(req={event.room_status})"',
)
(root / "src/hostel_ops/verifier.py").write_text(vf, encoding="utf-8")
