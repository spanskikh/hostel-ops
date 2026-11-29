# Phase B (Verification Re-Audit) Report — `hostel-ops` (`v0.10.1`, commit `dc4e07f`)

## Executive Go / No-Go Verdict

| Gate / Dimension | Verdict | Evidence Summary |
| :--- | :---: | :--- |
| **Approve `v0.10.1` -> `v1.0.0`** | **NO-GO** | **1 Critical**, **5 Major**, **5 Minor** findings remain open. |
| **Perspective 1: 30-Second Value & Onboarding** | **NO-GO** | `README.md` omits concrete input/output examples, MCP tools, and Docker usage; `pyproject.toml` lacks `[build-system]`. |
| **Perspective 1: Clean-Slate Reproducibility** | **NO-GO** | `Dockerfile` runs as `root` with dev deps; `docker-compose.yml` lacks Postgres `healthcheck`, Linux `host-gateway`, and `stdio` lifecycle handling. |
| **Perspective 1: Time-to-First-Demo (`--offline`)** | **CONDITIONAL GO** | `--offline` runs without API keys or DB, but bypasses the CEGIS loop and hides `UNSAT` violation diagnostics; no Docker offline demo is documented. |
| **Perspective 2: Marketing-to-Code Honesty** | **NO-GO** | `README.md` and `CHANGELOG.md` claim `Z3 unsat_core()` diagnostics, but `solver.unsat_core()` is never called in `src/hostel_ops/verifier.py`. |
| **Perspective 2: Verifier, DB & Concurrency Soundness** | **NO-GO** | `ingest_operator_checkin_note` does not bind LLM-emitted `event.bed_id` to the queried `bed_id`, enabling cross-bed verification bypass and audit-log spoofing. |
| **Perspective 2: Test Rigor & Repo Hygiene** | **NO-GO** | `0%` test coverage on `cegis.process_checkin_note` and `storage.commit_verified_checkin` BUG-006 guard; zero Cyrillic confirmed; `CHANGELOG.md` deduplicated; `.github/workflows/ci.yml` and `docs/ci/ci.yml` absent from bundle tree. |

---

## Perspective 1: Prospective End-User / Integrator (Zero-Knowledge Onboarding)

### 1.1 The 30-Second Value Test

- **[Severity: Major]**
- **Location:** `README.md` (entire file, lines 1–24)
- **Finding:** `README.md` fails the 30-second operational clarity test for a hospitality integrator. Clarity breaks down at:
  - Line 6: `- **Workflow:** Check-in note / JSON -> \`Z3\` (\`unsat_core\`) + \`PostgreSQL\` \`btree_gist\` -> \`HostelAuditVerdict\` (\`SAT\`/\`UNSAT\`).` — exposes solver/storage internals (`unsat_core`, `btree_gist`, `SAT`/`UNSAT`) without showing a concrete input payload (e.g., an operator note or check-in JSON), what check-in/housekeeping action occurs, or what a rejection vs. commit response looks like.
  - Missing operational surface: `README.md` never mentions that `hostel-ops` is a `FastMCP` (`stdio`) server exposing `audit_hostel_checkin`, `ingest_operator_checkin_note`, and `mark_bed_cleaned`, omits `docker compose` commands entirely, omits how to run tests, and never explains the `check_in_day` / `check_out_day` integer convention (`326..329`).
- **Minimal Fix:** Add a concise "Concrete Example (Input -> Action -> Output)" section with a sample check-in JSON and `SAT`/`UNSAT` verdict, list the 3 MCP tools and `python -m hostel_ops.server` entrypoint, and document the `docker compose` workflow and `pytest -m "not integration"` command.

### 1.2 Clean-Slate Reproducibility

