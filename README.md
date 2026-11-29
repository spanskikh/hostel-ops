# hostel-ops

Deterministic triple-entry accounting, overbooking prevention, and clean-state check-in verification for hospitality workflows.

- **Who It Is For:** Operations and platform engineers guarding LLM check-in parsers with `Z3` SMT proofs (`unsat_core()`) and `PostgreSQL` `btree_gist` constraints.
- **Runtime Surface:** `FastMCP` (`stdio`) server (`python -m hostel_ops.server`) backed by `Pydantic v2`, `Z3`, `PostgreSQL` (`btree_gist`), and `DuckDB`.
- **Architecture:** See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/ENGINEERING_PROFILE.md](docs/ENGINEERING_PROFILE.md).

## Concrete Example (Input -> Action -> Output)

Stay dates use half-open integer day-of-year intervals `[check_in_day, check_out_day)` (for example, `326..329` represents a 3-night stay occupying days `326`, `327`, and `328`, allowing a subsequent guest to check in on day `329`).

**1. Sample Check-In Input (`CheckInEventProposal` JSON):**

```json
{
  "event_id": "evt_demo_001",
  "guest_name": "Markus Weber",
  "bed_id": "B-101-1",
  "check_in_day": 326,
  "check_out_day": 329,
  "room_status": "CLEAN",
  "ledger_legs": [
    {"account": "CASH_REGISTER", "amount_cents": 13500, "memo": "Cash receipt"},
    {"account": "ACCOMMODATION_REVENUE", "amount_cents": -13500, "memo": "Stay credit"}
  ]
}
```

**2. Verification & Commit Action:**
- Loads live bed `clean_state` and active bookings for `B-101-1` from `PostgreSQL`.
- Proves five tracked invariants in `Z3` with iterative `unsat_core()` extraction: zero-sum balance (`inv_balance`), positive volume (`inv_volume`), authoritative clean state (`inv_clean`), valid stay interval (`inv_interval`), cross-bed binding (`inv_bed_binding`), and interval disjointness (`inv_overlap_N`).
- On `SAT`, commits booking + ledger legs + `CLEAN -> DIRTY` transition atomically in `PostgreSQL` and records telemetry in `DuckDB`.

**3. Output (`HostelAuditVerdict`):**

```json
{"status": "SAT", "event_id": "evt_demo_001", "total_volume_cents": 13500, "violations": [], "unsat_cores": []}
```

If bed `B-101-1` is `DIRTY` in `PostgreSQL` and overlaps an existing booking `[327, 330)`:

```json
{
  "status": "UNSAT",
  "event_id": "evt_demo_001",
  "total_volume_cents": 13500,
  "violations": [
    "Housekeeping violation: bed 'B-101-1' is DIRTY (db=DIRTY, req=CLEAN)",
    "Overbooking conflict on 'B-101-1' with 'bk_prev' [327, 330)"
  ],
  "unsat_cores": ["inv_clean", "inv_overlap_0"]
}
```

## FastMCP (`stdio`) Tools

Start the MCP server via `python -m hostel_ops.server` (`transport="stdio"`):

| Tool | Inputs | Behavior |
| :--- | :--- | :--- |
| `audit_hostel_checkin` | `event_json: dict` | Validates `CheckInEventProposal` against live `PostgreSQL` bed state and bookings via `Z3`, logs audit to `DuckDB`, returns `HostelAuditVerdict`. |
| `ingest_operator_checkin_note` | `note: str, bed_id: str` | Runs bounded `Ollama` -> `Z3` CEGIS loop with strict `expected_bed_id` binding; commits atomically to `PostgreSQL` only on `SAT`. |
| `mark_bed_cleaned` | `bed_id: str` | Transitions a `DIRTY` bed back to `CLEAN` in `PostgreSQL` (`SELECT ... FOR UPDATE`), rejecting beds in `MAINTENANCE`. |

## Quickstart, Offline Demo & Tests

```bash
python3 -m venv .venv && .venv/bin/pip install -e ".[dev]"
.venv/bin/python -m hostel_ops.cegis --offline
.venv/bin/pytest -v -m "not integration"
```

## Docker Compose Workflow

```bash
# Offline Z3 verification demo without PostgreSQL or Ollama
docker compose run --rm --no-deps ledger python -m hostel_ops.cegis --offline

# Start PostgreSQL (with pg_isready healthcheck) and run the FastMCP stdio server
docker compose up -d postgres
docker compose run --rm -i ledger
```

## Environment Variables

| Variable | Default | Purpose |
| :--- | :--- | :--- |
| `POSTGRES_DSN` | `postgresql://dev:dev@127.0.0.1:15432/hostel_ops` | PostgreSQL OLTP DB with `btree_gist` (overridden to `postgres:5432` in Compose) |
| `OLLAMA_URL` | `http://127.0.0.1:11434` | Local Ollama endpoint (overridden via `host.docker.internal` in Compose) |
| `CHAT_MODEL` | `qwen2.5-coder:7b` | Structured-output parsing model |
| `AUDIT_DB_PATH` | `data/hostel_analytics.duckdb` | Local DuckDB audit log path |

- **QA & Property Testing:** `PyTest`, `Hypothesis`, `ruff`, and `mypy --strict` verify Z3 invariants, CEGIS retries, and storage guards offline.
- **Cluster Governance SSoT:** [spanskikh/spanskikh](https://github.com/spanskikh/spanskikh)
