from pathlib import Path

root = Path(__file__).resolve().parents[2]
td = (root / "tests/test_docs_quality.py").read_text(encoding="utf-8")
td = td.replace("[CyrillicSample-CyrillicSample-CyrillicSample]", r"\u0400-\u04FF")
(root / "tests/test_docs_quality.py").write_text(td, encoding="utf-8")

rm = (root / "README.md").read_text(encoding="utf-8")
if "https://github.com/spanskikh/spanskikh" not in rm:
    rm += "\n- **Cluster Governance SSoT:** [spanskikh/spanskikh](https://github.com/spanskikh/spanskikh)\n"
(root / "README.md").write_text(rm, encoding="utf-8")

vf = (root / "src/hostel_ops/verifier.py").read_text(encoding="utf-8")
vf = vf.replace(
    'f"Housekeeping violation: {event.bed_id} db={authoritative_state} req={event.room_status}"',
    'f"Housekeeping violation: bed \'{event.bed_id}\' is {authoritative_state} (req={event.room_status})"',
)
(root / "src/hostel_ops/verifier.py").write_text(vf, encoding="utf-8")

sb = (root / "tests/test_sbom_and_contracts.py").read_text(encoding="utf-8")
sb = sb.replace('expected_ver = "0.10.0"', 'expected_ver = "0.10.1"')
(root / "tests/test_sbom_and_contracts.py").write_text(sb, encoding="utf-8")
