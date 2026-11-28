import re
from pathlib import Path

root = Path(__file__).resolve().parents[2]
(root / "docker-compose.yml").write_text(
    'services:\n  postgres:\n    image: postgres:16-alpine\n'
    '    environment:\n      POSTGRES_USER: dev\n      POSTGRES_PASSWORD: dev\n      POSTGRES_DB: hostel_ops\n'
    '    ports:\n      - "127.0.0.1:15432:5432"\n  ledger:\n    build: .\n    image: hostel-ops-ledger:latest\n'
    '    depends_on:\n      - postgres\n    environment:\n      POSTGRES_DSN: postgresql://dev:dev@postgres:5432/hostel_ops\n'
    '      OLLAMA_URL: ${OLLAMA_URL:-http://host.docker.internal:11434}\n'
    '      AUDIT_DB_PATH: /app/data/hostel_analytics.duckdb\n    volumes:\n      - ./data:/app/data\n',
    encoding="utf-8",
)

cl = (root / "CHANGELOG.md").read_text(encoding="utf-8")
parts = cl.split("## [0.6.0] - 2026-11-22")
if len(parts) > 2:
    cl = parts[0] + "## [0.6.0] - 2026-11-22" + parts[-1]
if "## [0.10.1]" not in cl:
    entry = (
        "## [0.10.1] - 2026-11-28\n\n### Fixed\n"
        "- **BUG-006:** Pass authoritative PostgreSQL `clean_state` into `verify_checkin_event` and guard `commit_verified_checkin` with `WHERE clean_state = 'CLEAN'`.\n"
        "- **CAPA-014 & FEAT-011:** Add Z3 `unsat_core()` diagnostics, English-only `*.py` hygiene gate, deduplicated `CHANGELOG.md`, standalone Docker setup, and `--offline` demo.\n\n"
    )
    cl = cl.replace("## [0.10.0]", entry + "## [0.10.0]", 1)
(root / "CHANGELOG.md").write_text(cl, encoding="utf-8")

arch = (root / "docs/ARCHITECTURE.md").read_text(encoding="utf-8")
arch = arch.replace("`FastMCP`i", "`FastMCP`").replace("[check_in, check_out]", "[check_in, check_out)")
(root / "docs/ARCHITECTURE.md").write_text(arch, encoding="utf-8")

pyp = (root / "pyproject.toml").read_text(encoding="utf-8").replace('version = "0.10.0"', 'version = "0.10.1"', 1)
(root / "pyproject.toml").write_text(pyp, encoding="utf-8")
print("Updated compose, CHANGELOG, ARCHITECTURE, pyproject.toml.")
