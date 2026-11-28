from pathlib import Path

root = Path(__file__).resolve().parents[2]
old_script = root / "docs/dev-log/20261128-230600_v0.10.1_hygiene-and-containers.py"
if old_script.exists():
    old_script.write_text("# Replaced by English-only CAPA-014 script.\n", encoding="utf-8")

lines = [
    "# hostel-ops", "",
    "Deterministic triple-entry accounting, overbooking prevention, and clean-state check-in verification.", "",
    "- **Who It Is For:** Operations and platform engineers guarding LLM check-in parsers with SMT and database invariants.",
    "- **Workflow:** Check-in note / JSON -> `Z3` (`unsat_core`) + `PostgreSQL` `btree_gist` -> `HostelAuditVerdict` (`SAT`/`UNSAT`).",
    "- **Architecture:** See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/ENGINEERING_PROFILE.md](docs/ENGINEERING_PROFILE.md).", "",
    "## Quickstart & Offline Demo", "", "```bash",
    "python3 -m venv .venv && .venv/bin/pip install -e \".[dev]\"",
    ".venv/bin/python -m hostel_ops.cegis --offline", "```", "",
    "## Environment Variables", "",
    "| Variable | Default | Purpose |", "| :--- | :--- | :--- |",
    "| `POSTGRES_DSN` | `postgresql://dev:dev@host.docker.internal:15432/hostel_ops` | PostgreSQL OLTP DB with `btree_gist` |",
    "| `OLLAMA_URL` | `http://ollama:11434` | Local Ollama endpoint |",
    "| `CHAT_MODEL` | `qwen2.5-coder:7b` | Structured-output parsing model |",
    "| `AUDIT_DB_PATH` | `data/hostel_analytics.duckdb` | Local DuckDB audit log path |",
]
(root / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