- **[Severity: Major]**
- **Location:** `Dockerfile` (lines 1–7), `docker-compose.yml` (lines 1–20), `pyproject.toml` (lines 1–23)
- **Finding:** While no private base images (`python:3.12-slim`, `postgres:16-alpine`) or missing external Docker networks exist, clean-slate container and package reproducibility has four concrete defects:
  1. `pyproject.toml` defines no `[build-system]` and no `[tool.setuptools.packages.find]` for the `src/` layout, forcing `README.md` to rely on `PYTHONPATH=src` and leaving `Dockerfile` `CMD ["python", "-m", "hostel_ops.server"]` dependent on implicit legacy setuptools behavior.
  2. `Dockerfile` has no `USER` directive (container runs as `root`), installs `.[dev]` (`pytest`, `mypy`, `ruff`, `hypothesis`, `cyclonedx-bom`), and copies `tests/` into the runtime image.
  3. `docker-compose.yml` starts `ledger` with `depends_on: [postgres]` without a `pg_isready` `healthcheck` (`condition: service_healthy`), omits `extra_hosts: ["host.docker.internal:host-gateway"]` (breaking `OLLAMA_URL` on native Linux Docker Engine), and runs the `stdio` MCP server as `CMD` without `stdin_open: true`, causing immediate EOF exit under `docker compose up`.
- **Minimal Fix:** Add `[build-system]` (`setuptools>=68`, `build-backend = "setuptools.build_meta"`) and `[tool.setuptools.packages.find] where = ["src"]` to `pyproject.toml`; add a non-root `USER` and production-only install (`pip install --no-cache-dir .`) to `Dockerfile`; add a `postgres` healthcheck, `extra_hosts: ["host.docker.internal:host-gateway"]`, and `stdin_open: true` (or an explicit `docker compose run --rm` invocation) in `docker-compose.yml`.

- **[Severity: Minor]**
- **Location:** `src/hostel_ops/storage.py` (`DEFAULT_DSN`), `src/hostel_ops/cegis.py` (`DEFAULT_OLLAMA_URL`), `tests/test_live_gist_concurrency.py` (`LIVE_PG_DSN`), `tests/test_docs_quality.py` (`OLLAMA_URL`)
- **Finding:** Environment variable names and defaults are inconsistent across source and tests:
  - `storage.py` uses `POSTGRES_DSN` (`postgresql://dev:dev@host.docker.internal:15432/hostel_ops`), whereas `test_live_gist_concurrency.py` uses `HOSTEL_PG_DSN` (`postgresql://dev:devpass@127.0.0.1:15432/hostel_ops` — different variable name, host, and password).
  - `cegis.py` uses `OLLAMA_URL` (`http://ollama:11434`), whereas `test_docs_quality.py` uses `OLLAMA_BASE_URL` (`http://127.0.0.1:11434`).
  - Default `host.docker.internal` and `http://ollama:11434` fail on a bare local workstation outside Docker.
- **Minimal Fix:** Standardize on `POSTGRES_DSN` (defaulting to `postgresql://dev:dev@127.0.0.1:15432/hostel_ops` locally, overridden to `postgres:5432` in `docker-compose.yml`) and `OLLAMA_URL` (defaulting to `http://127.0.0.1:11434`) across all `src/` and `tests/` modules.

### 1.3 Time-to-First-Demo

- **[Severity: Minor]**
- **Location:** `src/hostel_ops/cegis.py` (`_offline_demo`), `README.md` (`Quickstart & Offline Demo`)
- **Finding:** `PYTHONPATH=src .venv/bin/python -m hostel_ops.cegis --offline` executes on a fresh machine without paid API keys, Ollama, or PostgreSQL. However:
  1. `_offline_demo()` never exercises `process_checkin_note()` (no mock-transport CEGIS loop), tests only clean vs. dirty room state (ignoring overbooking and triple-entry imbalance), and omits `bad.violations` from stdout (`Offline Demo -> clean=SAT vol=13500 | dirty=UNSAT`).
  2. No Docker offline demo command (e.g., `docker compose run --rm --no-deps ledger python -m hostel_ops.cegis --offline`) is documented in `README.md`.
- **Minimal Fix:** Print `bad.violations` (and add an overbooking + imbalance case or mock-transport CEGIS pass) in `_offline_demo()`, and document the `--no-deps` Docker offline demo command in `README.md`.

---

## Perspective 2: Senior Hiring Manager / Staff AI QA Architect (Technical Due Diligence)

### 2.1 Marketing-to-Code Drift & Honest Benchmarking

