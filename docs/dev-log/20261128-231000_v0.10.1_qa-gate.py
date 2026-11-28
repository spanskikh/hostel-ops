import re
from pathlib import Path

root = Path(__file__).resolve().parents[2]
td = (root / "tests/test_docs_quality.py").read_text(encoding="utf-8")
td = re.sub(r"[\u0400-\u04FF]+", "CyrillicSample", td)
if 'rglob("*.py")' not in td:
    td = td.replace(
        '    for md in sorted(root.rglob("*.md")):',
        '    for pyf in sorted(root.rglob("*.py")):\n'
        '        if any(p in pyf.parts for p in (".venv", "venv", "__pycache__", ".pytest_cache")):\n'
        '            continue\n'
        '        if re.search(r"[\\u0400-\\u04FF]", pyf.read_text(encoding="utf-8")):\n'
        '            violations.append(DocViolation(code=ViolationCode.LANGUAGE_DRIFT_CYRILLIC, file=str(pyf.relative_to(root)), detail="Cyrillic in Python source"))\n'
        '    for md in sorted(root.rglob("*.md")):',
    )
(root / "tests/test_docs_quality.py").write_text(td, encoding="utf-8")
