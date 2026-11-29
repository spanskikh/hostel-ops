# Engineering Profile — `hostel-ops`

> **Architectural Role:** Neuro-Symbolic Triple-Entry Ledger & Concurrency-Safe Booking Engine (`D1` Maturity Tier, `v1.0.0`)

## 1. Concepts and Theories
- **Database-Level Temporal Exclusion (`btree_gist`):** Enforces non-overlapping bed occupancy invariants directly inside PostgreSQL via GiST range exclusion constraints (`EXCLUDE USING gist (bed_id WITH =, int4range(check_in_day, check_out_day, '[)') WITH &&)`), guaranteeing atomic rejection (`SQLSTATE 23P01` `ExclusionViolation`) under concurrent `TOCTOU` booking races.
- **Triple-Entry Accounting & Zero-Sum Invariants:** Models financial postings (`LedgerLeg` entries across `CASH_REGISTER`, `BANK_TRANSFER`, `GUEST_RECEIVABLE`, `ACCOMMODATION_REVENUE`) with formal `Z3` zero-sum conservation (`sum(amount_cents) == 0`), positive volume (`vol > 0`), and pre-commit storage guards.
- **Neuro-Symbolic Operational Guard & Genuine `unsat_core()` Diagnostics:** Validates LLM-parsed `CheckInEventProposal` payloads against `Pydantic v2` schemas, iterative `Z3` `unsat_core()` extraction (`inv_balance`, `inv_volume`, `inv_clean`, `inv_interval`, `inv_bed_binding`, `inv_overlap_N`), and PostgreSQL transactional constraints before commit.
- **Deterministic Concurrency & Property Verification:** Combines multi-worker race tests (`TOCTOU` collision harnesses), `httpx.MockTransport` CEGIS retry verification, and `Hypothesis` property fuzzing across ledger balance, volume, room states, stay intervals, and cross-bed binding.

## 2. Frameworks and Libraries
| Layer | Technology | Version / Spec | Role in `hostel-ops` |
| :--- | :--- | :--- | :--- |
| **Transactional RDBMS** | `psycopg[binary]` + PostgreSQL | `>=3.2.0` (`btree_gist`) | Enforces atomic range exclusion (`23P01`), `beds.clean_state` `CHECK`, `triple_ledger` FK to `bookings(booking_id)`, and ACID check-in transactions. |
| **Formal Solver** | `z3-solver` | `>=4.13.0` | Proves zero-sum balance, positive volume, stay interval bounds, authoritative clean state, cross-bed binding, and disjointness with iterative `unsat_core()` extraction. |
| **Analytical & Audit Store** | `duckdb` | `>=1.1.0` | Thread-locked embedded verification audit trail (`event_audit_log`). |
| **Contracts & Protocol** | `pydantic`, `fastmcp` | `>=2.9.0`, `>=2.0.0` | Domain models (`CheckInEventProposal`, `LedgerLeg`, `HostelAuditVerdict`) and `FastMCP` `stdio` tools (`audit_hostel_checkin`, `ingest_operator_checkin_note`, `mark_bed_cleaned`). |
| **QA & Fuzzing** | `pytest`, `pytest-asyncio`, `hypothesis`, `mypy`, `ruff` | Python `>=3.12` | `httpx.MockTransport` CEGIS tests, `TOCTOU` concurrency tests, property fuzzing, and `--strict` static analysis (`16` source/test files). |

## 3. Dev Tools and Environment
- **Local Infrastructure:** Linux workstation running Python `>=3.12`, PEP 517 (`setuptools.build_meta`), PostgreSQL (`btree_gist` enabled, `POSTGRES_DSN` default `postgresql://dev:dev@127.0.0.1:15432/hostel_ops`), local `Ollama` (`OLLAMA_URL` default `http://127.0.0.1:11434`), and `DuckDB`.
- **Container & Protocol Tooling:** Non-root `USER appuser` production `Dockerfile`, `docker-compose.yml` with `pg_isready` healthcheck, named volumes, `host-gateway`, and `stdin_open: true`, plus `FastMCP` `stdio` contract harness and `Mermaid` topology diagrams in `docs/ARCHITECTURE.md`.
- **CI/CD & Supply Chain:** GitHub Actions (`.github/workflows/ci.yml`) executing `ruff check src tests`, `mypy src tests --strict`, offline `pytest -v -m "not integration"`, and PEP 610-sanitized `CycloneDX` SBOM generation.