- **[Severity: Major]**
- **Location:** `src/hostel_ops/verifier.py` (`verify_checkin_event`), `README.md` (line 6), `CHANGELOG.md` (`[0.10.1]`)
- **Finding:** `README.md` (`Z3 (unsat_core)`) and `CHANGELOG.md` (`Add Z3 unsat_core() diagnostics`) explicitly claim Z3 `unsat_core()` diagnostics, but `solver.unsat_core()` is **never called** in `src/hostel_ops/verifier.py`.
  - Lines 19–62 call `solver.set(unsat_core=True)` and `solver.assert_and_track(...)`, making the tracking predicates purely ceremonial.
  - Lines 69–83 completely discard the solver state on `UNSAT` and recompute all violations via plain Python `if` checks (`if balance != 0`, `if positive_volume <= 0`, `if not both_clean`, `if event.check_in_day >= event.check_out_day`, and a Python loop over `existing_bookings`).
  - Furthermore, `reasons["inv_clean"]` (lines 40–43) is dead code overwritten by a different hardcoded string on lines 75–78, and every Z3 variable is bound to a concrete constant (`var == leg.amount_cents`, `is_clean == z3.BoolVal(both_clean)`), reducing Z3 to a ground-term evaluator rather than a symbolic proof or counterexample generator.
- **Minimal Fix:** Either (a) genuinely extract `solver.unsat_core()` (or iteratively disable/pop failing tracked assumptions to collect all minimal unsatisfiable cores from Z3) and expose the core symbols in `HostelAuditVerdict`, or (b) remove `unsat_core()` claims from `README.md` and `CHANGELOG.md` and delete the dead `assert_and_track` / `reasons["inv_clean"]` scaffolding.

- **[Severity: Minor]**
- **Location:** `docs/ARCHITECTURE.md` (lines 3, 19, 20) and `docs/ENGINEERING_PROFILE.md` (lines 6, 17, 18, 28, 37)
- **Finding:** Multiple documentation-to-code drifts and typos exist:
  - `docs/ARCHITECTURE.md`: line 3 says `neuro-synbolic`; line 19 shows invalid PostgreSQL range syntax `int4range(check_in_day, check_out_day, '[*')` instead of `'[)'`; line 20 says `Katalog` instead of `Catalog`.
  - `docs/ENGINEERING_PROFILE.md`: line 6 cites `room_id` / `stay_range` instead of `bed_id` / `int4range(check_in_day, check_out_day, '[)')`; line 17 cites nonexistent models `BookingIntent`, `LedgerEntry` instead of `CheckInEventProposal`, `LedgerLeg`; line 28 claims PostgreSQL check constraints enforce business invariants alongside `btree_gist`, but `beds.clean_state` and `triple_ledger` balance have no DB check constraints; line 37 reports stale `v0.6.0 -> v0.7.0` metrics (`26 passed`, `13 source files`).
- **Minimal Fix:** Correct the PostgreSQL range syntax, typos, schema/model names, and metrics in `docs/ARCHITECTURE.md` and `docs/ENGINEERING_PROFILE.md` to match `v0.10.1`.

### 2.2 Formal Verifier, DB State & Concurrency Soundness

- **[Severity: Critical]**
- **Location:** `src/hostel_ops/server.py` (`ingest_operator_checkin_note`, lines 28–43) and `src/hostel_ops/cegis.py` (`process_checkin_note`, lines 70–117)
- **Finding:** **Cross-Bed State-Binding Bypass & Audit-Log Spoofing.** `ingest_operator_checkin_note(note, bed_id)` fetches `(state, bookings)` for the caller-specified `bed_id` and passes them to `process_checkin_note(note, bed_id, state, bookings)`. However, neither `process_checkin_note` nor `verify_checkin_event` verifies that the LLM-generated `event.bed_id == bed_id`:
  1. If the LLM hallucinates or is prompt-injected via `note` to emit `event.bed_id = "BED-B2"` while `bed_id = "BED-A1"`, `verify_checkin_event` checks `BED-A1`'s `clean_state` and filters `existing_bookings` by `b.bed_id == "BED-B2"` (empty list, because only `BED-A1` bookings were fetched).
  2. Z3 returns `SAT` even if `BED-B2` has overlapping bookings or is unauthorized.
  3. `server.py` then executes `store.commit_verified_checkin(res.event)` against `BED-B2` (succeeding whenever `BED-B2` is `CLEAN` and non-overlapping), while `store.log_audit(res.event.event_id, bed_id, "SAT", vol, 0)` logs `BED-A1` in DuckDB—corrupting both booking assignment and the audit trail.
