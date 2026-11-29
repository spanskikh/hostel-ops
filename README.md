# hostel-ops

Deterministic triple-entry accounting, overbooking prevention, and clean-state check-in verification for hospitality workflows.

- **Who It Is For:** Operations leads, hospitality finance managers, and platform engineers guarding LLM check-in parsers with `Z3` SMT proofs (`unsat_core()`) and `PostgreSQL` `btree_gist` constraints.
- **Runtime Surface:** `FastMCP` (`stdio`) server (`python -m hostel_ops.server`) backed by `Pydantic v2`, `Z3`, `PostgreSQL` (`btree_gist`), and `DuckDB`.
- **Architecture:** See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/ENGINEERING_PROFILE.md](docs/ENGINEERING_PROFILE.md).

## Goal-Traceability Matrix

| Explicit Business & Technical Goals | Implicit Constraints & Non-Claims | Success Criteria (Exit Gates) | Risks & Mitigations | Tests & Metrics |
| :--- | :--- | :--- | :--- | :--- |
| **Eliminate double-booked beds, dirty-room check-ins, and unbalanced financial postings** for hospitality operations and ledger engineers by combining `Z3` iterative `unsat_core()` proofs with atomic `PostgreSQL btree_gist` exclusion constraints. | **Local-first, zero paid cloud APIs;** runs standalone offline (`--offline` / `httpx.MockTransport`) or with local `PostgreSQL` (`btree_gist`) + `Ollama` inside non-root Docker (`USER appuser`, `pg_isready` healthcheck). **Non-Claims:** synthetic zero-PII fixtures only; offline tests prove solver/ledger soundness rather than live LLM parsing accuracy; payment-processor/GDPR operational compliance remains operator scope. | `0.0%` double-booking escape rate under concurrent `TOCTOU` races (`100%` deterministic SQLSTATE `23P01`); `100%` iterative `Z3` `unsat_core()` coverage across all 6 tracked invariants; `0` `ruff`/`mypy --strict` errors across `16` files. | **Concurrent overbooking (`TOCTOU`)** -> PostgreSQL `EXCLUDE USING gist` (`23P01`) + `SELECT ... FOR UPDATE`; **Stale/spoofed room state** -> authoritative DB `clean_state` + optimistic `WHERE clean_state = 'CLEAN'`; **Cross-bed spoofing** -> `inv_bed_binding` + pre-commit `bed_id` assertion; **Unbalanced split-leg ledger** -> Z3 zero-sum & volume proofs + pre-commit SQL guard. | `47` offline + `2/2` live `rhino` concurrency tests (`tests/test_verifier.py`, `test_cegis_mock_transport.py`, `test_bug006_clean_state_gate.py`, `test_live_gist_concurrency.py`, `test_mcp_contracts.py`), `240` `Hypothesis` property examples per run. |

## External Demo Scenarios

### Demo Track A: Business / Hiring Manager

**Goal (60 seconds, zero database or paid API setup):** Verify how an automated check-in assistant is mathematically prevented from checking a guest into an uncleaned room, double-booking an occupied bed, or posting an unbalanced cash ledger.

1. **What fails without this gate:** A free-text check-in parser misreads a desk note, assigns a guest to a dirty or overlapping bed, or drops a split-payment credit line—creating immediate guest-service incidents and end-of-day reconciliation losses.
2. **Run one self-contained offline check:** Execute `docker compose run --rm --no-deps ledger python -m hostel_ops.cegis --offline` (or `.venv/bin/python -m hostel_ops.cegis --offline`).
3. **Inspect deterministic business evidence:** The offline runner validates both valid and defective check-in proposals: clean, balanced stays pass (`SAT`), while dirty rooms, overlapping dates, wrong bed bindings, or unbalanced ledger legs are blocked deterministically (`UNSAT`) with exact minimal failure reasons (`unsat_cores`) and logged to the local audit trail—eliminating overbooking and accounting drift at zero cloud cost.

### Demo Track B: Technical / Systems Architect

Reproduce iterative `Z3` `unsat_core()` diagnostics, offline `httpx.MockTransport` CEGIS retries, non-root Docker execution, and the full static/property/MCP QA gate:

```bash
# 1. Run standalone offline Z3 check-in verifier demo (prints SAT & UNSAT unsat_cores)
.venv/bin/python -m hostel_ops.cegis --offline

# 2. Run static typing, lint, Hypothesis property fuzzing, and FastMCP stdio contracts
.venv/bin/ruff check src tests && .venv/bin/mypy src tests --strict && .venv/bin/pytest -v -m "not integration"

# 3. Optional live PostgreSQL btree_gist (SQLSTATE 23P01) concurrency check
docker compose up -d postgres
.venv/bin/pytest -v -m integration
```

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
- Proves six tracked invariants in `Z3` with iterative `unsat_core()` extraction: zero-sum balance (`inv_balance`), positive volume (`inv_volume`), authoritative clean state (`inv_clean`), valid stay interval (`inv_interval`), cross-bed binding (`inv_bed_binding`), and interval disjointness (`inv_overlap_N`).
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