## 4. Processes and Procedures
- **Explicit Goals, Implicit Constraints & Non-Claims (`CAPA-018` / `FEAT-012`):** Eliminates double-booked beds, dirty-room check-ins, cross-bed spoofing, and unbalanced ledger postings via `Z3` iterative `unsat_core()` proofs + `PostgreSQL btree_gist` exclusion constraints under local-first zero-cloud-API execution (standalone offline `--offline` mode or local `PostgreSQL` + `Ollama`). Explicit non-claims: uses synthetic zero-PII fixtures only, offline `MockTransport` verifies solver/ledger soundness rather than live LLM parsing accuracy, and payment/GDPR operational controls remain operator scope.
- **Success Criteria, Risks & Mitigations:** Exit gates enforce `0.0%` double-booking escape (`100%` deterministic `23P01` rejection), `100%` `unsat_core()` coverage across all 6 invariants (`240` `Hypothesis` examples), and `0` `ruff`/`mypy --strict` errors. Risks (`TOCTOU` booking races, dirty-bed bypass, cross-bed spoofing, unbalanced split legs, `DuckDB` lock contention) are mitigated deterministically via `btree_gist` + `FOR UPDATE`, authoritative DB `clean_state` + optimistic SQL `WHERE`, `inv_bed_binding`, zero-sum Z3/SQL guards, and thread-locked `DuckDB` writes (dual-audience demos in [`README.md`](../README.md)).
- **Defense-in-Depth Invariant Enforcement:** Business invariants are verified at three independent boundaries: `Pydantic v2` input parsing -> `Z3` iterative `unsat_core()` symbolic proof (including `expected_bed_id` binding) -> PostgreSQL `btree_gist` exclusion, `beds.clean_state` `CHECK`, `triple_ledger` FK, zero-sum pre-commit guard, and optimistic `WHERE clean_state = 'CLEAN'` update check.
- **Zero-PII & Path Hygiene Policy:** Strictly enforces synthetic guest fixtures, zero Cyrillic drift across `*.py` and `*.md`, and generic host-path leak detection (`/(?:home|Users)/[A-Za-z0-9._-]+/`) in `tests/test_release_hygiene.py` (with non-`.git` Docker fallback).
- **End-to-End CR & CAPA Governance:** Full traceability to the cluster SSoT (`spanskikh/spanskikh` `DEVPROCESS.md`, `RELEASES.md`, and `docs/DEFECTS_AND_CAPA.md`) and logged verification artifacts in `CHANGELOG.md`.

## 5. Test Approach, Tools, Environment & Metrics
- **Tests & Metrics — Verification Pyramid:**
  1. *Concurrency & Persistence Tests:* Barrier-synchronized live PostgreSQL `23P01` `ExclusionViolation` race tests (`@pytest.mark.integration`) plus mocked unit tests covering `init_schemas()` caching, DDL constraints, zero-sum pre-commit guards, and `rowcount == 0` transaction rollback.
  2. *Symbolic, CEGIS & Property Tests:* Iterative `Z3` `unsat_core()` diagnostics, `httpx.MockTransport` CEGIS convergence/bed-binding tests (no live LLM required in CI), and `Hypothesis` property fuzzing across intervals, ledger imbalance, zero volume, room-state mismatches, and cross-bed binding.
  3. *MCP `stdio`, Hygiene & Doc Quality Gates:* End-to-end JSON-RPC tool contract validation, `CycloneDX` SBOM reproducibility, secret/path hygiene, and deterministic documentation mutation tests.
- **Empirical Baseline Metrics (`v1.0.0`):**
  - **Double-Booking Escape Rate:** `0.0%` under concurrent `TOCTOU` contention (`100%` deterministic `23P01` rejection on live `rhino` PostgreSQL).
  - **Accounting & State-Binding Soundness:** `100%` `Z3` `unsat_core()` coverage across `inv_balance`, `inv_volume`, `inv_clean`, `inv_interval`, `inv_bed_binding`, and `inv_overlap_N` (`240` `Hypothesis` property examples per run).
  - **Offline Fast Suite:** `47 passed, 2 deselected`, `0` `ruff` errors, `0` `mypy --strict` errors across `16` source files.