- **Minimal Fix:** Enforce `event.bed_id == expected_bed_id` inside `verify_checkin_event` (adding `expected_bed_id: str | None = None` as a tracked Z3 invariant / violation) and assert `res.event.bed_id == bed_id` in `ingest_operator_checkin_note` before calling `commit_verified_checkin`.

- **[Severity: Minor]**
- **Location:** `src/hostel_ops/storage.py` (`init_schemas`, `commit_verified_checkin`) and `src/hostel_ops/server.py` (`audit_hostel_checkin`, `ingest_operator_checkin_note`, `mark_bed_cleaned`)
- **Finding:**
  1. `commit_verified_checkin` correctly wraps `INSERT bookings`, `INSERT triple_ledger`, and `UPDATE beds SET clean_state = 'DIRTY' WHERE bed_id = %s AND clean_state = 'CLEAN'` in a single PostgreSQL transaction (rolling back on `rowcount != 1` or `23P01` `ExclusionViolation`). However, `beds.clean_state` lacks a `CHECK (clean_state IN ('CLEAN', 'DIRTY', 'MAINTENANCE'))` constraint, `triple_ledger.booking_id` lacks a `REFERENCES bookings(booking_id)` foreign key, and `commit_verified_checkin` does not enforce zero-sum balance at the DB layer (`DEFERRABLE` constraint trigger or pre-commit guard), allowing any direct caller to persist unbalanced legs.
  2. Every MCP tool call in `server.py` invokes `store.init_schemas()`, executing DDL (`CREATE EXTENSION`, `CREATE TABLE`, `DO $$ ... $$`) on the hot path, which risks PostgreSQL catalog lock contention and DuckDB file-lock contention under concurrent requests.
- **Minimal Fix:** Add `CHECK (clean_state IN ('CLEAN', 'DIRTY', 'MAINTENANCE'))` on `beds`, `REFERENCES bookings(booking_id)` on `triple_ledger`, and a balance guard in `commit_verified_checkin`; run `init_schemas()` once at server startup (or behind a process-level idempotency guard) rather than per tool call.

### 2.3 Test Suite Rigor & Repository Hygiene

- **[Severity: Major]**
- **Location:** `tests/` (`tests/test_bug006_clean_state_gate.py`, `tests/test_hostel_invariants.py`, `tests/test_mcp_contracts.py`, `tests/test_db_gist_and_housekeeping.py`)
- **Finding:** Critical runtime paths lack automated test coverage:
  1. `src/hostel_ops/cegis.py` (`process_checkin_note`, `_parse_operator_note`) has **zero** unit tests despite exposing `transport: httpx.AsyncBaseTransport | None = None`. `tests/test_mcp_contracts.py` replaces `process_checkin_note` with a stub (`_fake_checkin_cegis`), leaving the CEGIS retry loop, JSON schema validation fallback, and violation-feedback injection completely untested.
  2. The BUG-006 SQL optimistic guard in `storage.commit_verified_checkin` (`WHERE bed_id = %s AND clean_state = 'CLEAN'` + `if cur.rowcount != 1: raise ValueError(...)`) has no unit or integration test proving rollback/rejection when `rowcount == 0`.
  3. `tests/test_hostel_invariants.py` Hypothesis fuzzing only tests balanced positive legs (`amount`, `-amount`) on `CLEAN` rooms; it never fuzzes unbalanced legs, zero-volume legs (`0`, `0`), invalid intervals (`check_in_day >= check_out_day`), or `db_room_state != event.room_status`.
- **Minimal Fix:** Add `httpx.MockTransport` unit tests for `process_checkin_note` (covering schema-error retry, Z3 `UNSAT -> SAT` convergence, and `bed_id` mismatch rejection), add a mocked unit test for `commit_verified_checkin` raising `ValueError` on `rowcount == 0`, and expand Hypothesis strategies to fuzz ledger imbalance, zero volume, and room-state mismatches.

- **[Severity: Major]**
- **Location:** `tests/test_release_hygiene.py` (`test_staged_ci_and_publish_script_ready_for_public_promotion`, lines 66–86) and repository root
- **Finding:** `test_staged_ci_and_publish_script_ready_for_public_promotion` asserts that either `.github/workflows/ci.yml` or `docs/ci/ci.yml` exists. Neither file is present in the repository bundle tree (only `docs/dev-log/20261122-170314_cr-014_ci.yml` exists). On a clean checkout matching this bundle, `pytest -m "not integration"` will fail immediately on `test_release_hygiene.py`.
- **Minimal Fix:** Commit `.github/workflows/ci.yml` (activated for public CI) and verify `pytest -v -m "not integration"` passes on a clean clone.

- **[Severity: Minor]**
- **Location:** `tests/test_release_hygiene.py` (lines 13, 94), `CHANGELOG.md` (`[0.10.1]`), and bundle workspace root (`.env`, `.hypothesis/`, `.mypy_cache/`, `.pytest_cache/`, `.ruff_cache/`, `docs/dev-log/`)
- **Finding:**
  - **Verified clean:** `pyproject.toml` (`0.10.1`) matches `CHANGELOG.md` (`[0.10.1]`), zero duplicate release headers remain in `CHANGELOG.md`, and zero literal Cyrillic characters (`\u0400-\u04FF`) exist across all `*.md` and `*.py` files.
  - **Residual hygiene issues:** (1) `tests/test_release_hygiene.py` embeds the author's local username (`"serg"`) in `FORBIDDEN_PATTERNS` and parametrized fixtures; (2) `[0.10.1]` in `CHANGELOG.md` omits the `### Verification Evidence` section present in earlier releases; (3) the workspace bundle includes `.env` and local tool caches (`.mypy_cache`, `.pytest_cache`, `.ruff_cache`, `.hypothesis`, `__pycache__`) alongside 23 ad-hoc mutation scripts in `docs/dev-log/` (including `20261128-232500_v0.10.1_fix-unsat-violations.py`, which exposes the removal of `unsat_core()`).
- **Minimal Fix:** Replace the hardcoded username regex with a generic `r"/home/[a-zA-Z0-9._-]+/"` pattern in `tests/test_release_hygiene.py`, add `### Verification Evidence` to `CHANGELOG.md` `[0.10.1]`, ensure `.env` and caches are excluded from release bundles, and prune ephemeral patch scripts from `docs/dev-log/` prior to `v1.0.0`.

---

## Top-3 Blockers & `v1.0.0` Readiness Verdict

**Verdict: NO-GO for `v1.0.0` (Hold `v0.10.1` until resolved).**

1. **[Critical] Cross-Bed State-Binding Bypass (`src/hostel_ops/server.py`, `src/hostel_ops/cegis.py`, `src/hostel_ops/verifier.py`):** Bind and verify `event.bed_id == expected_bed_id` before committing or logging audits so an LLM hallucination or prompt injection cannot bypass booking/clean-state checks on another bed.
2. **[Major] Ceremonial / Unused Z3 `unsat_core()` (`src/hostel_ops/verifier.py`, `README.md`, `CHANGELOG.md`):** Either compute `violations` genuinely from Z3's `unsat_core()` (collecting all unsatisfiable cores) or stop claiming `unsat_core()` diagnostics and remove the dead tracking code.
3. **[Major] Untested CEGIS & BUG-006 Persistence Guard + Broken Clean-Slate Packaging/CI (`tests/`, `pyproject.toml`, `Dockerfile`, `docker-compose.yml`, `.github/workflows/ci.yml`):** Add `httpx.MockTransport` tests for `process_checkin_note` and `rowcount == 0` tests for `commit_verified_checkin`, restore `.github/workflows/ci.yml`, add `[build-system]` to `pyproject.toml`, and harden `Dockerfile` (non-root) and `docker-compose.yml` (healthcheck + `host-gateway`).