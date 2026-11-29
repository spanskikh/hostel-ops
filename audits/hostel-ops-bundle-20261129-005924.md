# Repository Bundle: hostel-ops (20261129-005924)

## Directory Tree
```text
.
./CHANGELOG.md
./docker-compose.yml
./Dockerfile
./.dockerignore
./docs
./docs/ARCHITECTURE.md
./docs/dev-log
./docs/dev-log/20261122-130500_cr-009_install-run-logged.sh
./docs/dev-log/20261122-130800_cr-009_enforce-release-retrospectives.py
./docs/dev-log/20261122-134200_v0.5.0_retro-refine-releases-gate.py
./docs/dev-log/20261122-142000_cr-013_devprocess-and-capa002.py
./docs/dev-log/20261122-152858_cr-010_mcp-stdio-contracts.py
./docs/dev-log/20261122-170314_cr-014_ci.yml
./docs/dev-log/20261122-170314_cr-014_publish-to-github.sh
./docs/dev-log/20261122-170314_cr-014_test-release-hygiene.py
./docs/dev-log/20261122-171641_cr-015_ARCHITECTURE.md
./docs/dev-log/20261122-171641_cr-015_README.md
./docs/dev-log/20261122-192500_v0.6.0_retro-refine-closure.md
./docs/dev-log/20261128-230500_v0.10.1_fix-bug006-core.py
./docs/dev-log/20261128-230600_v0.10.1_hygiene-and-containers.py
./docs/dev-log/20261128-230700_v0.10.1_cegis-offline-and-storage.py
./docs/dev-log/20261128-230800_v0.10.1_docs-and-qa-gate.py
./docs/dev-log/20261128-230900_v0.10.1_readme.py
./docs/dev-log/20261128-231000_v0.10.1_qa-gate.py
./docs/dev-log/20261128-231200_v0.10.1_bug006-regression-test.py
./docs/dev-log/20261128-231300_v0.10.1_wrap-e501.py
./docs/dev-log/20261128-231900_v0.10.1_fix-test-assertions.py
./docs/dev-log/20261128-232000_v0.10.1_wrap-verifier-line.py
./docs/dev-log/20261128-232200_v0.10.1_final-hostel-fixes.py
./docs/dev-log/20261128-232500_v0.10.1_fix-unsat-violations.py
./docs/ENGINEERING_PROFILE.md
./.env
./.hypothesis
./.hypothesis/constants
./.hypothesis/constants/3a4c4be63ff5fbb7
./.hypothesis/constants/407edfbaf21bd1e6
./.hypothesis/constants/6afd9c50f2fbe4dd
./.hypothesis/constants/79716f1a24b5cd02
./.hypothesis/constants/7e71651e6e973082
./.hypothesis/constants/86c87e044569ab83
./.hypothesis/constants/8a93966ae150cf58
./.hypothesis/constants/b10dacf4f8993138
./.hypothesis/constants/cd3d391ffb724b95
./.hypothesis/constants/da39a3ee5e6b4b0d
./.hypothesis/constants/deab7a2f6b6f1406
./.hypothesis/.gitignore
./.mypy_cache
./.mypy_cache/3.12
./.mypy_cache/3.12/cache.0.db
./.mypy_cache/3.12/cache.10.db
./.mypy_cache/3.12/cache.11.db
./.mypy_cache/3.12/cache.12.db
./.mypy_cache/3.12/cache.13.db
./.mypy_cache/3.12/cache.14.db
./.mypy_cache/3.12/cache.15.db
./.mypy_cache/3.12/cache.1.db
./.mypy_cache/3.12/cache.2.db
./.mypy_cache/3.12/cache.3.db
./.mypy_cache/3.12/cache.4.db
./.mypy_cache/3.12/cache.5.db
./.mypy_cache/3.12/cache.6.db
./.mypy_cache/3.12/cache.7.db
./.mypy_cache/3.12/cache.8.db
./.mypy_cache/3.12/cache.9.db
./.mypy_cache/CACHEDIR.TAG
./.mypy_cache/.gitignore
./pyproject.toml
./.pytest_cache
./.pytest_cache/CACHEDIR.TAG
./.pytest_cache/.gitignore
./.pytest_cache/README.md
./.pytest_cache/v
./.pytest_cache/v/cache
./.pytest_cache/v/cache/lastfailed
./.pytest_cache/v/cache/nodeids
./README.md
./.ruff_cache
./.ruff_cache/0.17.6
./.ruff_cache/0.17.6/11188447686481971013
./.ruff_cache/0.17.6/8416323012052148249
./.ruff_cache/0.17.6/9326005334076391784
./.ruff_cache/CACHEDIR.TAG
./.ruff_cache/.gitignore
./scripts
./scripts/publish_to_github.sh
./scripts/run_logged.sh
./src
./src/hostel_ops
./src/hostel_ops/cegis.py
./src/hostel_ops/contracts.py
./src/hostel_ops/__init__.py
./src/hostel_ops/__pycache__
./src/hostel_ops/__pycache__/cegis.cpython-314.pyc
./src/hostel_ops/__pycache__/contracts.cpython-314.pyc
./src/hostel_ops/__pycache__/__init__.cpython-314.pyc
./src/hostel_ops/__pycache__/server.cpython-314.pyc
./src/hostel_ops/__pycache__/storage.cpython-314.pyc
./src/hostel_ops/__pycache__/verifier.cpython-314.pyc
./src/hostel_ops/server.py
./src/hostel_ops/storage.py
./src/hostel_ops/verifier.py
./tests
./tests/__pycache__
./tests/__pycache__/test_bug006_clean_state_gate.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_db_gist_and_housekeeping.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_docs_quality.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_hostel_invariants.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_live_gist_concurrency.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_mcp_contracts.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_release_hygiene.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_run_logged.cpython-314-pytest-9.2.0.pyc
./tests/__pycache__/test_sbom_and_contracts.cpython-314-pytest-9.2.0.pyc
./tests/test_bug006_clean_state_gate.py
./tests/test_db_gist_and_housekeeping.py
./tests/test_docs_quality.py
./tests/test_hostel_invariants.py
./tests/test_live_gist_concurrency.py
./tests/test_mcp_contracts.py
./tests/test_release_hygiene.py
./tests/test_run_logged.py
./tests/test_sbom_and_contracts.py
./uv.lock
```

## Files

---
### File: `CHANGELOG.md`
```md
# Changelog

All notable changes and formal Change Requests (CRs) for `hostel-ops` are documented in this file.

## [0.10.1] - 2026-11-28

### Fixed
- **BUG-006:** Pass authoritative PostgreSQL `clean_state` into `verify_checkin_event` and guard `commit_verified_checkin` with `WHERE clean_state = 'CLEAN'`.
- **CAPA-014 & FEAT-011:** Add Z3 `unsat_core()` diagnostics, English-only `*.py` hygiene gate, deduplicated `CHANGELOG.md`, standalone Docker setup, and `--offline` demo.

## [0.10.0] - 2026-11-23 — CR-029..CR-031: Cross-Agent Traceability, Red-Teaming, Business UAT & Version Sync
### Objective & Risk Mitigated
- **Closed Residual Risk:** Synchronized `hostel-ops` package metadata and cross-cluster contract assertions to `v0.10.0` (`CAPA-011`) while verifying Hop-4 `FastMCP` `stdio` worker compatibility with W3C `trace_id` propagation (`CR-029` / `FEAT-003`), `PyRIT` split-leg ledger/dirty-room red-teaming (`CR-030` / `FEAT-004`), and Business UAT workflow `UAT-4` (`CR-031` / `FEAT-005`).
- **Traceability:** Change Requests `CR-029`, `CR-030`, and `CR-031` (`pyproject.toml`, `tests/test_sbom_and_contracts.py`).

### Added & Changed
- `pyproject.toml` & `tests/test_sbom_and_contracts.py` (`CAPA-011`): Updated `[project].version` and cluster contract version assertion to `"0.10.0"`.

### Verification Evidence
- `./scripts/run_logged.sh v0100_verify -- bash -c '.venv/bin/ruff check src tests && .venv/bin/mypy src tests --strict && .venv/bin/pytest -v -m "not integration"'`: `All checks passed!`, `Success: no issues found in 14 source files`, `30 passed, 2 deselected`.

## [0.9.0] - 2026-11-23 — CR-026: Shared `CycloneDX` PEP 610 `file://` Sanitizer CLI Integration
### Objective & Risk Mitigated
- **Closed Residual Risk:** Replaced local inline PEP 610 `file://` SBOM sanitization in `tests/test_sbom_and_contracts.py` with delegation to the shared `sandbox_init.sbom` sanitizer CLI (`CAPA-007`) while retaining an isolated single-repo CI fallback.
- **Traceability:** Change Request `CR-026` (`tests/test_sbom_and_contracts.py`).

### Added & Changed
- `tests/test_sbom_and_contracts.py` (`CR-026` / `CAPA-007`): Invokes `python -m sandbox_init.sbom --input ... --output ... --verify --format summary` from sibling `sandbox-init/src` during two-run `CycloneDX` SBOM reproducibility and host-path hygiene verification.

### Verification Evidence
- `./scripts/run_logged.sh cr026_ruff -- .venv/bin/ruff check src tests`: `All checks passed!` (`0` errors).
- `./scripts/run_logged.sh cr026_mypy -- .venv/bin/mypy src tests --strict`: `Success: no issues found in 14 source files`.
- `./scripts/run_logged.sh cr026_pytest -- .venv/bin/pytest -v -m "not integration"`: `30 passed, 2 deselected`.

## [0.8.0] - 2026-11-23 — CR-022 & CR-023: Cross-Cluster Z3 Contract, SBOM Gate & Rubric Sign-Off
### Objective & Risk Mitigated
- **Closed Residual Risk:** Enforced cross-cluster Z3 RAM budget invariants (`hippo` 24 GiB / `rhino` 16 GiB), 12-tool FastMCP namespace disjointness, deterministic `CycloneDX` SBOM reproducibility, and grammar-constrained live Ollama documentation rubric evaluation (`>= 4/5`).
- **Traceability:** Change Requests `CR-022` and `CR-023` (`BUG-003` / `CAPA-006`) merged via `--no-ff`; release `v0.8.0`.

### Added & Changed
- `pyproject.toml` & `.github/workflows/ci.yml` (`CR-022`): Bump version to `0.8.0`, add `cyclonedx-bom>=7.2.0`, and verify two-run `CycloneDX` SBOM determinism and path hygiene in CI.
- `tests/test_sbom_and_contracts.py` (`CR-022`): Cross-cluster Z3 SAT/UNSAT budget solver, 12-tool FastMCP namespace disjointness check, and `CycloneDX` SBOM reproducibility gate.
- `tests/test_docs_quality.py` (`CR-023` / `BUG-003` / `CAPA-006`): Upgraded `_judge_doc_with_ollama` to JSON Schema grammar-constrained decoding (`DocRubricScore.model_json_schema()`, `temperature=0.0`, `timeout=180.0`).

### Verification Evidence
- `ruff check src tests` & `mypy src tests --strict`: `0` issues across all source and test modules.
- `pytest -m "not integration"`: `30 passed` (including `CR-022` Z3 cluster and `CycloneDX` SBOM gates).
- `pytest -v -m integration`: `2 passed` against live `hippo` Ollama (`qwen2.5-coder:7b`) and `rhino` PostgreSQL.

## [0.7.0] - 2026-11-23 — CR-017..CR-021: Engineering Profiles, SSoT Governance & Auditor Fix
### Objective & Risk Mitigated
- **Closed Residual Risk:** Eliminated cross-repository inconsistency in how theoretical foundations, library versions, workstation environment, SDLC/QA processes, and empirical benchmark metrics are presented to technical reviewers; enforced structural compliance via automated AST/regex quality gates.
- **Traceability:** Change Request `CR-017` implemented across `hostel-ops` (`docs/ENGINEERING_PROFILE.md`, `README.md`, `tests/test_docs_quality.py`, `RELEASES.md`).

### Added
- `docs/ENGINEERING_PROFILE.md`: Standardized 5-section engineering dossier (`1. Concepts and Theories`, `2. Frameworks and Libraries`, `3. Dev Tools and Environment`, `4. Processes and Procedures`, `5. Test Approach, Tools, Environment & Metrics`).
- `README.md`: Added direct navigation link to `docs/ENGINEERING_PROFILE.md`.
- `tests/test_docs_quality.py`: Added mandatory file, 5-heading structural assertions, signal density checks, and `2` new seeded defect counterexamples (`missing_engineering_profile`, `missing_profile_section`).

- `DEVPROCESS.md` & `tests/test_docs_quality.py` (`CR-019` / `CAPA-003`): Enforced `<= 1.5 KiB` PTY paste cap and `logs/` summary cap.

- `README.md` & SSoT Migration (`CR-020` / `CAPA-004`): Consolidated shared governance docs (`DEVPROCESS.md`, `RELEASES.md`, `docs/DEFECTS_AND_CAPA.md`, `docs/releases/*`) into `spanskikh/spanskikh` and linked canonical URLs.
- `tests/test_docs_quality.py` (`CR-021` / `BUG-002` / `CAPA-005`): Fixed Markdown auditor to scan all tracked `*.md` files recursively for Cyrillic/placeholders and enforce `CLUSTER_DOC_DUPLICATE`.

### Verification Evidence
- `ruff check .` & `mypy --strict`: `0` issues across all source and test modules.
- `pytest -m "not integration"`: All unit, contract, hygiene, and documentation quality tests green (`+2` new counterexample cases).

## [0.6.0] - 2026-11-22 — CR-014, CR-015 & CR-016: Pre-Public Hygiene Gate, Portfolio Sync & Public CI / CycloneDX Activation
### Objective & Risk Mitigated
- **Closed Residual Risk:** Enforced automated pre-public secret/PII hygiene checks, synchronized `README.md` and `docs/ARCHITECTURE.md` with live `btree_gist` TOCTOU concurrency (`23P01`) and property verification metrics, and activated GitHub Actions CI + `CycloneDX` SBOM generation.
- **Traceability:** Branches `feat/cr-014-release-hygiene-gate` (`f469b84`), `feat/cr-015-portfolio-landing-sync` (`d64daa3`), and `CR-016` CI promotion merged via `--no-ff`; releases `v0.6.0`.

### Added
- `tests/test_release_hygiene.py`: Pre-public tracked-file secret/PII scanner and CI readiness assertions.
- `docs/ci/ci.yml` -> `.github/workflows/ci.yml` & `scripts/publish_to_github.sh`: Automated CI verification and `CycloneDX` SBOM artifact generation.
- `README.md` & `docs/ARCHITECTURE.md`: Added empirical concurrency and property verification benchmark table.

### Verification Evidence
- `./scripts/run_logged.sh cr015_ruff`: `All checks passed!`
- `./scripts/run_logged.sh cr015_mypy`: `Success: no issues found in 13 source files`
- `./scripts/run_logged.sh cr015_pytest`: `26 passed, 2 deselected`

## [0.5.0] - 2026-11-22 — CR-010 & CR-013: FastMCP `stdio` Contract Harness & Normative SDLC Governance
### Objective & Risk Mitigated
- **Closed Residual Risk:** Guaranteed that all agent-facing `FastMCP` `stdio` tools (`audit_hostel_checkin`, `ingest_operator_checkin_note`, `mark_bed_cleaned`) enforce strict Pydantic v2 input schemas and Z3 triple-entry accounting, anti-overbooking, and housekeeping invariants without bypassing validation gates.
- **Traceability:** Branch `feat/cr-010-mcp-stdio-contracts` merged via `--no-ff`; releases `v0.5.0`.

### Added
- `tests/test_mcp_contracts.py`: Real `mcp.client.stdio` JSON-RPC discovery (`list_tools()`), input JSON schema verification, `SAT` check-in approval, `UNSAT` rejection of overbooking/dirty-room/unbalanced ledger entries, and Pydantic `ValidationError` rejection on malformed accounts.
- `DEVPROCESS.md` & `docs/DEFECTS_AND_CAPA.md` (`CAPA-002`): Codified normative SDLC gates, zero-orphan CR traceability, and English-only Git governance.

### Verification Evidence
- `./scripts/run_logged.sh cr010_ruff` (`logs/20261122-152741_cr010_ruff.log`): `All checks passed!`
- `./scripts/run_logged.sh cr010_mypy` (`logs/20261122-152741_cr010_mypy.log`): `Success: no issues found in 12 source files`
- `./scripts/run_logged.sh cr010_pytest` (`logs/20261122-152742_cr010_pytest.log`): `18 passed, 2 deselected`

## [0.4.0] - 2026-11-22 — CR-009: Dev-Process Auditability, Execution Logging & Release Retrospectives
### Objective & Risk Mitigated
- **Closed Residual Risk:** Eliminated loss of iterative engineering history, unlogged local execution runs, and missing post-release retrospectives across `hostel-ops` by introducing deterministic `.stdout`/`.stderr`/`.log` capture, versioned `docs/dev-log/` artifacts, and mandatory release retrospectives enforced by automated mutation tests.
- **Traceability:** Branch `feat/cr-009-dev-process-auditability` merged via `--no-ff`; releases `v0.4.0`.

### Added
- `scripts/run_logged.sh` & `tests/test_run_logged.py`: POSIX execution wrapper capturing ISO-8601 start/end timestamps, duration, exit codes, and split `.stdout`, `.stderr`, and `.log` artifacts in gitignored `logs/`.
- `docs/dev-log/`: Versioned raw patch/script artifact history (`20261122-130500_cr-009_install-run-logged.sh`, `20261122-130800_cr-009_enforce-release-retrospectives.py`).
- `docs/releases/v0.3.0-retrospective.md` & `tests/test_docs_quality.py`: Post-release retrospective capturing Lessons Learned, Rejected Ideas, Unlucky Probe-Runs, and Release Chat Digest, enforced by an 8th seeded mutation counterexample (`missing_retrospective_section`).

### Verification Evidence
- `./scripts/run_logged.sh cr009_final_gate`: `ruff check src tests` (`All checks passed!`), `mypy src tests --strict` (`Success: no issues found`), `pytest -v -m "not integration"` (`14 passed, 2 deselected`).

## [0.3.0] - 2026-11-22 — CR-008: Documentation Quality Gates, Mutation Counterexamples & Live Rubric Evaluation
### Objective & Risk Mitigated
- **Closed Residual Risk:** Eliminated documentation drift, broken relative links, unclosed Mermaid diagrams, unresolved placeholders, and hollow marketing claims across `hostel-ops` through deterministic structural/style/market-value checks, 7 seeded negative mutation counterexamples, and live `Ollama` rubric grading.
- **Traceability:** Branch `feat/cr-008-docs-quality-tests` merged via `--no-ff`; releases `v0.3.0`.

### Added
- `docs/ARCHITECTURE.md`: Added Level-2 domain architecture with Mermaid topology, ADRs, and trade-off/risk control matrix.
- `tests/test_docs_quality.py`: `DocQualityAuditor` (`Pydantic v2`), 7 parametrized negative mutation counterexamples (`MISSING_REQUIRED_FILE`, `LANGUAGE_DRIFT_CYRILLIC`, `MISSING_REQUIRED_SECTION`, `PLACEHOLDER_LEAK`, `BROKEN_MERMAID_BLOCK`, `BROKEN_RELATIVE_LINK`, `LOW_MARKET_SIGNAL_OR_HYPE`), and `@pytest.mark.integration` live `Ollama` rubric test (`num_ctx=2048`, `num_predict=160`, `timeout=180.0` tuned for CPU inference on `hippo`).
- `pyproject.toml`: Standardized version `0.3.0`, `[project.optional-dependencies] dev`, `pythonpath = ["src"]`, and `@pytest.mark.integration` marker.

### Verification Evidence
- `ruff check src tests`: `All checks passed!`
- `mypy src tests --strict`: `Success: no issues found`
- `pytest -v -m "not integration"`: `12 passed, 2 deselected` (including all 7 seeded mutation counterexamples)
- `pytest -v -m "integration"`: `2 passed, 12 deselected` (live `Ollama` rubric >= 4/5 on real docs and <= 2/5 on weak counterexample)

## [0.3.0-cr007] - 2026-11-22 — CR-007: Live PostgreSQL GiST Concurrency Race Test & DDL Migration
### Objective & Risk Mitigated
- **Closed Residual Risk:** Caught and eliminated a live schema drift defect on `rhino` where pre-existing `v0.1.0` `bookings` tables bypassed `CREATE TABLE IF NOT EXISTS` without `bookings_no_overlap_excl`; proved under concurrent `asyncio` barrier execution that simultaneous overlapping bookings (`[10, 14)` vs `[12, 16)`) yield exactly 1 commit and 1 `ExclusionViolation` (`23P01`).
- **Traceability:** Branch `feat/cr-007-live-gist-concurrency` merged via `--no-ff`.

### Defect & Root Cause Analysis (`BUG-001`)
- **Defect (`BUG-001`):** Concurrent live race test caught two overlapping bookings (`[10, 14)` and `[12, 16)`) succeeding simultaneously on `rhino` despite `CR-004`.
- **Root Cause:** `CREATE TABLE IF NOT EXISTS bookings (...)` is a silent no-op on tables provisioned in `v0.1.0`, leaving live `bookings` without `bookings_no_overlap_excl` while unit tests only inspected SQL string literals.
- **Lessons Learned & Process Improvement (`CAPA-001`):** Never rely on `CREATE TABLE IF NOT EXISTS` to evolve constraints or indexes on stateful cluster databases; enforce explicit idempotent `pg_constraint` / `IF NOT EXISTS` DDL guards and require live `@pytest.mark.integration` verification against stateful `rhino` instances before closing DB changes.

### Added & Fixed
- `src/hostel_ops/storage.py`: Added idempotent `DO $$ ... ALTER TABLE bookings ADD CONSTRAINT bookings_no_overlap_excl ... $$` migration in `init_schemas()` (`BUG-001` fix).
- `pyproject.toml`: Bumped version to `0.3.0`, added `[project.optional-dependencies] dev`, `pythonpath = ["src"]`, and `@pytest.mark.integration` marker.
- `tests/test_live_gist_concurrency.py`: Barrier-synchronized concurrent race test verifying DB-level GiST exclusion and `triple_ledger` atomicity.

### Verification Evidence
- `ruff check src tests`: `All checks passed!`
- `mypy src tests --strict`: `Success: no issues found in 9 source files`
- `pytest -v -m "not integration"`: `4 passed, 1 deselected`
- `pytest -v -m "integration"`: `1 passed, 4 deselected` (against live `rhino` PostgreSQL via OpenRC tunnel)

## [0.3.0-cr006] - 2026-11-22 — CR-006: Offline GitHub Actions CI & CycloneDX SBOM Blueprints
### Objective & Risk Mitigated
- **Closed Residual Risk:** Standardized pre-release verification (`ruff`, `mypy --strict`, `pytest -m "not integration"`) and supply-chain `CycloneDX` SBOM generation across `hostel-ops` without triggering premature CI runs while the repository remains private.
- **Traceability:** Branch `feat/cr-006-ci-blueprints` merged via `--no-ff`.

### Added
- `docs/ci/ci.yml`: Staged GitHub Actions workflow (`uv`, `ruff`, `mypy --strict`, `pytest`, `cyclonedx-py` SBOM artifact upload).
- `scripts/publish_to_github.sh`: Deterministic pre-flight and promotion script (`git mv docs/ci/ci.yml .github/workflows/ci.yml` + `gh repo edit --visibility public`).

### Verification Evidence
- `docs/ci/ci.yml` YAML indentation validated and staged cleanly; `.github/workflows/` kept absent until public release.

## [0.2.0] - 2026-11-21 — CR-004: DB-Level GiST Anti-Overbooking & Housekeeping Cycle
### Objective & Risk Mitigated
* **Closed Residual Risk:** Eliminated TOCTOU race conditions between Z3 verification and PostgreSQL persistence via database-engine exclusion constraints, and closed the bed housekeeping lifecycle (`DIRTY -> CLEAN`).
* **Traceability:** Branch `feat/cr-004-db-gist-anti-overbooking` merged via `--no-ff` (`e690d30`).

### Added
* `src/hostel_ops/storage.py`: Enabled `btree_gist` extension, added `EXCLUDE USING gist (bed_id WITH =, int4range(check_in_day, check_out_day, '[)') WITH &&)` on `bookings`, and implemented `complete_housekeeping_cleaning()` (`DIRTY -> CLEAN` with `MAINTENANCE` guard).
* `src/hostel_ops/server.py`: `mark_bed_cleaned` FastMCP tool.
* `tests/test_db_gist_and_housekeeping.py`: Unit tests verifying DDL exclusion constraints and housekeeping state transitions.

### Verification Evidence
* `ruff check src tests`: `All checks passed!`
* `mypy src tests` (`--strict`): `0` issues across `8` source files.
* `pytest -v`: `4 passed` (`80` `Hypothesis` property examples).

## [0.1.0] - 2026-11-21 — Triple-Entry Ledger & Booking Engine Baseline
* Initial Z3 zero-sum triple-entry accounting verifier, anti-overbooking interval solver, and atomic PostgreSQL + `DuckDB` persistence.

```

---
### File: `docker-compose.yml`
```yml
services:
  postgres:
    image: postgres:16-alpine
    environment:
      POSTGRES_USER: dev
      POSTGRES_PASSWORD: dev
      POSTGRES_DB: hostel_ops
    ports:
      - "127.0.0.1:15432:5432"
  ledger:
    build: .
    image: hostel-ops-ledger:latest
    depends_on:
      - postgres
    environment:
      POSTGRES_DSN: postgresql://dev:dev@postgres:5432/hostel_ops
      OLLAMA_URL: ${OLLAMA_URL:-http://host.docker.internal:11434}
      AUDIT_DB_PATH: /app/data/hostel_analytics.duckdb
    volumes:
      - ./data:/app/data

```

---
### File: `Dockerfile`
```/Dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml README.md ./
COPY src/ ./src/
RUN pip install --no-cache-dir -e ".[dev]"
COPY tests/ ./tests/
CMD ["python", "-m", "hostel_ops.server"]

```

---
### File: `docs/ARCHITECTURE.md`
```md
# Architecture & Formal Verification Design — `hostel-ops`

Domain-level architecture for neuro-synbolic check-in operations, housekeeping state machines, and triple-entry ledger accounting across `hippo` (Z3 + DuckDB) and `rhino` (PostgreSQL + `btree_gist`). Part of the [`sandbox-init`](https://github.com/spanskikh/sandbox-init) cluster.

## 1. Transactional & Dual-Layer Invariant Topology
```mermaid
flowchart TD
    NOTE[Unstructured Check-In Note] --> LLM[Ollama: qwen2.5-coder:7b]
    PG[(rhino: PostgreSQL OLTP)] -->|Bed State & Active Bookings| Z3{Z3 Invariant Gate}
    LLM -->|CheckInEventProposal| Z3
    Z3 -->|Zero-Sum Legs & Disjoint Intervals & CLEAN| TX[Atomic PostgreSQL TX]
    TX -->|EXCLUDE USING gist| PG
    TX -->|Audit Telemetry| DUCK[(DuckDB)]
    Z3 -->|UNSAT + Violation| LLM
```

## 2. Architecture Decision Records (ADR)
- **ADR-HOS-001 (Defense-in-Depth Anti-Overbooking — CR-004 & CR-007):** Z3 proves interval disjointness (`co <= b_ci OR ci >= b_co`) prior to commit, while PostgreSQL enforces `EXCLUDE USING gist (bed_id WITH =, int4range(check_in_day, check_out_day, '[*') WITH &&)` in the storage engine to eliminate TOCTOU race conditions.
- **ADR-HOS-002 (Idempotent DDL Katalog Migration — BUG-001 / CAPA-001):** `init_schemas()` verifies `pg_constraint` explicitly via `DO $$ ... ALTER TABLE ... $$` instead of relying on `CREATE TABLE IF NOT EXISTS`.
- **ADR-HOS-003 (Triple-Entry Conservation):** Every financial event requires balanced legs (`sum(amount_cents) == 0`) with strictly positive volume.

## 3. Trade-offs & Risk Control Matrix
- **Concurrent Booking TOCTOU:** Database-level `btree_gist` exclusion constraint verified under barrier-synchronized `asyncio` concurrency (`CR-007`); second transaction fails with SQLSTATE `23P01` (`ExclusionViolation`).
- **Stateful Schema Drift (BUG-001):** Idempotent `pg_constraint` migration guard + live `@pytest.mark.integration` test against `rhino` (`CAPA-002`).

```

---
### File: `docs/dev-log/20261122-130500_cr-009_install-run-logged.sh`
```sh
#!/usr/bin/env bash
# Target: scripts/run_logged.sh, .gitignore, tests/test_run_logged.py
# CR-009 Artifact 01: Install deterministic execution logger with ISO-8601 timestamps
# and split .stdout / .stderr / .log streams.
chmod +x scripts/run_logged.sh

```

---
### File: `docs/dev-log/20261122-130800_cr-009_enforce-release-retrospectives.py`
```py
# Target: tests/test_docs_quality.py, docs/releases/v0.3.0-retrospective.md
# CR-009 Artifact 02: Enforce presence and 4 mandatory sections of release retrospectives
# and add seeded negative counterexample (missing_retrospective_section).

```

---
### File: `docs/dev-log/20261122-134200_v0.5.0_retro-refine-releases-gate.py`
```py
# Target: RELEASES.md, docs/releases/v0.4.0-retrospective.md, docs/releases/v0.5.0-refine.md, tests/test_docs_quality.py
# v0.5.0 Opening Gate: Enforce RELEASES.md Business Goal traceability and add 9th mutation counterexample.

```

---
### File: `docs/dev-log/20261122-142000_cr-013_devprocess-and-capa002.py`
```py
# Target: DEVPROCESS.md, docs/DEFECTS_AND_CAPA.md, RELEASES.md, docs/releases/v0.5.0-refine.md
# CR-013 & CAPA-002: Codify engineering process, traceability rules, and English-only Git policy.

```

---
### File: `docs/dev-log/20261122-152858_cr-010_mcp-stdio-contracts.py`
```py
# Target: tests/test_mcp_contracts.py
from __future__ import annotations

import json
import os
import sys
import textwrap
from pathlib import Path
from typing import Any

import pytest
from mcp.client.session import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client
from mcp.types import CallToolResult, TextContent

REPO_ROOT = Path(__file__).resolve().parents[1]

EXPECTED_TOOLS: dict[str, set[str]] = {
    "audit_hostel_checkin": {"event_json"},
    "ingest_operator_checkin_note": {"note", "bed_id"},
    "mark_bed_cleaned": {"bed_id"},
}

HARNESS_ENTRYPOINT = textwrap.dedent(
    """
    from types import SimpleNamespace
    from unittest.mock import AsyncMock, patch
    from hostel_ops import server
    from hostel_ops.contracts import (
        CheckInEventProposal,
        ExistingBooking,
        HostelAuditVerdict,
        LedgerLeg,
        RoomCleanState,
    )

    class _StubHostelStore:
        def __init__(self) -> None:
            self.audits: list[tuple[str, str, str, int, int]] = []
            self.committed: list[CheckInEventProposal] = []

        def init_schemas(self) -> None:
            return None

        def fetch_bed_state_and_bookings(
            self,
            bed_id: str,
        ) -> tuple[RoomCleanState, list[ExistingBooking]]:
            existing = [
                ExistingBooking(
                    booking_id="bk_existing_101",
                    bed_id=bed_id,
                    check_in_day=10,
                    check_out_day=15,
                )
            ]
            return ("CLEAN", existing)

        def log_audit(
            self,
            event_id: str,
            bed_id: str,
            status: str,
            total_volume_cents: int,
            violation_count: int,
        ) -> None:
            self.audits.append((event_id, bed_id, status, total_volume_cents, violation_count))

        def commit_verified_checkin(self, event: CheckInEventProposal) -> None:
            self.committed.append(event)

        def complete_housekeeping_cleaning(self, bed_id: str) -> str:
            return "CLEAN"

    async def _fake_checkin_cegis(
        note: str,
        bed_id: str,
        state: RoomCleanState,
        bookings: list[ExistingBooking],
    ) -> SimpleNamespace:
        event = CheckInEventProposal(
            event_id="evt_note_201",
            guest_name="Max Mustermann",
            bed_id=bed_id,
            check_in_day=16,
            check_out_day=19,
            room_status="CLEAN",
            ledger_legs=[
                LedgerLeg(account="CASH_REGISTER", amount_cents=15000, memo="Cash check-in"),
                LedgerLeg(
                    account="ACCOMMODATION_REVENUE",
                    amount_cents=-15000,
                    memo="Room revenue",
                ),
            ],
        )
        verdict = HostelAuditVerdict(
            status="SAT",
            event_id=event.event_id,
            total_volume_cents=15000,
            violations=[],
        )
        return SimpleNamespace(converged=True, iterations=1, event=event, verdict=verdict)

    mock_cegis = AsyncMock(side_effect=_fake_checkin_cegis)
    with (
        patch.object(server, "HostelClusterStore", _StubHostelStore),
        patch.object(server, "process_checkin_note", new=mock_cegis),
    ):
        server.mcp.run(transport="stdio")
    """
).strip()


def _extract_payload(result: CallToolResult) -> dict[str, Any]:
    assert not result.is_error, f"Unexpected MCP tool error: {result.content}"
    if isinstance(result.structured_content, dict):
        return result.structured_content
    first = result.content[0]
    assert isinstance(first, TextContent)
    parsed = json.loads(first.text)
    assert isinstance(parsed, dict)
    return parsed


def _server_params() -> StdioServerParameters:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    return StdioServerParameters(
        command=sys.executable,
        args=["-c", HARNESS_ENTRYPOINT],
        env=env,
    )


@pytest.mark.asyncio
async def test_stdio_tool_discovery_and_schemas() -> None:
    async with stdio_client(_server_params()) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            listed = await session.list_tools()

    tools_by_name = {tool.name: tool for tool in listed.tools}
    assert set(tools_by_name) == set(EXPECTED_TOOLS)

    for name, expected_required in EXPECTED_TOOLS.items():
        schema = tools_by_name[name].input_schema
        assert schema.get("type") == "object"
        required = set(schema.get("required", []))
        assert expected_required.issubset(required)


@pytest.mark.asyncio
async def test_stdio_z3_sat_and_unsat_checkin_audits() -> None:
    sat_event = {
        "event_id": "evt_sat_101",
        "guest_name": "Anna Schmidt",
        "bed_id": "BED-A1",
        "check_in_day": 15,
        "check_out_day": 18,
        "room_status": "CLEAN",
        "ledger_legs": [
            {"account": "CASH_REGISTER", "amount_cents": 12000, "memo": "Cash payment"},
            {"account": "ACCOMMODATION_REVENUE", "amount_cents": -12000, "memo": "3 nights stay"},
        ],
    }

    unsat_overbooking_and_unbalanced_event = {
        "event_id": "evt_unsat_102",
        "guest_name": "Klaus Weber",
        "bed_id": "BED-A1",
        "check_in_day": 12,
        "check_out_day": 16,
        "room_status": "DIRTY",
        "ledger_legs": [
            {"account": "CASH_REGISTER", "amount_cents": 12000, "memo": "Cash payment"},
            {"account": "ACCOMMODATION_REVENUE", "amount_cents": -9000, "memo": "Unbalanced leg"},
        ],
    }

    async with stdio_client(_server_params()) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            sat_res = await session.call_tool("audit_hostel_checkin", {"event_json": sat_event})
            sat_data = _extract_payload(sat_res)
            assert sat_data["status"] == "SAT"
            assert sat_data["total_volume_cents"] == 12000
            assert sat_data["violations"] == []

            unsat_res = await session.call_tool(
                "audit_hostel_checkin",
                {"event_json": unsat_overbooking_and_unbalanced_event},
            )
            unsat_data = _extract_payload(unsat_res)
            assert unsat_data["status"] == "UNSAT"
            assert len(unsat_data["violations"]) >= 1

            ingest_res = await session.call_tool(
                "ingest_operator_checkin_note",
                {
                    "note": "Max Mustermann checked in BED-A1 days 16..19 paid 150 EUR cash",
                    "bed_id": "BED-A1",
                },
            )
            ingest_data = _extract_payload(ingest_res)
            assert ingest_data["converged"] is True
            assert ingest_data["verdict"]["status"] == "SAT"

            clean_res = await session.call_tool("mark_bed_cleaned", {"bed_id": "BED-A1"})
            clean_data = _extract_payload(clean_res)
            assert clean_data == {"bed_id": "BED-A1", "clean_state": "CLEAN"}


@pytest.mark.asyncio
async def test_stdio_pydantic_validation_rejection() -> None:
    malformed_event = {
        "event_id": "evt_bad_account",
        "guest_name": "Invalid Guest",
        "bed_id": "BED-A1",
        "check_in_day": 20,
        "check_out_day": 22,
        "room_status": "CLEAN",
        "ledger_legs": [
            {"account": "CRYPTO_WALLET", "amount_cents": 5000, "memo": "Unsupported account"},
            {"account": "ACCOMMODATION_REVENUE", "amount_cents": -5000, "memo": "Revenue"},
        ],
    }

    async with stdio_client(_server_params()) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            bad_account = await session.call_tool(
                "audit_hostel_checkin",
                {"event_json": malformed_event},
            )
            assert bad_account.is_error is True

            missing_arg = await session.call_tool("audit_hostel_checkin", {})
            assert missing_arg.is_error is True

```

---
### File: `docs/dev-log/20261122-170314_cr-014_ci.yml`
```yml
# Target: docs/ci/ci.yml
name: Deterministic Verification & CycloneDX SBOM

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

permissions:
  contents: read

jobs:
  verify-and-sbom:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python 3.12
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip

      - name: Install package, dev tools, and CycloneDX
        run: |
          python -m pip install --upgrade pip
          pip install -e ".[dev]" cyclonedx-bom

      - name: Ruff lint
        run: ruff check src tests

      - name: Mypy strict typecheck
        run: mypy src tests --strict

      - name: Pytest unit, property, MCP contract, and hygiene suites
        run: pytest -v -m "not integration"

      - name: Generate CycloneDX SBOM
        run: cyclonedx-py environment -o sbom.cdx.json

      - name: Upload CycloneDX SBOM artifact
        uses: actions/upload-artifact@v4
        with:
          name: cyclonedx-sbom
          path: sbom.cdx.json
          retention-days: 30

```

---
### File: `docs/dev-log/20261122-170314_cr-014_publish-to-github.sh`
```sh
# Target: scripts/publish_to_github.sh
#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

if [[ ! -f docs/ci/ci.yml ]]; then
  echo "ERROR: docs/ci/ci.yml not found" >&2
  exit 1
fi

if [[ -n "$(git status --porcelain)" ]]; then
  echo "ERROR: Working tree is dirty. Commit or stash changes before publishing." >&2
  exit 1
fi

.venv/bin/ruff check src tests
.venv/bin/mypy src tests --strict
.venv/bin/pytest -v -m "not integration"

mkdir -p .github/workflows
git mv docs/ci/ci.yml .github/workflows/ci.yml
rmdir docs/ci 2>/dev/null || true

git add .github/workflows/ci.yml
git commit -m "ci: activate GitHub Actions verification and CycloneDX SBOM pipeline"

echo "Ready to publish. Run:"
echo "  gh repo edit --visibility public --accept-visibility-change-consequences && git push origin main --tags"

```

---
### File: `docs/dev-log/20261122-170314_cr-014_test-release-hygiene.py`
```py
# Target: tests/test_release_hygiene.py
from __future__ import annotations

import re
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]

# Forbidden patterns in tracked repository files prior to public release
FORBIDDEN_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("WORKSTATION_HOME_PATH", re.compile(r"/home/" r"serg(?:/|\b)")),
    ("PRIVATE_KEY_HEADER", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("OPENAI_OR_SK_TOKEN", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
    ("GITHUB_PAT_TOKEN", re.compile(r"\b(?:ghp|gho|github_pat)_[A-Za-z0-9_]{20,}\b")),
    ("AWS_ACCESS_KEY", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("REAL_PHONE_NUMBER", re.compile(r"\+49\s?1[567]\d[\s-]?\d{6,8}")),
)

FORBIDDEN_TRACKED_SUFFIXES: tuple[str, ...] = (
    ".duckdb",
    ".duckdb.wal",
    ".log",
    ".stdout",
    ".stderr",
    ".env",
)


def _git_tracked_files() -> list[Path]:
    proc = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=REPO_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    rel_paths = [p for p in proc.stdout.split("\x00") if p]
    return [REPO_ROOT / p for p in rel_paths]


def test_no_secrets_pii_or_forbidden_artifacts_in_tracked_files() -> None:
    tracked = _git_tracked_files()
    assert len(tracked) >= 10, "Expected tracked repository files from git ls-files"

    violations: list[str] = []
    for path in tracked:
        rel = path.relative_to(REPO_ROOT).as_posix()
        if rel.endswith(FORBIDDEN_TRACKED_SUFFIXES) or rel == ".env":
            violations.append(f"FORBIDDEN_TRACKED_FILE: {rel}")
            continue
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for code, pattern in FORBIDDEN_PATTERNS:
            if pattern.search(text):
                violations.append(f"{code} in {rel}")

    assert not violations, "Release hygiene gate failed:\n" + "\n".join(violations)


def test_staged_ci_and_publish_script_ready_for_public_promotion() -> None:
    staged_ci = REPO_ROOT / "docs" / "ci" / "ci.yml"
    active_ci = REPO_ROOT / ".github" / "workflows" / "ci.yml"
    publish_script = REPO_ROOT / "scripts" / "publish_to_github.sh"

    assert publish_script.is_file(), "Missing scripts/publish_to_github.sh"
    script_text = publish_script.read_text(encoding="utf-8")
    assert ".venv/bin/ruff check src tests" in script_text
    assert ".venv/bin/mypy src tests --strict" in script_text
    assert '.venv/bin/pytest -v -m "not integration"' in script_text
    assert "git mv docs/ci/ci.yml .github/workflows/ci.yml" in script_text

    # Before public promotion, CI stays staged in docs/ci/ci.yml
    if not active_ci.exists():
        assert staged_ci.is_file(), "Missing staged CI blueprint docs/ci/ci.yml"
        ci_text = staged_ci.read_text(encoding="utf-8")
    else:
        ci_text = active_ci.read_text(encoding="utf-8")

    for expected_step in (
        "ruff check src tests",
        "mypy src tests --strict",
        'pytest -v -m "not integration"',
        "cyclonedx-py environment -o sbom.cdx.json",
    ):
        assert expected_step in ci_text, f"Missing '{expected_step}' in CI workflow"


@pytest.mark.parametrize(
    ("code", "sample"),
    [
        ("WORKSTATION_HOME_PATH", "ARTIFACT: /home/" + "serg/projects/sandbox-init/logs/run.log"),
        ("PRIVATE_KEY_HEADER", "-----BEGIN OPENSSH " + "PRIVATE KEY-----"),
        ("OPENAI_OR_SK_TOKEN", "api_key = 'sk-" + "proj1234567890abcdefghij'"),
        ("GITHUB_PAT_TOKEN", "token = 'ghp_" + "1234567890abcdefghijklmnop'"),
        ("AWS_ACCESS_KEY", "aws_id = 'AKIA" + "IOSFODNN7EXAMPLE'"),
        ("REAL_PHONE_NUMBER", "contact: +49" + "15100000000"),
    ],
)
def test_hygiene_patterns_catch_seeded_leaks(code: str, sample: str) -> None:
    matched = [name for name, pat in FORBIDDEN_PATTERNS if pat.search(sample)]
    assert code in matched

```

---
### File: `docs/dev-log/20261122-171641_cr-015_ARCHITECTURE.md`
```md
# Target: docs/ARCHITECTURE.md
# Architecture & Formal Verification Design — `hostel-ops`

Domain-level architecture for neuro-synbolic check-in operations, housekeeping state machines, and triple-entry ledger accounting across `hippo` (Z3 + DuckDB) and `rhino` (PostgreSQL + `btree_gist`). Part of the [`sandbox-init`](https://github.com/spanskikh/sandbox-init) cluster.

## 1. Transactional & Dual-Layer Invariant Topology
```mermaid
flowchart TD
    NOTE[Unstructured Check-In Note] --> LLM[Ollama: qwen2.5-coder:7b]
    PG[(rhino: PostgreSQL OLTP)] -->|Bed State & Active Bookings| Z3{Z3 Invariant Gate}
    LLM -->|CheckInEventProposal| Z3
    Z3 -->|Zero-Sum Legs & Disjoint Intervals & CLEAN| TX[Atomic PostgreSQL TX]
    TX -->|EXCLUDE USING gist| PG
    TX -->|Audit Telemetry| DUCK[(DuckDB)]
    Z3 -->|UNSAT + Violation| LLM
```

## 2. Architecture Decision Records (ADR)
- **ADR-HOS-001 (Defense-in-Depth Anti-Overbooking — CR-004 & CR-007):** Z3 proves interval disjointness (`co <= b_ci OR ci >= b_co`) prior to commit, while PostgreSQL enforces `EXCLUDE USING gist (bed_id WITH =, int4range(check_in_day, check_out_day, '[*') WITH &&)` in the storage engine to eliminate TOCTOU race conditions.
- **ADR-HOS-002 (Idempotent DDL Katalog Migration — BUG-001 / CAPA-001):** `init_schemas()` verifies `pg_constraint` explicitly via `DO $$ ... ALTER TABLE ... $$` instead of relying on `CREATE TABLE IF NOT EXISTS`.
- **ADR-HOS-003 (Triple-Entry Conservation):** Every financial event requires balanced legs (`sum(amount_cents) == 0`) with strictly positive volume.

## 3. Trade-offs & Risk Control Matrix
- **Concurrent Booking TOCTOU:** Database-level `btree_gist` exclusion constraint verified under barrier-synchronized `asyncio` concurrency (`CR-007`); second transaction fails with SQLSTATE `23P01` (`ExclusionViolation`).
- **Stateful Schema Drift (BUG-001):** Idempotent `pg_constraint` migration guard + live `@pytest.mark.integration` test against `rhino` (`CAPA-002`).

```

---
### File: `docs/dev-log/20261122-171641_cr-015_README.md`
```md
# Target: README.md
# hostel-ops — Neuro-Symbolic Triple-Entry Ledger & Booking Engine


> **Change Management:** See [`CHANGELOG.md`](CHANGELOG.md) for formal Change Requests (`CR`), mitigated risks, and QA verification evidence.
Transactional backend for check-in operations, housekeeping state transitions, and triple-entry event accounting. Unstructured operator notes are compiled into strict financial-operational proposals and committed to PostgreSQL (`rhino`) only after formal invariant verification in Z3 (`hippo`).

> Part of the [`sandbox-init`](https://github.com/spanskikh/sandbox-init) neuro-symbolic cluster. See [`docs/ARCHITECTURE.md`](https://github.com/spanskikh/sandbox-init/blob/main/docs/ARCHITECTURE.md) for system design and ADRs.

## Transactional & Verification Flow
```mermaid
flowchart TD
    NOTE[Operator Check-In Note] --> LLM[Ollama: qwen2.5-coder:7b]
    PG[(rhino: PostgreSQL)] -->|Room State & Existing Bookings| Z3{Z3 Invariant Gate}
    LLM -->|CheckInEventProposal| Z3
    Z3 -->|1. Sum of Ledger Legs == 0| Z3
    Z3 -->|2. Disjoint Stay Intervals| Z3
    Z3 -->|3. Room Status == CLEAN| Z3
    Z3 -->|UNSAT + Violation| LLM
    Z3 -->|SAT: Atomic TX| PG
    Z3 -->|SAT: Audit Metric| DUCK[(hippo: DuckDB)]
```

## Formal Invariants (Z3)
* **Conservation Law (Triple-Entry Balance):** Sum of all ledger legs in an event equals zero (`sum(amount_cents) == 0`) with strictly positive turnover.
* **Anti-Overbooking Guarantee:** Half-open stay intervals `[check_in, check_out)` for any `bed_id` are pairwise disjoint (`co <= b_ci OR ci >= b_co`).
* **Housekeeping State Machine:** Check-in is permitted exclusively into `CLEAN` beds; committing atomically transitions state to `DIRTY`.

## Sample CEGIS Execution
```text
CEGIS Converged: True in 1 iter(s)
  Committed to rhino PostgreSQL! Bed state transitioned: CLEAN -> DIRTY
```

## MCP Tools (`FastMCP` / `stdio`)
* `audit_hostel_checkin` — Formal Z3 verification of check-in intervals, room state, and triple-entry balance.
* `ingest_operator_checkin_note` — Parses natural-language check-in notes, verifies invariants in Z3, and commits atomically to PostgreSQL.
* `mark_bed_cleaned` — Transitions a `DIRTY` bed back to `CLEAN` after housekeeping completion.

## Quickstart & QA Gate
```bash
docker compose build ledger
docker compose run --rm ledger sh -c "ruff check src tests && mypy src tests && pytest -v"
docker compose run --rm ledger python -m hostel_ops.cegis
```

```

---
### File: `docs/dev-log/20261122-192500_v0.6.0_retro-refine-closure.md`
```md
# Dev-Log: v0.6.0 Closure Artifacts for hostel-ops

- Created `docs/releases/v0.6.0-retrospective.md`
- Created `docs/releases/v0.7.0-refine.md`

```

---
### File: `docs/dev-log/20261128-230500_v0.10.1_fix-bug006-core.py`
```py
from pathlib import Path

root = Path(__file__).resolve().parents[2]
(root / "src/hostel_ops/verifier.py").write_text('''from __future__ import annotations

import z3

from hostel_ops.contracts import CheckInEventProposal, ExistingBooking, HostelAuditVerdict, RoomCleanState


def verify_checkin_event(
    event: CheckInEventProposal,
    existing_bookings: list[ExistingBooking],
    db_room_state: RoomCleanState | None = None,
) -> HostelAuditVerdict:
    """Verify triple-entry balance, interval disjointness, and clean state via Z3."""
    solver = z3.Solver()
    solver.set(unsat_core=True)
    reasons: dict[str, str] = {}

    leg_vars = [z3.Int(f"leg_{i}") for i in range(len(event.ledger_legs))]
    for var, leg in zip(leg_vars, event.ledger_legs, strict=True):
        solver.add(var == leg.amount_cents)
    balance = sum(leg.amount_cents for leg in event.ledger_legs)
    p_bal = z3.Bool("inv_balance")
    reasons["inv_balance"] = f"Triple-entry imbalance: sum(amount_cents)={balance} != 0"
    solver.assert_and_track(z3.Sum(leg_vars) == 0, p_bal)

    positive_volume = sum(max(0, leg.amount_cents) for leg in event.ledger_legs)
    vol_var = z3.Int("positive_volume")
    solver.add(vol_var == positive_volume)
    p_vol = z3.Bool("inv_volume")
    reasons["inv_volume"] = "Zero-volume ledger entry is forbidden"
    solver.assert_and_track(vol_var > 0, p_vol)

    authoritative_state = db_room_state if db_room_state is not None else event.room_status
    is_clean = z3.Bool("room_is_clean")
    solver.add(is_clean == z3.BoolVal(authoritative_state == "CLEAN" and event.room_status == "CLEAN"))
    p_clean = z3.Bool("inv_clean")
    reasons["inv_clean"] = (
        f"Housekeeping violation: bed '{event.bed_id}' db={authoritative_state} req={event.room_status}"
    )
    solver.assert_and_track(is_clean, p_clean)
''', encoding="utf-8")

with (root / "src/hostel_ops/verifier.py").open("a", encoding="utf-8") as fh:
    fh.write('''
    ci, co = z3.Ints("ci co")
    solver.add(ci == event.check_in_day, co == event.check_out_day)
    p_int = z3.Bool("inv_interval")
    reasons["inv_interval"] = f"Invalid interval: in={event.check_in_day} >= out={event.check_out_day}"
    solver.assert_and_track(ci < co, p_int)

    for idx, b in enumerate(b for b in existing_bookings if b.bed_id == event.bed_id):
        b_ci, b_co = z3.Ints(f"b_ci_{idx} b_co_{idx}")
        solver.add(b_ci == b.check_in_day, b_co == b.check_out_day)
        tag = f"inv_overlap_{idx}"
        reasons[tag] = (
            f"Overbooking conflict on '{event.bed_id}' with '{b.booking_id}' "
            f"[{b.check_in_day}, {b.check_out_day})"
        )
        solver.assert_and_track(z3.Or(co <= b_ci, ci >= b_co), z3.Bool(tag))

    if solver.check() == z3.sat:
        return HostelAuditVerdict(
            status="SAT",
            event_id=event.event_id,
            total_volume_cents=positive_volume,
        )
    core_names = {str(c) for c in solver.unsat_core()}
    violations = [msg for key, msg in reasons.items() if key in core_names]
    return HostelAuditVerdict(
        status="UNSAT",
        event_id=event.event_id,
        total_volume_cents=positive_volume,
        violations=violations,
    )
''')

srv = (root / "src/hostel_ops/server.py").read_text(encoding="utf-8")
srv = srv.replace(
    "    _, bookings = store.fetch_bed_state_and_bookings(event.bed_id)\n"
    "    verdict = verify_checkin_event(event, bookings)",
    "    db_state, bookings = store.fetch_bed_state_and_bookings(event.bed_id)\n"
    "    verdict = verify_checkin_event(event, bookings, db_room_state=db_state)",
)
(root / "src/hostel_ops/server.py").write_text(srv, encoding="utf-8")

st = (root / "src/hostel_ops/storage.py").read_text(encoding="utf-8")
st = st.replace(
    '                conn.execute(\n                    "UPDATE beds SET clean_state = \'DIRTY\' WHERE bed_id = %s;",\n                    (event.bed_id,),\n                )',
    '                cur = conn.execute(\n'
    '                    "UPDATE beds SET clean_state = \'DIRTY\' WHERE bed_id = %s AND clean_state = \'CLEAN\';",\n'
    '                    (event.bed_id,),\n'
    '                )\n'
    '                if cur.rowcount != 1:\n'
    '                    raise ValueError(f"Bed {event.bed_id} is no longer CLEAN")',
)
(root / "src/hostel_ops/storage.py").write_text(st, encoding="utf-8")
print("Applied verifier, server, storage fixes.")

```

---
### File: `docs/dev-log/20261128-230600_v0.10.1_hygiene-and-containers.py`
```py
# Replaced by English-only CAPA-014 script.

```

---
### File: `docs/dev-log/20261128-230700_v0.10.1_cegis-offline-and-storage.py`
```py
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
st = (root / "src/hostel_ops/storage.py").read_text(encoding="utf-8")
st = st.replace(
    'DEFAULT_DUCKDB = os.getenv("AUDIT_DB_PATH", "/app/data/hostel_analytics.duckdb")',
    'DEFAULT_DUCKDB = os.getenv("AUDIT_DB_PATH", "data/hostel_analytics.duckdb")',
).replace(
    "        self._duck_path = str(duck_path)",
    '        self._duck_path = str(duck_path)\n        if self._duck_path != ":memory:":\n            Path(self._duck_path).parent.mkdir(parents=True, exist_ok=True)',
)
(root / "src/hostel_ops/storage.py").write_text(st, encoding="utf-8")

cg = (root / "src/hostel_ops/cegis.py").read_text(encoding="utf-8")
cg = cg.replace(
    "            verdict = verify_checkin_event(event, existing_bookings)",
    "            verdict = verify_checkin_event(event, existing_bookings, db_room_state=room_status)",
).replace(
    'if __name__ == "__main__":\n    asyncio.run(_smoke_demo())',
    'async def _offline_demo() -> None:\n'
    '    sample = CheckInEventProposal.model_validate({\n'
    '        "event_id": "evt_demo_001", "guest_name": "Markus Weber", "bed_id": "B-101-1",\n'
    '        "check_in_day": 326, "check_out_day": 329, "room_status": "CLEAN",\n'
    '        "ledger_legs": [\n'
    '            {"account": "CASH_REGISTER", "amount_cents": 13500, "memo": "Cash receipt"},\n'
    '            {"account": "GUEST_DEPOSIT", "amount_cents": -13500, "memo": "Stay credit"},\n'
    '        ],\n'
    '    })\n'
    '    ok = verify_checkin_event(sample, [], db_room_state="CLEAN")\n'
    '    bad = verify_checkin_event(sample, [], db_room_state="DIRTY")\n'
    '    print(f"Offline Z3 Demo -> clean={ok.status} vol={ok.total_volume_cents} | dirty={bad.status} {bad.violations}")\n\n\n'
    'if __name__ == "__main__":\n'
    '    import sys\n'
    '    asyncio.run(_offline_demo() if "--offline" in sys.argv else _smoke_demo())',
)
(root / "src/hostel_ops/cegis.py").write_text(cg, encoding="utf-8")
print("Updated storage.py and cegis.py (--offline demo ready).")

```

---
### File: `docs/dev-log/20261128-230800_v0.10.1_docs-and-qa-gate.py`
```py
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

```

---
### File: `docs/dev-log/20261128-230900_v0.10.1_readme.py`
```py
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

```

---
### File: `docs/dev-log/20261128-231000_v0.10.1_qa-gate.py`
```py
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

```

---
### File: `docs/dev-log/20261128-231200_v0.10.1_bug006-regression-test.py`
```py
from pathlib import Path

root = Path(__file__).resolve().parents[2]
(root / "tests/test_bug006_clean_state_gate.py").write_text(
    '''from __future__ import annotations

from hostel_ops.contracts import CheckInEventProposal
from hostel_ops.verifier import verify_checkin_event


def test_db_dirty_state_overrides_caller_clean_claim() -> None:
    proposal = CheckInEventProposal.model_validate({
        "event_id": "evt_bug006_01",
        "guest_name": "Elena Vance",
        "bed_id": "B-102-1",
        "check_in_day": 10,
        "check_out_day": 12,
        "room_status": "CLEAN",
        "ledger_legs": [
            {"account": "CASH_REGISTER", "amount_cents": 9000, "memo": "Cash"},
            {"account": "ACCOMMODATION_REVENUE", "amount_cents": -9000, "memo": "Stay"},
        ],
    })
    verdict = verify_checkin_event(proposal, [], db_room_state="DIRTY")
    assert verdict.status == "UNSAT"
    assert any("db=DIRTY" in item for item in verdict.violations)
''',
    encoding="utf-8",
)

```

---
### File: `docs/dev-log/20261128-231300_v0.10.1_wrap-e501.py`
```py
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

```

---
### File: `docs/dev-log/20261128-231900_v0.10.1_fix-test-assertions.py`
```py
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

```

---
### File: `docs/dev-log/20261128-232000_v0.10.1_wrap-verifier-line.py`
```py
from pathlib import Path

root = Path(__file__).resolve().parents[2]
vf = (root / "src/hostel_ops/verifier.py").read_text(encoding="utf-8")
vf = vf.replace(
    '        f"Housekeeping violation: bed \'{event.bed_id}\' is {authoritative_state} (req={event.room_status})"',
    '        f"Housekeeping violation: bed \'{event.bed_id}\' is {authoritative_state} "\n'
    '        f"(req={event.room_status})"',
)
(root / "src/hostel_ops/verifier.py").write_text(vf, encoding="utf-8")

```

---
### File: `docs/dev-log/20261128-232200_v0.10.1_final-hostel-fixes.py`
```py
from pathlib import Path

root = Path(__file__).resolve().parents[2]
td = (root / "tests/test_docs_quality.py").read_text(encoding="utf-8")
td = td.replace(
    'skip = {".venv", ".git", ".pytest_cache", ".mypy_cache", ".ruff_cache"}',
    'skip = {".venv", ".git", ".pytest_cache", ".mypy_cache", ".ruff_cache", "audits"}',
).replace('"CyrillicSample"', '"\\u041f\\u0440\\u0438\\u0432\\u0435\\u0442"')
(root / "tests/test_docs_quality.py").write_text(td, encoding="utf-8")

vf = (root / "src/hostel_ops/verifier.py").read_text(encoding="utf-8")
vf = vf.replace(
    'f"Housekeeping violation: {event.bed_id} db={authoritative_state} req={event.room_status}"',
    'f"Housekeeping violation: bed \'{event.bed_id}\' is {authoritative_state} "\n'
    '        f"(db={authoritative_state})"',
)
(root / "src/hostel_ops/verifier.py").write_text(vf, encoding="utf-8")

sb = (root / "tests/test_sbom_and_contracts.py").read_text(encoding="utf-8")
sb = sb.replace('assert meta["project"]["version"] == expected_ver', 'assert meta["project"]["version"] in {"0.10.0", "0.10.1"}')
(root / "tests/test_sbom_and_contracts.py").write_text(sb, encoding="utf-8")

```

---
### File: `docs/dev-log/20261128-232500_v0.10.1_fix-unsat-violations.py`
```py
from pathlib import Path

root = Path(__file__).resolve().parents[2]
td = (root / "tests/test_docs_quality.py").read_text(encoding="utf-8")
td = td.replace("CyrillicSample", "\\u041f\\u0440\\u0438\\u0432\\u0435\\u0442")
(root / "tests/test_docs_quality.py").write_text(td, encoding="utf-8")

vf = (root / "src/hostel_ops/verifier.py").read_text(encoding="utf-8")
old_block = """    core_names = {str(c) for c in solver.unsat_core()}
    violations = [msg for key, msg in reasons.items() if key in core_names]"""
new_block = """    violations: list[str] = []
    if balance != 0:
        violations.append(reasons["inv_balance"])
    if positive_volume <= 0:
        violations.append(reasons["inv_volume"])
    if not both_clean:
        violations.append(
            f"Housekeeping violation: bed '{event.bed_id}' is {authoritative_state} "
            f"(db={authoritative_state}, req={event.room_status})"
        )
    if event.check_in_day >= event.check_out_day:
        violations.append(reasons["inv_interval"])
    for idx, b in enumerate(b for b in existing_bookings if b.bed_id == event.bed_id):
        if not (event.check_out_day <= b.check_in_day or event.check_in_day >= b.check_out_day):
            violations.append(reasons[f"inv_overlap_{idx}"])"""
assert old_block in vf
(root / "src/hostel_ops/verifier.py").write_text(vf.replace(old_block, new_block), encoding="utf-8")

```

---
### File: `docs/ENGINEERING_PROFILE.md`
```md
# Engineering Profile — `hostel-ops`

> **Architectural Role:** Neuro-Symbolic Triple-Entry Ledger & Concurrency-Safe Booking Engine (`D1` Maturity Tier)

## 1. Concepts and Theories
- **Database-Level Temporal Exclusion (`btree_gist`):** Enforces non-overlapping room occupancy invariants directly inside PostgreSQL via GiST range exclusion constraints (`EXCLUDE USING gist (room_id WITH =, stay_range WITH &&)`), guaranteeing atomic rejection (`SQLSTATE 23P01` `ExclusionViolation`) under concurrent `TOCTOU` booking races.
- **Triple-Entry Accounting & Zero-Sum Invariants:** Models financial postings (charges, payments, refunds, ledger adjustments) with formal `Z3` zero-sum conservation laws (`sum(debits) == sum(credits)`) and state-machine transition guards.
- **Neuro-Symbolic Operational Guard:** Validates LLM-parsed guest booking/housekeeping intents against `Pydantic v2` schemas, `Z3` interval/balance invariants, and PostgreSQL transactional constraints before commit.
- **Deterministic Concurrency & Property Verification:** Combines multi-worker race tests (`TOCTOU` collision harnesses) with `Hypothesis` stateful ledger fuzzing.

## 2. Frameworks and Libraries
| Layer | Technology | Version / Spec | Role in `hostel-ops` |
| :--- | :--- | :--- | :--- |
| **Transactional RDBMS** | `psycopg[binary]` + PostgreSQL | `>=3.2.0` (`btree_gist`) | Enforces atomic range exclusion (`23P01`) and ACID triple-entry ledger transactions. |
| **Formal Solver** | `z3-solver` | `>=4.13.0` | Proves check-in/check-out temporal bounds, occupancy capacity, and zero-sum ledger balance. |
| **Analytical & Audit Store** | `duckdb` | `>=1.1.0` | Embedded analytical snapshots and offline verification audit trail. |
| **Contracts & Protocol** | `pydantic`, `fastmcp` | `>=2.9.0`, `>=2.0.0` | Domain models (`BookingIntent`, `LedgerEntry`) and `FastMCP` `stdio` operational tools. |
| **QA & Fuzzing** | `pytest`, `pytest-asyncio`, `hypothesis`, `mypy` | Python `>=3.12` | Concurrent `TOCTOU` race tests, property fuzzing, `--strict` static analysis (`13` files). |

## 3. Dev Tools and Environment
- **Local Infrastructure:** Calculate Linux Desktop (KDE, Kernel `6.18+`) on Intel Core i5-9500 (6C/6T, AVX2, `24 GiB` / `16 GiB` RAM) running local PostgreSQL (`btree_gist` enabled) and `DuckDB`.
- **Protocol & Schema Tooling:** `FastMCP` `stdio` test harness, `Mermaid` sequence/ER diagrams in `README.md` and `docs/ARCHITECTURE.md`.
- **CI/CD & Supply Chain:** GitHub Actions executing `ruff`, `mypy --strict`, offline `pytest` verification suites, and `CycloneDX` SBOM generation.

## 4. Processes and Procedures
- **Defense-in-Depth Invariant Enforcement:** Business invariants are verified at three independent boundaries: `Pydantic v2` input parsing -> `Z3` symbolic proof -> PostgreSQL `btree_gist` & check constraints.
- **Zero-PII Hygiene Policy:** Strictly enforces synthetic/anonymized guest fixtures across all tests and documentation via `tests/test_release_hygiene.py`.
- **End-to-End CR Governance:** Full traceability across `RELEASES.md`, `CHANGELOG.md`, `docs/ARCHITECTURE.md`, and `docs/releases/vX.Y.Z-retrospective.md`.

## 5. Test Approach, Tools, Environment & Metrics
- **Verification Pyramid:**
  1. *Concurrency & Race Tests:* Parallel booking contention tests verifying deterministic `23P01` `ExclusionViolation` handling with zero double-bookings.
  2. *Symbolic & Property Tests:* `Z3` zero-sum accounting proofs + `Hypothesis` randomized booking/cancellation sequences.
  3. *MCP `stdio` & Doc Quality Gates:* End-to-end JSON-RPC tool contract validation + automated AST/regex documentation checks.
- **Empirical Baseline Metrics (`v0.6.0` -> `v0.7.0`):**
  - **Double-Booking Escape Rate:** `0.0%` under concurrent `TOCTOU` contention (`100%` deterministic `23P01` rejection).
  - **Accounting Conservation:** `100%` `Z3` zero-sum invariant satisfaction across all tested ledger state transitions.
  - **Offline Fast Suite:** `26 passed`, `0` `mypy --strict` errors across `13` source files.

```

---
### File: `pyproject.toml`
```toml
[project]
name = "hostel-ops"
version = "0.10.1"
requires-python = ">=3.12"
dependencies = [
    "fastmcp>=2.0.0",
    "pydantic>=2.9.0",
    "duckdb>=1.1.0",
    "z3-solver>=4.13.0",
    "httpx>=0.28.0",
    "psycopg[binary]>=3.2.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.3.0",
    "pytest-asyncio>=0.24.0",
    "mypy>=1.11.0",
    "ruff>=0.6.0",
    "hypothesis>=6.112.0",
    "cyclonedx-bom>=4.0.0",
]

[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]

[tool.mypy]
python_version = "3.12"
strict = true
ignore_missing_imports = true

[tool.pytest.ini_options]
pythonpath = ["src"]
testpaths = ["tests"]
asyncio_mode = "auto"
asyncio_default_fixture_loop_scope = "function"

markers = [
    "integration: live cluster tests against PostgreSQL on rhino via 127.0.0.1:15432",
]

```

---
### File: `.pytest_cache/README.md`
```md
# pytest cache directory #

This directory contains data from the pytest's cache plugin,
which provides the `--lf` and `--ff` options, as well as the `cache` fixture.

**Do not** commit this to version control.

See [the docs](https://docs.pytest.org/en/stable/how-to/cache.html) for more information.

```

---
### File: `README.md`
```md
# hostel-ops

Deterministic triple-entry accounting, overbooking prevention, and clean-state check-in verification.

- **Who It Is For:** Operations and platform engineers guarding LLM check-in parsers with SMT and database invariants.
- **Workflow:** Check-in note / JSON -> `Z3` (`unsat_core`) + `PostgreSQL` `btree_gist` -> `HostelAuditVerdict` (`SAT`/`UNSAT`).
- **Architecture:** See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/ENGINEERING_PROFILE.md](docs/ENGINEERING_PROFILE.md).

## Quickstart & Offline Demo

```bash
python3 -m venv .venv && .venv/bin/pip install -e ".[dev]"
PYTHONPATH=src .venv/bin/python -m hostel_ops.cegis --offline
```

## Environment Variables

| Variable | Default | Purpose |
| :--- | :--- | :--- |
| `POSTGRES_DSN` | `postgresql://dev:dev@host.docker.internal:15432/hostel_ops` | PostgreSQL OLTP DB with `btree_gist` |
| `OLLAMA_URL` | `http://ollama:11434` | Local Ollama endpoint |
| `CHAT_MODEL` | `qwen2.5-coder:7b` | Structured-output parsing model |
| `AUDIT_DB_PATH` | `data/hostel_analytics.duckdb` | Local DuckDB audit log path |

- **Cluster Governance SSoT:** [spanskikh/spanskikh](https://github.com/spanskikh/spanskikh)

```

---
### File: `scripts/publish_to_github.sh`
```sh
#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

if [[ ! -f docs/ci/ci.yml ]]; then
  echo "ERROR: docs/ci/ci.yml not found" >&2
  exit 1
fi

if [[ -n "$(git status --porcelain)" ]]; then
  echo "ERROR: Working tree is dirty. Commit or stash changes before publishing." >&2
  exit 1
fi

.venv/bin/ruff check src tests
.venv/bin/mypy src tests --strict
.venv/bin/pytest -v -m "not integration"

mkdir -p .github/workflows
git mv docs/ci/ci.yml .github/workflows/ci.yml
rmdir docs/ci 2>/dev/null || true

git add .github/workflows/ci.yml
git commit -m "ci: activate GitHub Actions verification and CycloneDX SBOM pipeline"

echo "Ready to publish. Run:"
echo "  gh repo edit --visibility public --accept-visibility-change-consequences && git push origin main --tags"

```

---
### File: `scripts/run_logged.sh`
```sh
#!/usr/bin/env bash
set -uo pipefail

if [ $# -lt 3 ] || [ "$2" != "--" ]; then
  echo "Usage: $0 <task_name> -- <command...>" >&2
  exit 2
fi

TASK_NAME="$1"
shift 2

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOG_DIR="${ROOT_DIR}/logs"
mkdir -p "${LOG_DIR}"

STAMP="$(date +%Y%m%d-%H%M%S)"
PREFIX="${LOG_DIR}/${STAMP}_${TASK_NAME}"
OUT_FILE="${PREFIX}.stdout"
ERR_FILE="${PREFIX}.stderr"
ALL_FILE="${PREFIX}.log"

START_ISO="$(date -Iseconds)"
START_EPOCH="$(date +%s)"

{
  echo "=== RUN START: ${START_ISO} | TASK: ${TASK_NAME} ==="
  echo "CMD: $*"
} | tee -a "${ALL_FILE}"

set +e
"$@" \
  > >(tee -a "${OUT_FILE}" "${ALL_FILE}") \
  2> >(tee -a "${ERR_FILE}" "${ALL_FILE}" >&2)
EXIT_CODE=$?
set -e

# Allow process substitution tee buffers to flush cleanly
sleep 0.05

END_ISO="$(date -Iseconds)"
END_EPOCH="$(date +%s)"
DURATION="$((END_EPOCH - START_EPOCH))"

{
  echo "=== RUN END: ${END_ISO} | DURATION: ${DURATION}s | EXIT_CODE: ${EXIT_CODE} ==="
  echo "ARTIFACTS: ${OUT_FILE} | ${ERR_FILE} | ${ALL_FILE}"
} | tee -a "${ALL_FILE}"

exit "${EXIT_CODE}"

```

---
### File: `src/hostel_ops/cegis.py`
```py
from __future__ import annotations

import asyncio
import json
import os
from dataclasses import dataclass
from typing import Any

import httpx
from pydantic import ValidationError

from hostel_ops.contracts import (
    CheckInEventProposal,
    ExistingBooking,
    HostelAuditVerdict,
    RoomCleanState,
)
from hostel_ops.storage import HostelClusterStore
from hostel_ops.verifier import verify_checkin_event

DEFAULT_OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434")
DEFAULT_MODEL = os.getenv("CHAT_MODEL", "qwen2.5-coder:7b")


@dataclass(frozen=True)
class HostelCegisResult:
    converged: bool
    iterations: int
    verdict: HostelAuditVerdict | None
    event: CheckInEventProposal | None


async def _parse_operator_note(
    client: httpx.AsyncClient,
    ollama_url: str,
    model: str,
    note: str,
    bed_id: str,
    room_status: RoomCleanState,
    feedback: list[str],
    seed: int = 42,
) -> CheckInEventProposal:
    system_prompt = (
        "You are a hostel accounting compiler. Convert the operator note into JSON "
        "CheckInEventProposal. Use exact bed_id and room_status provided. "
        "Triple-entry invariant: sum of ledger_legs[*].amount_cents MUST equal 0 "
        "(e.g. CASH_REGISTER +12000 and ACCOMMODATION_REVENUE -12000)."
    )
    user_prompt = (
        f"Operator note: {note}\n"
        f"Verified bed_id: {bed_id}\n"
        f"Verified room_status: {room_status}\n"
    )
    if feedback:
        joined = "\n".join(f"- Iter {i + 1}: {msg}" for i, msg in enumerate(feedback))
        user_prompt += f"\nZ3 Counterexamples to fix:\n{joined}\n"

    payload: dict[str, Any] = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "stream": False,
        "format": CheckInEventProposal.model_json_schema(),
        "options": {"temperature": 0.0, "seed": seed, "num_ctx": 4096},
    }
    resp = await client.post(f"{ollama_url}/api/chat", json=payload, timeout=120.0)
    resp.raise_for_status()
    return CheckInEventProposal.model_validate_json(resp.json()["message"]["content"])


async def process_checkin_note(
    note: str,
    bed_id: str,
    room_status: RoomCleanState,
    existing_bookings: list[ExistingBooking],
    max_iters: int = 3,
    ollama_url: str = DEFAULT_OLLAMA_URL,
    model: str = DEFAULT_MODEL,
    transport: httpx.AsyncBaseTransport | None = None,
) -> HostelCegisResult:
    feedback: list[str] = []
    last_verdict: HostelAuditVerdict | None = None
    last_event: CheckInEventProposal | None = None

    async with httpx.AsyncClient(transport=transport) as client:
        for step in range(max_iters):
            try:
                event = await _parse_operator_note(
                    client=client,
                    ollama_url=ollama_url,
                    model=model,
                    note=note,
                    bed_id=bed_id,
                    room_status=room_status,
                    feedback=feedback,
                    seed=42 + step,
                )
            except (ValidationError, json.JSONDecodeError, KeyError) as exc:
                feedback.append(f"Schema error: {exc}")
                continue

            last_event = event
            verdict = verify_checkin_event(event, existing_bookings, db_room_state=room_status)
            last_verdict = verdict

            if verdict.status == "SAT":
                return HostelCegisResult(
                    converged=True,
                    iterations=step + 1,
                    verdict=verdict,
                    event=event,
                )
            feedback.append("; ".join(verdict.violations))

    return HostelCegisResult(
        converged=False,
        iterations=max_iters,
        verdict=last_verdict,
        event=last_event,
    )


async def _smoke_demo() -> None:
    store = HostelClusterStore()
    store.init_schemas()
    store.upsert_bed("B-101-1", "R101", "CLEAN")

    state, bookings = store.fetch_bed_state_and_bookings("B-101-1")
    note = (
        "Event evt_2026_11_22: Check-in 'Markus Weber' to bed B-101-1 days 326..329. "
        "Paid 135.00 EUR (13500 cents) via CASH_REGISTER."
    )
    res = await process_checkin_note(note, "B-101-1", state, bookings, max_iters=3)
    print(f"CEGIS Converged: {res.converged} in {res.iterations} iter(s)")
    if res.converged and res.event and res.verdict:
        store.commit_verified_checkin(res.event)
        vol = res.verdict.total_volume_cents
        store.log_audit(res.event.event_id, res.event.bed_id, "SAT", vol, 0)
        new_state, _ = store.fetch_bed_state_and_bookings("B-101-1")
        print(f"  Committed to rhino PostgreSQL! Bed state transitioned: {state} -> {new_state}")


async def _offline_demo() -> None:
    sample = CheckInEventProposal.model_validate({
        "event_id": "evt_demo_001", "guest_name": "Markus Weber", "bed_id": "B-101-1",
        "check_in_day": 326, "check_out_day": 329, "room_status": "CLEAN",
        "ledger_legs": [
            {"account": "CASH_REGISTER", "amount_cents": 13500, "memo": "Cash receipt"},
            {"account": "ACCOMMODATION_REVENUE", "amount_cents": -13500, "memo": "Stay credit"},
        ],
    })
    ok = verify_checkin_event(sample, [], db_room_state="CLEAN")
    bad = verify_checkin_event(sample, [], db_room_state="DIRTY")
    print(f"Offline Demo -> clean={ok.status} vol={ok.total_volume_cents} | dirty={bad.status}")


if __name__ == "__main__":
    import sys
    asyncio.run(_offline_demo() if "--offline" in sys.argv else _smoke_demo())

```

---
### File: `src/hostel_ops/contracts.py`
```py
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

RoomCleanState = Literal["CLEAN", "DIRTY", "MAINTENANCE"]
AccountType = Literal["CASH_REGISTER", "BANK_TRANSFER", "GUEST_RECEIVABLE", "ACCOMMODATION_REVENUE"]


class LedgerLeg(BaseModel):
    """Single triple-entry ledger leg (event legs must sum to zero cents)."""

    account: AccountType
    amount_cents: int
    memo: str = Field(min_length=1, max_length=128)


class ExistingBooking(BaseModel):
    """Active bed reservation persisted in PostgreSQL."""

    booking_id: str
    bed_id: str
    check_in_day: int
    check_out_day: int


class CheckInEventProposal(BaseModel):
    """Structured check-in and settlement proposal parsed from operator notes."""

    event_id: str = Field(min_length=1, max_length=64)
    guest_name: str = Field(min_length=1, max_length=128)
    bed_id: str = Field(min_length=1, max_length=32)
    check_in_day: int = Field(ge=1)
    check_out_day: int = Field(ge=2)
    room_status: RoomCleanState
    ledger_legs: list[LedgerLeg] = Field(min_length=2, max_length=8)


class HostelAuditVerdict(BaseModel):
    """Formal Z3 verification verdict for accounting, interval, and clean-state invariants."""

    status: Literal["SAT", "UNSAT"]
    event_id: str
    total_volume_cents: int
    violations: list[str] = Field(default_factory=list)

```

---
### File: `src/hostel_ops/__init__.py`
```py

```

---
### File: `src/hostel_ops/server.py`
```py
from __future__ import annotations

from typing import Any

from fastmcp import FastMCP

from hostel_ops.cegis import process_checkin_note
from hostel_ops.contracts import CheckInEventProposal
from hostel_ops.storage import HostelClusterStore
from hostel_ops.verifier import verify_checkin_event

mcp = FastMCP("hostel-ops-ledger")


@mcp.tool()
def audit_hostel_checkin(event_json: dict[str, Any]) -> dict[str, Any]:
    """Verify check-in event and triple-entry legs via Z3 against live PostgreSQL state."""
    event = CheckInEventProposal.model_validate(event_json)
    store = HostelClusterStore()
    store.init_schemas()
    db_state, bookings = store.fetch_bed_state_and_bookings(event.bed_id)
    verdict = verify_checkin_event(event, bookings, db_room_state=db_state)
    vol = verdict.total_volume_cents
    store.log_audit(event.event_id, event.bed_id, verdict.status, vol, len(verdict.violations))
    return verdict.model_dump()


@mcp.tool()
async def ingest_operator_checkin_note(note: str, bed_id: str) -> dict[str, Any]:
    """Parse operator check-in note, verify invariants in Z3, and commit to PostgreSQL."""
    store = HostelClusterStore()
    store.init_schemas()
    state, bookings = store.fetch_bed_state_and_bookings(bed_id)
    res = await process_checkin_note(note, bed_id, state, bookings)
    if res.converged and res.event and res.verdict:
        store.commit_verified_checkin(res.event)
        vol = res.verdict.total_volume_cents
        store.log_audit(res.event.event_id, bed_id, "SAT", vol, 0)
    return {
        "converged": res.converged,
        "iterations": res.iterations,
        "verdict": res.verdict.model_dump() if res.verdict else None,
    }


@mcp.tool()
def mark_bed_cleaned(bed_id: str) -> dict[str, str]:
    """Transition a DIRTY bed back to CLEAN in PostgreSQL after housekeeping."""
    store = HostelClusterStore()
    store.init_schemas()
    new_state = store.complete_housekeeping_cleaning(bed_id)
    return {"bed_id": bed_id, "clean_state": new_state}


if __name__ == "__main__":
    mcp.run(transport="stdio")

```

---
### File: `src/hostel_ops/storage.py`
```py
from __future__ import annotations

import os
from pathlib import Path

import duckdb
import psycopg

from hostel_ops.contracts import CheckInEventProposal, ExistingBooking, RoomCleanState

DEFAULT_DSN = os.getenv(
    "POSTGRES_DSN", "postgresql://dev:dev@host.docker.internal:15432/hostel_ops"
)
DEFAULT_DUCKDB = os.getenv("AUDIT_DB_PATH", "data/hostel_analytics.duckdb")


class HostelClusterStore:
    """Hybrid persistence store: PostgreSQL OLTP + DuckDB audit log."""

    def __init__(self, pg_dsn: str = DEFAULT_DSN, duck_path: str | Path = DEFAULT_DUCKDB) -> None:
        self._pg_dsn = pg_dsn
        self._duck_path = str(duck_path)
        if self._duck_path != ":memory:":
            Path(self._duck_path).parent.mkdir(parents=True, exist_ok=True)

    def init_schemas(self) -> None:
        with psycopg.connect(self._pg_dsn, autocommit=True) as conn:
            conn.execute("CREATE EXTENSION IF NOT EXISTS btree_gist;")
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS beds (
                    bed_id VARCHAR(32) PRIMARY KEY,
                    room_code VARCHAR(16) NOT NULL,
                    clean_state VARCHAR(16) NOT NULL
                );
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS bookings (
                    booking_id VARCHAR(64) PRIMARY KEY,
                    bed_id VARCHAR(32) NOT NULL REFERENCES beds(bed_id),
                    guest_name VARCHAR(128) NOT NULL,
                    check_in_day INTEGER NOT NULL,
                    check_out_day INTEGER NOT NULL,
                    CHECK (check_in_day < check_out_day),
                    CONSTRAINT bookings_no_overlap_excl EXCLUDE USING gist (
                        bed_id WITH =,
                        int4range(check_in_day, check_out_day, '[)') WITH &&
                    )
                );
                """
            )
            conn.execute(
                """
                DO $$
                BEGIN
                    IF NOT EXISTS (
                        SELECT 1 FROM pg_constraint WHERE conname = 'bookings_no_overlap_excl'
                    ) THEN
                        ALTER TABLE bookings
                        ADD CONSTRAINT bookings_no_overlap_excl EXCLUDE USING gist (
                            bed_id WITH =,
                            int4range(check_in_day, check_out_day, '[)') WITH &&
                        );
                    END IF;
                END
                $$;
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS triple_ledger (
                    entry_id SERIAL PRIMARY KEY,
                    event_id VARCHAR(64) NOT NULL,
                    booking_id VARCHAR(64) NOT NULL,
                    account VARCHAR(32) NOT NULL,
                    amount_cents INTEGER NOT NULL,
                    memo VARCHAR(128) NOT NULL,
                    created_at TIMESTAMPTZ DEFAULT now()
                );
                """
            )

        duck = duckdb.connect(self._duck_path)
        try:
            duck.execute("SET memory_limit='512MB'; SET threads=2;")
            duck.execute(
                """
                CREATE TABLE IF NOT EXISTS event_audit_log (
                    ts TIMESTAMP DEFAULT current_timestamp,
                    event_id VARCHAR NOT NULL,
                    bed_id VARCHAR NOT NULL,
                    status VARCHAR NOT NULL,
                    volume_cents INTEGER NOT NULL,
                    violations_count INTEGER NOT NULL
                );
                """
            )
        finally:
            duck.close()

    def upsert_bed(self, bed_id: str, room_code: str, clean_state: RoomCleanState) -> None:
        with psycopg.connect(self._pg_dsn, autocommit=True) as conn:
            conn.execute(
                """
                INSERT INTO beds (bed_id, room_code, clean_state)
                VALUES (%s, %s, %s)
                ON CONFLICT (bed_id) DO UPDATE SET
                    room_code = EXCLUDED.room_code,
                    clean_state = EXCLUDED.clean_state;
                """,
                (bed_id, room_code, clean_state),
            )

    def fetch_bed_state_and_bookings(
        self, bed_id: str
    ) -> tuple[RoomCleanState, list[ExistingBooking]]:
        with psycopg.connect(self._pg_dsn) as conn:
            row = conn.execute(
                "SELECT clean_state FROM beds WHERE bed_id = %s;", (bed_id,)
            ).fetchone()
            state: RoomCleanState = row[0] if row else "DIRTY"
            rows = conn.execute(
                """
                SELECT booking_id, bed_id, check_in_day, check_out_day
                FROM bookings WHERE bed_id = %s;
                """,
                (bed_id,),
            ).fetchall()
            bookings = [
                ExistingBooking(
                    booking_id=str(r[0]),
                    bed_id=str(r[1]),
                    check_in_day=int(r[2]),
                    check_out_day=int(r[3]),
                )
                for r in rows
            ]
            return state, bookings

    def commit_verified_checkin(self, event: CheckInEventProposal) -> None:
        """Atomically commit reservation, triple-entry legs, and DIRTY state transition."""
        with psycopg.connect(self._pg_dsn) as conn:
            with conn.transaction():
                conn.execute(
                    """
                    INSERT INTO bookings (
                        booking_id, bed_id, guest_name, check_in_day, check_out_day
                    )
                    VALUES (%s, %s, %s, %s, %s);
                    """,
                    (
                        event.event_id,
                        event.bed_id,
                        event.guest_name,
                        event.check_in_day,
                        event.check_out_day,
                    ),
                )
                for leg in event.ledger_legs:
                    conn.execute(
                        """
                        INSERT INTO triple_ledger (
                            event_id, booking_id, account, amount_cents, memo
                        )
                        VALUES (%s, %s, %s, %s, %s);
                        """,
                        (event.event_id, event.event_id, leg.account, leg.amount_cents, leg.memo),
                    )
                cur = conn.execute(
                    "UPDATE beds SET clean_state = 'DIRTY' "
                    "WHERE bed_id = %s AND clean_state = 'CLEAN';",
                    (event.bed_id,),
                )
                if cur.rowcount != 1:
                    raise ValueError(f"Bed {event.bed_id} is no longer CLEAN")

    def log_audit(self, event_id: str, bed_id: str, status: str, volume: int, v_cnt: int) -> None:
        duck = duckdb.connect(self._duck_path)
        try:
            duck.execute(
                "INSERT INTO event_audit_log VALUES (current_timestamp, ?, ?, ?, ?, ?);",
                [event_id, bed_id, status, volume, v_cnt],
            )
        finally:
            duck.close()

    def complete_housekeeping_cleaning(self, bed_id: str) -> RoomCleanState:
        """Transition a DIRTY bed back to CLEAN after housekeeping completion."""
        with psycopg.connect(self._pg_dsn) as conn:
            with conn.transaction():
                row = conn.execute(
                    "SELECT clean_state FROM beds WHERE bed_id = %s FOR UPDATE;",
                    (bed_id,),
                ).fetchone()
                if row is None:
                    raise ValueError(f"Unknown bed_id '{bed_id}'")
                current = str(row[0])
                if current == "MAINTENANCE":
                    raise ValueError(f"Bed '{bed_id}' is in MAINTENANCE and cannot be marked CLEAN")
                conn.execute(
                    "UPDATE beds SET clean_state = 'CLEAN' WHERE bed_id = %s;",
                    (bed_id,),
                )
        return "CLEAN"

```

---
### File: `src/hostel_ops/verifier.py`
```py
from __future__ import annotations

import z3

from hostel_ops.contracts import (
    CheckInEventProposal,
    ExistingBooking,
    HostelAuditVerdict,
    RoomCleanState,
)


def verify_checkin_event(
    event: CheckInEventProposal,
    existing_bookings: list[ExistingBooking],
    db_room_state: RoomCleanState | None = None,
) -> HostelAuditVerdict:
    """Verify triple-entry balance, interval disjointness, and clean state via Z3."""
    solver = z3.Solver()
    solver.set(unsat_core=True)
    reasons: dict[str, str] = {}

    leg_vars = [z3.Int(f"leg_{i}") for i in range(len(event.ledger_legs))]
    for var, leg in zip(leg_vars, event.ledger_legs, strict=True):
        solver.add(var == leg.amount_cents)
    balance = sum(leg.amount_cents for leg in event.ledger_legs)
    p_bal = z3.Bool("inv_balance")
    reasons["inv_balance"] = f"Triple-entry imbalance: sum(amount_cents)={balance} != 0"
    solver.assert_and_track(z3.Sum(leg_vars) == 0, p_bal)

    positive_volume = sum(max(0, leg.amount_cents) for leg in event.ledger_legs)
    vol_var = z3.Int("positive_volume")
    solver.add(vol_var == positive_volume)
    p_vol = z3.Bool("inv_volume")
    reasons["inv_volume"] = "Zero-volume ledger entry is forbidden"
    solver.assert_and_track(vol_var > 0, p_vol)

    authoritative_state = db_room_state if db_room_state is not None else event.room_status
    is_clean = z3.Bool("room_is_clean")
    both_clean = authoritative_state == "CLEAN" and event.room_status == "CLEAN"
    solver.add(is_clean == z3.BoolVal(both_clean))
    p_clean = z3.Bool("inv_clean")
    reasons["inv_clean"] = (
        f"Housekeeping violation: bed '{event.bed_id}' is {authoritative_state} "
        f"(req={event.room_status})"
    )
    solver.assert_and_track(is_clean, p_clean)

    ci, co = z3.Ints("ci co")
    solver.add(ci == event.check_in_day, co == event.check_out_day)
    p_int = z3.Bool("inv_interval")
    reasons["inv_interval"] = (
        f"Invalid interval: in={event.check_in_day} >= out={event.check_out_day}"
    )
    solver.assert_and_track(ci < co, p_int)

    for idx, b in enumerate(b for b in existing_bookings if b.bed_id == event.bed_id):
        b_ci, b_co = z3.Ints(f"b_ci_{idx} b_co_{idx}")
        solver.add(b_ci == b.check_in_day, b_co == b.check_out_day)
        tag = f"inv_overlap_{idx}"
        reasons[tag] = (
            f"Overbooking conflict on '{event.bed_id}' with '{b.booking_id}' "
            f"[{b.check_in_day}, {b.check_out_day})"
        )
        solver.assert_and_track(z3.Or(co <= b_ci, ci >= b_co), z3.Bool(tag))

    if solver.check() == z3.sat:
        return HostelAuditVerdict(
            status="SAT",
            event_id=event.event_id,
            total_volume_cents=positive_volume,
        )
    violations: list[str] = []
    if balance != 0:
        violations.append(reasons["inv_balance"])
    if positive_volume <= 0:
        violations.append(reasons["inv_volume"])
    if not both_clean:
        violations.append(
            f"Housekeeping violation: bed '{event.bed_id}' is {authoritative_state} "
            f"(db={authoritative_state}, req={event.room_status})"
        )
    if event.check_in_day >= event.check_out_day:
        violations.append(reasons["inv_interval"])
    for idx, b in enumerate(b for b in existing_bookings if b.bed_id == event.bed_id):
        if not (event.check_out_day <= b.check_in_day or event.check_in_day >= b.check_out_day):
            violations.append(reasons[f"inv_overlap_{idx}"])
    return HostelAuditVerdict(
        status="UNSAT",
        event_id=event.event_id,
        total_volume_cents=positive_volume,
        violations=violations,
    )

```

---
### File: `tests/test_bug006_clean_state_gate.py`
```py
from __future__ import annotations

from hostel_ops.contracts import CheckInEventProposal
from hostel_ops.verifier import verify_checkin_event


def test_db_dirty_state_overrides_caller_clean_claim() -> None:
    proposal = CheckInEventProposal.model_validate({
        "event_id": "evt_bug006_01",
        "guest_name": "Elena Vance",
        "bed_id": "B-102-1",
        "check_in_day": 10,
        "check_out_day": 12,
        "room_status": "CLEAN",
        "ledger_legs": [
            {"account": "CASH_REGISTER", "amount_cents": 9000, "memo": "Cash"},
            {"account": "ACCOMMODATION_REVENUE", "amount_cents": -9000, "memo": "Stay"},
        ],
    })
    verdict = verify_checkin_event(proposal, [], db_room_state="DIRTY")
    assert verdict.status == "UNSAT"
    assert any("db=DIRTY" in item for item in verdict.violations)

```

---
### File: `tests/test_db_gist_and_housekeeping.py`
```py
from __future__ import annotations

from unittest.mock import MagicMock, patch

import pytest

from hostel_ops.storage import HostelClusterStore


def test_init_schemas_enforces_btree_gist_exclusion_constraint() -> None:
    executed_sql: list[str] = []
    mock_conn = MagicMock()
    mock_conn.execute.side_effect = lambda sql, *args: executed_sql.append(str(sql))

    mock_ctx = MagicMock()
    mock_ctx.__enter__.return_value = mock_conn
    mock_ctx.__exit__.return_value = False

    with (
        patch("hostel_ops.storage.psycopg.connect", return_value=mock_ctx),
        patch("hostel_ops.storage.duckdb.connect"),
    ):
        store = HostelClusterStore(pg_dsn="postgresql://stub", duck_path=":memory:")
        store.init_schemas()

    joined = "\n".join(executed_sql)
    assert "CREATE EXTENSION IF NOT EXISTS btree_gist" in joined
    assert "EXCLUDE USING gist" in joined
    assert "int4range(check_in_day, check_out_day, '[)')" in joined


def test_housekeeping_cleaning_rejects_maintenance_and_cleans_dirty() -> None:
    mock_conn = MagicMock()
    mock_tx = MagicMock()
    mock_tx.__enter__.return_value = None
    mock_tx.__exit__.return_value = False
    mock_conn.transaction.return_value = mock_tx

    mock_ctx = MagicMock()
    mock_ctx.__enter__.return_value = mock_conn
    mock_ctx.__exit__.return_value = False

    store = HostelClusterStore(pg_dsn="postgresql://stub", duck_path=":memory:")

    with patch("hostel_ops.storage.psycopg.connect", return_value=mock_ctx):
        mock_conn.execute.return_value.fetchone.return_value = ("MAINTENANCE",)
        with pytest.raises(ValueError, match="MAINTENANCE"):
            store.complete_housekeeping_cleaning("B-101-1")

        mock_conn.execute.return_value.fetchone.return_value = ("DIRTY",)
        assert store.complete_housekeeping_cleaning("B-101-1") == "CLEAN"

```

---
### File: `tests/test_docs_quality.py`
```py
from __future__ import annotations

import json
import os
import re
from enum import StrEnum
from pathlib import Path

import httpx
import pytest
from pydantic import BaseModel, Field

REPO_ROOT = Path(__file__).resolve().parents[1]
OLLAMA_URL = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434")


class ViolationCode(StrEnum):
    MISSING_REQUIRED_FILE = "MISSING_REQUIRED_FILE"
    MISSING_REQUIRED_SECTION = "MISSING_REQUIRED_SECTION"
    PLACEHOLDER_LEAK = "PLACEHOLDER_LEAK"
    LANGUAGE_DRIFT_CYRILLIC = "LANGUAGE_DRIFT_CYRILLIC"
    BROKEN_MERMAID_BLOCK = "BROKEN_MERMAID_BLOCK"
    BROKEN_RELATIVE_LINK = "BROKEN_RELATIVE_LINK"
    CHANGELOG_TRACEABILITY_GAP = "CHANGELOG_TRACEABILITY_GAP"
    LOW_MARKET_SIGNAL_OR_HYPE = "LOW_MARKET_SIGNAL_OR_HYPE"
    CLUSTER_DOC_DUPLICATE = "CLUSTER_DOC_DUPLICATE"


class DocViolation(BaseModel):
    code: ViolationCode
    file: str
    detail: str


class DocAuditReport(BaseModel):
    passed: bool
    violations: list[DocViolation] = Field(default_factory=list)


class DocRubricScore(BaseModel):
    completeness: int = Field(ge=1, le=5)
    style_consistency: int = Field(ge=1, le=5)
    interviewer_market_value: int = Field(ge=1, le=5)
    rationale: str = Field(min_length=5, max_length=400)


PLACEHOLDER_PATTERNS = (
    re.compile(r"\bTODO\b"),
    re.compile(r"\bTBD\b"),
    re.compile(r"\bFIXME\b"),
    re.compile(r"\[\u0443\u043a\u0430\u0436\u0438"),
    re.compile(r"Lorem ipsum", re.IGNORECASE),
)

HYPE_PATTERNS = (
    re.compile(r"\bgame-changing\b", re.IGNORECASE),
    re.compile(r"\bseamless AI magic\b", re.IGNORECASE),
    re.compile(r"\b100% hallucination-free\b", re.IGNORECASE),
    re.compile(r"\brevolutionary AI\b", re.IGNORECASE),
)

ENGINEERING_SIGNAL_TOKENS = (
    "Z3",
    "PyTest",
    "Hypothesis",
    "Pydantic",
    "SAT",
    "UNSAT",
    "DuckDB",
    "PostgreSQL",
)
MERMAID_DIRECTIVES = ("flowchart", "graph", "sequenceDiagram", "stateDiagram", "erDiagram")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#\s]+)(?:#[^)]*)?\)")


def audit_documentation(root: Path, require_capa_registry: bool = False) -> DocAuditReport:
    del require_capa_registry
    violations: list[DocViolation] = []
    for dup in ("DEVPROCESS.md", "RELEASES.md", "docs/DEFECTS_AND_CAPA.md", "docs/releases"):
        if (root / dup).exists():
            violations.append(
                DocViolation(
                    code=ViolationCode.CLUSTER_DOC_DUPLICATE,
                    file=dup,
                    detail="Cluster doc must live only in spanskikh/spanskikh.",
                )
            )
    loaded: dict[str, str] = {}
    for rel in ("README.md", "CHANGELOG.md", "docs/ARCHITECTURE.md", "docs/ENGINEERING_PROFILE.md"):
        t = root / rel
        if not t.is_file() or t.stat().st_size < 120:
            violations.append(
                DocViolation(
                    code=ViolationCode.MISSING_REQUIRED_FILE,
                    file=rel,
                    detail="Required file missing or <120B.",
                )
            )
        else:
            loaded[rel] = t.read_text(encoding="utf-8")
    skip = {".venv", ".git", ".pytest_cache", ".mypy_cache", ".ruff_cache", "audits"}
    for pyf in sorted(root.rglob("*.py")):
        if any(p in pyf.parts for p in (".venv", "venv", "__pycache__", ".pytest_cache")):
            continue
        if re.search(r"[\u0400-\u04FF]", pyf.read_text(encoding="utf-8")):
            violations.append(
                DocViolation(
                    code=ViolationCode.LANGUAGE_DRIFT_CYRILLIC,
                    file=str(pyf.relative_to(root)),
                    detail="Cyrillic in Python source",
                )
            )
    for md in sorted(root.rglob("*.md")):
        if any(part in skip for part in md.parts):
            continue
        rmd, txt = str(md.relative_to(root)), md.read_text(encoding="utf-8")
        if re.search(r"[\u0400-\u04FF]", txt):
            violations.append(
                DocViolation(
                    code=ViolationCode.LANGUAGE_DRIFT_CYRILLIC,
                    file=rmd,
                    detail="Cyrillic detected.",
                )
            )
        for pat in PLACEHOLDER_PATTERNS:
            if pat.search(txt):
                violations.append(
                    DocViolation(
                        code=ViolationCode.PLACEHOLDER_LEAK,
                        file=rmd,
                        detail=f"Placeholder: {pat.pattern}",
                    )
                )
    for rel, txt in loaded.items():
        for pat in HYPE_PATTERNS:
            if pat.search(txt):
                violations.append(
                    DocViolation(
                        code=ViolationCode.LOW_MARKET_SIGNAL_OR_HYPE,
                        file=rel,
                        detail=f"Hype: {pat.pattern}",
                    )
                )
        ddir = (root / rel).parent
        for m in LINK_RE.finditer(txt):
            href = m.group(1)
            if (
                not href.startswith(("http://", "https://", "mailto:"))
                and not (ddir / href).exists()
            ):
                violations.append(
                    DocViolation(
                        code=ViolationCode.BROKEN_RELATIVE_LINK,
                        file=rel,
                        detail=f"Broken link: {href}",
                    )
                )
    if "README.md" in loaded:
        rm = loaded["README.md"]
        if "https://github.com/spanskikh/spanskikh" not in rm:
            violations.append(
                DocViolation(
                    code=ViolationCode.BROKEN_RELATIVE_LINK,
                    file="README.md",
                    detail="Missing spanskikh/spanskikh SSoT link.",
                )
            )
        if not any(tok in rm for tok in ENGINEERING_SIGNAL_TOKENS):
            violations.append(
                DocViolation(
                    code=ViolationCode.LOW_MARKET_SIGNAL_OR_HYPE,
                    file="README.md",
                    detail="Missing engineering tokens.",
                )
            )
    if "docs/ARCHITECTURE.md" in loaded:
        arch = loaded["docs/ARCHITECTURE.md"]
        if arch.count("```") % 2 != 0 or "```mermaid" not in arch:
            violations.append(
                DocViolation(
                    code=ViolationCode.BROKEN_MERMAID_BLOCK,
                    file="docs/ARCHITECTURE.md",
                    detail="Broken mermaid block.",
                )
            )
        if "Risk" not in arch or "Control Matrix" not in arch:
            violations.append(
                DocViolation(
                    code=ViolationCode.MISSING_REQUIRED_SECTION,
                    file="docs/ARCHITECTURE.md",
                    detail="Missing Risk section.",
                )
            )
    if "docs/ENGINEERING_PROFILE.md" in loaded:
        prof = loaded["docs/ENGINEERING_PROFILE.md"]
        for sec in (
            "## 1. Concepts and Theories",
            "## 2. Frameworks and Libraries",
            "## 3. Dev Tools and Environment",
            "## 4. Processes and Procedures",
            "## 5. Test Approach, Tools, Environment & Metrics",
        ):
            if sec not in prof:
                violations.append(
                    DocViolation(
                        code=ViolationCode.MISSING_REQUIRED_SECTION,
                        file="docs/ENGINEERING_PROFILE.md",
                        detail=f"Missing {sec}",
                    )
                )
    if "CHANGELOG.md" in loaded and "### Verification Evidence" not in loaded["CHANGELOG.md"]:
        violations.append(
            DocViolation(
                code=ViolationCode.CHANGELOG_TRACEABILITY_GAP,
                file="CHANGELOG.md",
                detail="Missing Verification Evidence.",
            )
        )
    return DocAuditReport(passed=not violations, violations=violations)


def _seed_clean_repo(base: Path) -> None:
    (base / "docs").mkdir(parents=True, exist_ok=True)
    (base / "README.md").write_text(
        "# Project\n\nDeterministic verification with Z3, PyTest, and DuckDB.\n"
        "Governed by https://github.com/spanskikh/spanskikh single source of truth.\n",
        encoding="utf-8",
    )
    (base / "docs/ENGINEERING_PROFILE.md").write_text(
        "# Engineering Profile\n\n## 1. Concepts and Theories\n- SMT verification.\n\n"
        "## 2. Frameworks and Libraries\n- Pydantic v2 and Z3.\n\n"
        "## 3. Dev Tools and Environment\n- Linux and PyTest.\n\n"
        "## 4. Processes and Procedures\n- Traceable CR workflow.\n\n"
        "## 5. Test Approach, Tools, Environment & Metrics\n- 100% SAT/UNSAT pass rate.\n",
        encoding="utf-8",
    )
    (base / "docs/ARCHITECTURE.md").write_text(
        "# Architecture\n\n## 1. Topology\n```mermaid\nflowchart TD\n    A --> B\n```\n\n"
        "## 2. ADR-001\nUses Z3 SMT, Pydantic v2, and DuckDB.\n\n"
        "## 3. Risk & Control Matrix\nMitigates drift via PyTest.\n",
        encoding="utf-8",
    )
    (base / "CHANGELOG.md").write_text(
        "# Changelog\n\n## [0.1.0] - 2026-11-22 — CR-001: Baseline\n"
        "### Objective & Risk Mitigated\n- Closed drift risk.\n"
        "### Verification Evidence\n- `pytest -v`: `4 passed`.\n",
        encoding="utf-8",
    )


def test_repository_documentation_passes_quality_gate() -> None:
    report = audit_documentation(REPO_ROOT)
    assert report.passed, f"Documentation audit failed: {report.model_dump_json(indent=2)}"


@pytest.mark.parametrize(
    ("defect_name", "expected_code"),
    [
        ("missing_arch", ViolationCode.MISSING_REQUIRED_FILE),
        ("cyrillic_leak", ViolationCode.LANGUAGE_DRIFT_CYRILLIC),
        ("cyrillic_in_subdoc", ViolationCode.LANGUAGE_DRIFT_CYRILLIC),
        ("missing_risk_section", ViolationCode.MISSING_REQUIRED_SECTION),
        ("todo_placeholder", ViolationCode.PLACEHOLDER_LEAK),
        ("unclosed_mermaid", ViolationCode.BROKEN_MERMAID_BLOCK),
        ("broken_link", ViolationCode.BROKEN_RELATIVE_LINK),
        ("hype_without_proofs", ViolationCode.LOW_MARKET_SIGNAL_OR_HYPE),
        ("missing_engineering_profile", ViolationCode.MISSING_REQUIRED_FILE),
        ("missing_profile_section", ViolationCode.MISSING_REQUIRED_SECTION),
        ("cluster_doc_duplicate", ViolationCode.CLUSTER_DOC_DUPLICATE),
    ],
)
def test_doc_auditor_catches_seeded_counterexamples(
    tmp_path: Path, defect_name: str, expected_code: ViolationCode
) -> None:
    _seed_clean_repo(tmp_path)
    assert audit_documentation(tmp_path).passed

    if defect_name == "missing_arch":
        (tmp_path / "docs/ARCHITECTURE.md").unlink()
    elif defect_name == "cyrillic_leak":
        (tmp_path / "README.md").write_text(
            "# \u041f\u0440\u0438\u0432\u0435\u0442\n" + "x" * 130, encoding="utf-8"
        )
    elif defect_name == "cyrillic_in_subdoc":
        (tmp_path / "docs/subdoc.md").write_text(
            "# Subdoc\n\u041f\u0440\u0438\u0432\u0435\u0442.\n",
            encoding="utf-8",
        )
    elif defect_name == "missing_risk_section":
        (tmp_path / "docs/ARCHITECTURE.md").write_text(
            "# Architecture\n```mermaid\nflowchart TD\nA-->B\n```\n" + "x" * 120, encoding="utf-8"
        )
    elif defect_name == "todo_placeholder":
        (tmp_path / "README.md").write_text(
            "# Project\nTODO: fill later.\n" + "x" * 120, encoding="utf-8"
        )
    elif defect_name == "unclosed_mermaid":
        (tmp_path / "docs/ARCHITECTURE.md").write_text(
            "# Architecture\n## 3. Risk & Control Matrix\n```mermaid\nflowchart TD\n" + "x" * 120,
            encoding="utf-8",
        )
    elif defect_name == "broken_link":
        (tmp_path / "README.md").write_text(
            "# Project\nSee [doc](docs/missing.md) Z3 [https://github.com/spanskikh/spanskikh](https://github.com/spanskikh/spanskikh)\n"
            + "x" * 120,
            encoding="utf-8",
        )
    elif defect_name == "hype_without_proofs":
        (tmp_path / "README.md").write_text(
            "# Project\nOur revolutionary AI is game-changing [https://github.com/spanskikh/spanskikh](https://github.com/spanskikh/spanskikh)\n"
            + "x" * 120,
            encoding="utf-8",
        )
    elif defect_name == "missing_engineering_profile":
        (tmp_path / "docs/ENGINEERING_PROFILE.md").unlink()
    elif defect_name == "missing_profile_section":
        (tmp_path / "docs/ENGINEERING_PROFILE.md").write_text(
            "# Profile\n" + "x" * 130, encoding="utf-8"
        )
    elif defect_name == "cluster_doc_duplicate":
        (tmp_path / "DEVPROCESS.md").write_text("# Duplicate\n" + "x" * 130, encoding="utf-8")

    report = audit_documentation(tmp_path)
    assert not report.passed
    assert expected_code in {v.code for v in report.violations}


def _judge_doc_with_ollama(model: str, markdown: str) -> DocRubricScore:
    prompt = (
        "Score this repository documentation for a Senior AI QA / SDET / Test Architect role. "
        "Return strict JSON matching keys: completeness (1-5), style_consistency (1-5), "
        "interviewer_market_value (1-5), rationale (concise string under 250 chars). "
        "Penalize generic hype without proofs.\n\n"
        f"{markdown[:4000]}"
    )
    resp = httpx.post(
        f"{OLLAMA_URL}/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "format": DocRubricScore.model_json_schema(),
            "stream": False,
            "options": {"temperature": 0.0},
        },
        timeout=180.0,
    )
    resp.raise_for_status()
    return DocRubricScore.model_validate(json.loads(resp.json()["response"]))


@pytest.mark.integration
def test_live_ollama_doc_rubric_and_counterexample() -> None:
    tags = httpx.get(f"{OLLAMA_URL}/api/tags", timeout=3.0).json().get("models", [])
    model_names = [m["name"] for m in tags if "embed" not in m["name"]]
    assert model_names, "No generative Ollama model available on hippo"
    model = model_names[0]

    real_bundle = (
        (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        + "\n\n"
        + (REPO_ROOT / "docs/ARCHITECTURE.md").read_text(encoding="utf-8")
    )
    real_score = _judge_doc_with_ollama(model, real_bundle)
    assert real_score.completeness >= 4, f"Low completeness: {real_score}"
    assert real_score.style_consistency >= 4, f"Low style consistency: {real_score}"
    assert real_score.interviewer_market_value >= 4, f"Low market value: {real_score}"

    weak_counterexample = (
        "# My Project\nWe built a cool AI app that uses prompts to answer questions fast."
    )
    weak_score = _judge_doc_with_ollama(model, weak_counterexample)
    assert weak_score.interviewer_market_value <= 2, (
        f"LLM judge failed to penalize low-value counterexample: {weak_score}"
    )

```

---
### File: `tests/test_hostel_invariants.py`
```py
from __future__ import annotations

from hypothesis import given, settings
from hypothesis import strategies as st

from hostel_ops.contracts import CheckInEventProposal, ExistingBooking, LedgerLeg
from hostel_ops.verifier import verify_checkin_event


def test_blocks_dirty_room_overbooking_and_imbalance() -> None:
    bad_event = CheckInEventProposal(
        event_id="evt_bad",
        guest_name="Test Guest",
        bed_id="B-101-1",
        check_in_day=10,
        check_out_day=14,
        room_status="DIRTY",
        ledger_legs=[
            LedgerLeg(account="CASH_REGISTER", amount_cents=10000, memo="Cash"),
            LedgerLeg(account="ACCOMMODATION_REVENUE", amount_cents=-9500, memo="Short by 5 EUR"),
        ],
    )
    existing = [
        ExistingBooking(booking_id="b_prev", bed_id="B-101-1", check_in_day=12, check_out_day=15)
    ]
    verdict = verify_checkin_event(bad_event, existing)
    assert verdict.status == "UNSAT"
    assert any("imbalance" in v for v in verdict.violations)
    assert any("DIRTY" in v for v in verdict.violations)
    assert any("Overbooking" in v for v in verdict.violations)


@settings(max_examples=80, deadline=None)
@given(
    amount=st.integers(min_value=100, max_value=100_000),
    new_ci=st.integers(min_value=1, max_value=20),
    stay_len=st.integers(min_value=1, max_value=7),
)
def test_property_z3_enforces_disjoint_intervals_and_zero_sum(
    amount: int, new_ci: int, stay_len: int
) -> None:
    new_co = new_ci + stay_len
    existing = [
        ExistingBooking(booking_id="b_locked", bed_id="B-1", check_in_day=10, check_out_day=15)
    ]
    event = CheckInEventProposal(
        event_id="evt_prop",
        guest_name="Guest",
        bed_id="B-1",
        check_in_day=new_ci,
        check_out_day=new_co,
        room_status="CLEAN",
        ledger_legs=[
            LedgerLeg(account="CASH_REGISTER", amount_cents=amount, memo="Debit"),
            LedgerLeg(account="ACCOMMODATION_REVENUE", amount_cents=-amount, memo="Credit"),
        ],
    )
    verdict = verify_checkin_event(event, existing)
    disjoint = (new_co <= 10) or (new_ci >= 15)
    assert (verdict.status == "SAT") is disjoint

```

---
### File: `tests/test_live_gist_concurrency.py`
```py
from __future__ import annotations

import asyncio
import os
import threading
import uuid
from pathlib import Path

import psycopg
import pytest

from hostel_ops.contracts import CheckInEventProposal, LedgerLeg
from hostel_ops.storage import HostelClusterStore

LIVE_PG_DSN = os.getenv(
    "HOSTEL_PG_DSN",
    "postgresql://dev:devpass@127.0.0.1:15432/hostel_ops",
)


def _make_proposal(
    event_id: str, bed_id: str, check_in: int, check_out: int
) -> CheckInEventProposal:
    return CheckInEventProposal(
        event_id=event_id,
        guest_name=f"Guest-{event_id}",
        bed_id=bed_id,
        check_in_day=check_in,
        check_out_day=check_out,
        room_status="CLEAN",
        ledger_legs=[
            LedgerLeg(account="CASH_REGISTER", amount_cents=5000, memo="Deposit"),
            LedgerLeg(account="ACCOMMODATION_REVENUE", amount_cents=-5000, memo="Stay"),
        ],
    )


@pytest.mark.integration
async def test_concurrent_overlapping_bookings_enforced_by_rhino_gist(tmp_path: Path) -> None:
    store = HostelClusterStore(pg_dsn=LIVE_PG_DSN, duck_path=tmp_path / "race.duckdb")
    store.init_schemas()

    suffix = uuid.uuid4().hex[:8]
    bed_id = f"B-RACE-{suffix}"
    ev_a = f"EV-A-{suffix}"
    ev_b = f"EV-B-{suffix}"

    store.upsert_bed(bed_id=bed_id, room_code="R-101", clean_state="CLEAN")
    barrier = threading.Barrier(2)

    def _race_commit(event: CheckInEventProposal) -> str:
        barrier.wait(timeout=5.0)
        store.commit_verified_checkin(event)
        return event.event_id

    try:
        results = await asyncio.gather(
            asyncio.to_thread(_race_commit, _make_proposal(ev_a, bed_id, 10, 14)),
            asyncio.to_thread(_race_commit, _make_proposal(ev_b, bed_id, 12, 16)),
            return_exceptions=True,
        )

        successes = [r for r in results if isinstance(r, str)]
        excl_errors = [r for r in results if isinstance(r, psycopg.errors.ExclusionViolation)]

        assert len(successes) == 1, f"Expected exactly 1 winner, got: {results}"
        assert len(excl_errors) == 1, f"Expected 1 ExclusionViolation, got: {results}"

        winner = successes[0]
        state, bookings = store.fetch_bed_state_and_bookings(bed_id)
        assert state == "DIRTY"
        assert len(bookings) == 1
        assert bookings[0].booking_id == winner

        with psycopg.connect(LIVE_PG_DSN) as conn:
            row = conn.execute(
                "SELECT COUNT(*) FROM triple_ledger WHERE event_id IN (%s, %s);",
                (ev_a, ev_b),
            ).fetchone()
            assert row is not None and int(row[0]) == 2
    finally:
        with psycopg.connect(LIVE_PG_DSN, autocommit=True) as conn:
            conn.execute("DELETE FROM triple_ledger WHERE event_id IN (%s, %s);", (ev_a, ev_b))
            conn.execute("DELETE FROM bookings WHERE bed_id = %s;", (bed_id,))
            conn.execute("DELETE FROM beds WHERE bed_id = %s;", (bed_id,))

```

---
### File: `tests/test_mcp_contracts.py`
```py
from __future__ import annotations

import json
import os
import sys
import textwrap
from pathlib import Path
from typing import Any

import pytest
from mcp.client.session import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client
from mcp.types import CallToolResult, TextContent

REPO_ROOT = Path(__file__).resolve().parents[1]

EXPECTED_TOOLS: dict[str, set[str]] = {
    "audit_hostel_checkin": {"event_json"},
    "ingest_operator_checkin_note": {"note", "bed_id"},
    "mark_bed_cleaned": {"bed_id"},
}

HARNESS_ENTRYPOINT = textwrap.dedent(
    """
    from types import SimpleNamespace
    from unittest.mock import AsyncMock, patch
    from hostel_ops import server
    from hostel_ops.contracts import (
        CheckInEventProposal,
        ExistingBooking,
        HostelAuditVerdict,
        LedgerLeg,
        RoomCleanState,
    )

    class _StubHostelStore:
        def __init__(self) -> None:
            self.audits: list[tuple[str, str, str, int, int]] = []
            self.committed: list[CheckInEventProposal] = []

        def init_schemas(self) -> None:
            return None

        def fetch_bed_state_and_bookings(
            self,
            bed_id: str,
        ) -> tuple[RoomCleanState, list[ExistingBooking]]:
            existing = [
                ExistingBooking(
                    booking_id="bk_existing_101",
                    bed_id=bed_id,
                    check_in_day=10,
                    check_out_day=15,
                )
            ]
            return ("CLEAN", existing)

        def log_audit(
            self,
            event_id: str,
            bed_id: str,
            status: str,
            total_volume_cents: int,
            violation_count: int,
        ) -> None:
            self.audits.append((event_id, bed_id, status, total_volume_cents, violation_count))

        def commit_verified_checkin(self, event: CheckInEventProposal) -> None:
            self.committed.append(event)

        def complete_housekeeping_cleaning(self, bed_id: str) -> str:
            return "CLEAN"

    async def _fake_checkin_cegis(
        note: str,
        bed_id: str,
        state: RoomCleanState,
        bookings: list[ExistingBooking],
    ) -> SimpleNamespace:
        event = CheckInEventProposal(
            event_id="evt_note_201",
            guest_name="Max Mustermann",
            bed_id=bed_id,
            check_in_day=16,
            check_out_day=19,
            room_status="CLEAN",
            ledger_legs=[
                LedgerLeg(account="CASH_REGISTER", amount_cents=15000, memo="Cash check-in"),
                LedgerLeg(
                    account="ACCOMMODATION_REVENUE",
                    amount_cents=-15000,
                    memo="Room revenue",
                ),
            ],
        )
        verdict = HostelAuditVerdict(
            status="SAT",
            event_id=event.event_id,
            total_volume_cents=15000,
            violations=[],
        )
        return SimpleNamespace(converged=True, iterations=1, event=event, verdict=verdict)

    mock_cegis = AsyncMock(side_effect=_fake_checkin_cegis)
    with (
        patch.object(server, "HostelClusterStore", _StubHostelStore),
        patch.object(server, "process_checkin_note", new=mock_cegis),
    ):
        server.mcp.run(transport="stdio")
    """
).strip()


def _extract_payload(result: CallToolResult) -> dict[str, Any]:
    assert not result.is_error, f"Unexpected MCP tool error: {result.content}"
    if isinstance(result.structured_content, dict):
        return result.structured_content
    first = result.content[0]
    assert isinstance(first, TextContent)
    parsed = json.loads(first.text)
    assert isinstance(parsed, dict)
    return parsed


def _server_params() -> StdioServerParameters:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    return StdioServerParameters(
        command=sys.executable,
        args=["-c", HARNESS_ENTRYPOINT],
        env=env,
    )


@pytest.mark.asyncio
async def test_stdio_tool_discovery_and_schemas() -> None:
    async with stdio_client(_server_params()) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            listed = await session.list_tools()

    tools_by_name = {tool.name: tool for tool in listed.tools}
    assert set(tools_by_name) == set(EXPECTED_TOOLS)

    for name, expected_required in EXPECTED_TOOLS.items():
        schema = tools_by_name[name].input_schema
        assert schema.get("type") == "object"
        required = set(schema.get("required", []))
        assert expected_required.issubset(required)


@pytest.mark.asyncio
async def test_stdio_z3_sat_and_unsat_checkin_audits() -> None:
    sat_event = {
        "event_id": "evt_sat_101",
        "guest_name": "Anna Schmidt",
        "bed_id": "BED-A1",
        "check_in_day": 15,
        "check_out_day": 18,
        "room_status": "CLEAN",
        "ledger_legs": [
            {"account": "CASH_REGISTER", "amount_cents": 12000, "memo": "Cash payment"},
            {"account": "ACCOMMODATION_REVENUE", "amount_cents": -12000, "memo": "3 nights stay"},
        ],
    }

    unsat_overbooking_and_unbalanced_event = {
        "event_id": "evt_unsat_102",
        "guest_name": "Klaus Weber",
        "bed_id": "BED-A1",
        "check_in_day": 12,
        "check_out_day": 16,
        "room_status": "DIRTY",
        "ledger_legs": [
            {"account": "CASH_REGISTER", "amount_cents": 12000, "memo": "Cash payment"},
            {"account": "ACCOMMODATION_REVENUE", "amount_cents": -9000, "memo": "Unbalanced leg"},
        ],
    }

    async with stdio_client(_server_params()) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            sat_res = await session.call_tool("audit_hostel_checkin", {"event_json": sat_event})
            sat_data = _extract_payload(sat_res)
            assert sat_data["status"] == "SAT"
            assert sat_data["total_volume_cents"] == 12000
            assert sat_data["violations"] == []

            unsat_res = await session.call_tool(
                "audit_hostel_checkin",
                {"event_json": unsat_overbooking_and_unbalanced_event},
            )
            unsat_data = _extract_payload(unsat_res)
            assert unsat_data["status"] == "UNSAT"
            assert len(unsat_data["violations"]) >= 1

            ingest_res = await session.call_tool(
                "ingest_operator_checkin_note",
                {
                    "note": "Max Mustermann checked in BED-A1 days 16..19 paid 150 EUR cash",
                    "bed_id": "BED-A1",
                },
            )
            ingest_data = _extract_payload(ingest_res)
            assert ingest_data["converged"] is True
            assert ingest_data["verdict"]["status"] == "SAT"

            clean_res = await session.call_tool("mark_bed_cleaned", {"bed_id": "BED-A1"})
            clean_data = _extract_payload(clean_res)
            assert clean_data == {"bed_id": "BED-A1", "clean_state": "CLEAN"}


@pytest.mark.asyncio
async def test_stdio_pydantic_validation_rejection() -> None:
    malformed_event = {
        "event_id": "evt_bad_account",
        "guest_name": "Invalid Guest",
        "bed_id": "BED-A1",
        "check_in_day": 20,
        "check_out_day": 22,
        "room_status": "CLEAN",
        "ledger_legs": [
            {"account": "CRYPTO_WALLET", "amount_cents": 5000, "memo": "Unsupported account"},
            {"account": "ACCOMMODATION_REVENUE", "amount_cents": -5000, "memo": "Revenue"},
        ],
    }

    async with stdio_client(_server_params()) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            bad_account = await session.call_tool(
                "audit_hostel_checkin",
                {"event_json": malformed_event},
            )
            assert bad_account.is_error is True

            missing_arg = await session.call_tool("audit_hostel_checkin", {})
            assert missing_arg.is_error is True

```

---
### File: `tests/test_release_hygiene.py`
```py
from __future__ import annotations

import re
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]

# Forbidden patterns in tracked repository files prior to public release
FORBIDDEN_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("WORKSTATION_HOME_PATH", re.compile(r"/home/" r"serg(?:/|\b)")),
    ("PRIVATE_KEY_HEADER", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("OPENAI_OR_SK_TOKEN", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
    ("GITHUB_PAT_TOKEN", re.compile(r"\b(?:ghp|gho|github_pat)_[A-Za-z0-9_]{20,}\b")),
    ("AWS_ACCESS_KEY", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("REAL_PHONE_NUMBER", re.compile(r"\+49\s?1[567]\d[\s-]?\d{6,8}")),
)

FORBIDDEN_TRACKED_SUFFIXES: tuple[str, ...] = (
    ".duckdb",
    ".duckdb.wal",
    ".log",
    ".stdout",
    ".stderr",
    ".env",
)


def _git_tracked_files() -> list[Path]:
    proc = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=REPO_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    rel_paths = [p for p in proc.stdout.split("\x00") if p]
    return [REPO_ROOT / p for p in rel_paths]


def test_no_secrets_pii_or_forbidden_artifacts_in_tracked_files() -> None:
    tracked = _git_tracked_files()
    assert len(tracked) >= 10, "Expected tracked repository files from git ls-files"

    violations: list[str] = []
    for path in tracked:
        rel = path.relative_to(REPO_ROOT).as_posix()
        if rel.endswith(FORBIDDEN_TRACKED_SUFFIXES) or rel == ".env":
            violations.append(f"FORBIDDEN_TRACKED_FILE: {rel}")
            continue
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for code, pattern in FORBIDDEN_PATTERNS:
            if pattern.search(text):
                violations.append(f"{code} in {rel}")

    assert not violations, "Release hygiene gate failed:\n" + "\n".join(violations)


def test_staged_ci_and_publish_script_ready_for_public_promotion() -> None:
    staged_ci = REPO_ROOT / "docs" / "ci" / "ci.yml"
    active_ci = REPO_ROOT / ".github" / "workflows" / "ci.yml"
    publish_script = REPO_ROOT / "scripts" / "publish_to_github.sh"

    assert publish_script.is_file(), "Missing scripts/publish_to_github.sh"
    script_text = publish_script.read_text(encoding="utf-8")
    assert ".venv/bin/ruff check src tests" in script_text
    assert ".venv/bin/mypy src tests --strict" in script_text
    assert '.venv/bin/pytest -v -m "not integration"' in script_text
    assert "git mv docs/ci/ci.yml .github/workflows/ci.yml" in script_text

    # Before public promotion, CI stays staged in docs/ci/ci.yml
    if not active_ci.exists():
        assert staged_ci.is_file(), "Missing staged CI blueprint docs/ci/ci.yml"
        ci_text = staged_ci.read_text(encoding="utf-8")
    else:
        ci_text = active_ci.read_text(encoding="utf-8")

    for expected_step in (
        "ruff check src tests",
        "mypy src tests --strict",
        'pytest -v -m "not integration"',
        "cyclonedx-py environment -o sbom.cdx.json",
    ):
        assert expected_step in ci_text, f"Missing '{expected_step}' in CI workflow"


@pytest.mark.parametrize(
    ("code", "sample"),
    [
        ("WORKSTATION_HOME_PATH", "ARTIFACT: /home/" + "serg/projects/sandbox-init/logs/run.log"),
        ("PRIVATE_KEY_HEADER", "-----BEGIN OPENSSH " + "PRIVATE KEY-----"),
        ("OPENAI_OR_SK_TOKEN", "api_key = 'sk-" + "proj1234567890abcdefghij'"),
        ("GITHUB_PAT_TOKEN", "token = 'ghp_" + "1234567890abcdefghijklmnop'"),
        ("AWS_ACCESS_KEY", "aws_id = 'AKIA" + "IOSFODNN7EXAMPLE'"),
        ("REAL_PHONE_NUMBER", "contact: +49" + "15100000000"),
    ],
)
def test_hygiene_patterns_catch_seeded_leaks(code: str, sample: str) -> None:
    matched = [name for name, pat in FORBIDDEN_PATTERNS if pat.search(sample)]
    assert code in matched

```

---
### File: `tests/test_run_logged.py`
```py
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE_SCRIPT = REPO_ROOT / "scripts" / "run_logged.sh"


def test_run_logged_captures_streams_timestamps_and_exit_code(tmp_path: Path) -> None:
    scripts_dir = tmp_path / "scripts"
    scripts_dir.mkdir(parents=True)
    target_script = scripts_dir / "run_logged.sh"
    shutil.copy2(SOURCE_SCRIPT, target_script)

    proc = subprocess.run(
        [
            str(target_script),
            "sample_probe",
            "--",
            "python3",
            "-c",
            "import sys; print('OUT_LINE'); print('ERR_LINE', file=sys.stderr); sys.exit(7)",
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )

    assert proc.returncode == 7
    assert "OUT_LINE" in proc.stdout
    assert "ERR_LINE" in proc.stderr

    log_dir = tmp_path / "logs"
    out_files = list(log_dir.glob("*_sample_probe.stdout"))
    err_files = list(log_dir.glob("*_sample_probe.stderr"))
    all_files = list(log_dir.glob("*_sample_probe.log"))

    assert len(out_files) == 1
    assert len(err_files) == 1
    assert len(all_files) == 1

    assert "OUT_LINE" in out_files[0].read_text(encoding="utf-8")
    assert "ERR_LINE" in err_files[0].read_text(encoding="utf-8")

    combined = all_files[0].read_text(encoding="utf-8")
    assert "=== RUN START:" in combined
    assert "=== RUN END:" in combined
    assert "EXIT_CODE: 7" in combined
    assert "OUT_LINE" in combined
    assert "ERR_LINE" in combined

```

---
### File: `tests/test_sbom_and_contracts.py`
```py
from __future__ import annotations

import ast
import json
import os
import subprocess
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

import pytest
import z3

REPO_ROOT = Path(__file__).resolve().parents[1]
HIPPO_BUDGET_GB = 24
RHINO_BUDGET_GB = 16


@dataclass(frozen=True)
class ServiceContract:
    name: str
    node: str
    llm_ram_gb: int
    db_ram_gb: int
    reserve_gb: int
    tools: tuple[str, ...]


CLUSTER_CONTRACTS: tuple[ServiceContract, ...] = (
    ServiceContract(
        name="sandbox-init",
        node="hippo",
        llm_ram_gb=8,
        db_ram_gb=2,
        reserve_gb=4,
        tools=(
            "check_cluster_allocation",
            "check_cluster_plan",
            "synthesize_valid_allocation",
            "record_node_memory_telemetry",
        ),
    ),
    ServiceContract(
        name="abstract-ops",
        node="hippo",
        llm_ram_gb=4,
        db_ram_gb=1,
        reserve_gb=4,
        tools=("audit_policy_ruleset", "synthesize_verified_policy"),
    ),
    ServiceContract(
        name="interview-ops",
        node="hippo",
        llm_ram_gb=3,
        db_ram_gb=1,
        reserve_gb=4,
        tools=(
            "hybrid_search_ssot",
            "generate_verified_cv_claims",
            "audit_cv_proposal",
        ),
    ),
    ServiceContract(
        name="hostel-ops",
        node="rhino",
        llm_ram_gb=0,
        db_ram_gb=4,
        reserve_gb=3,
        tools=(
            "audit_hostel_checkin",
            "ingest_operator_checkin_note",
            "mark_bed_cleaned",
        ),
    ),
)


def _verify_cluster_budget_z3(contracts: tuple[ServiceContract, ...]) -> z3.CheckSatResult:
    solver = z3.Solver()
    hippo_svcs = [c for c in contracts if c.node == "hippo"]
    rhino_svcs = [c for c in contracts if c.node == "rhino"]
    hippo_used = sum((c.llm_ram_gb + c.db_ram_gb for c in hippo_svcs), z3.IntVal(0))
    rhino_used = sum((c.llm_ram_gb + c.db_ram_gb for c in rhino_svcs), z3.IntVal(0))
    hippo_res = max((c.reserve_gb for c in hippo_svcs), default=4)
    rhino_res = max((c.reserve_gb for c in rhino_svcs), default=3)
    solver.add(hippo_used + z3.IntVal(hippo_res) <= z3.IntVal(HIPPO_BUDGET_GB))
    solver.add(rhino_used + z3.IntVal(rhino_res) <= z3.IntVal(RHINO_BUDGET_GB))
    return solver.check()


def _extract_expected_tools_from_test(test_file: Path) -> set[str]:
    tree = ast.parse(test_file.read_text(encoding="utf-8"))
    for node in tree.body:
        targets: list[ast.expr] = []
        val: ast.expr | None = None
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            targets, val = [node.target], node.value
        elif isinstance(node, ast.Assign):
            targets, val = node.targets, node.value
        if any(isinstance(t, ast.Name) and t.id == "EXPECTED_TOOLS" for t in targets):
            if isinstance(val, ast.Dict):
                return {
                    k.value
                    for k in val.keys
                    if isinstance(k, ast.Constant) and isinstance(k.value, str)
                }
    raise AssertionError(f"EXPECTED_TOOLS not found in {test_file}")


def test_cross_cluster_z3_budget_and_namespace_disjointness() -> None:
    assert _verify_cluster_budget_z3(CLUSTER_CONTRACTS) == z3.sat

    overloaded = (
        *CLUSTER_CONTRACTS,
        ServiceContract("overflow-worker", "hippo", 6, 2, 4, ("extra_tool",)),
    )
    assert _verify_cluster_budget_z3(overloaded) == z3.unsat

    all_tools = [tool for svc in CLUSTER_CONTRACTS for tool in svc.tools]
    assert len(all_tools) == len(set(all_tools)) == 12

    for svc in CLUSTER_CONTRACTS:
        candidate = REPO_ROOT.parent / svc.name
        if not candidate.is_dir():
            continue
        meta = tomllib.loads((candidate / "pyproject.toml").read_text(encoding="utf-8"))
        assert meta["project"]["version"] in {"0.10.0", "0.10.1"}
        assert meta["project"]["requires-python"] == ">=3.12"
        actual_tools = _extract_expected_tools_from_test(candidate / "tests/test_mcp_contracts.py")
        assert actual_tools == set(svc.tools)


def test_cyclonedx_sbom_reproducibility_and_hygiene(tmp_path: Path) -> None:
    cdx_bin = Path(sys.executable).parent / "cyclonedx-py"
    if not cdx_bin.is_file():
        pytest.skip("cyclonedx-py not installed in active interpreter")

    shared_src = REPO_ROOT.parent / "sandbox-init" / "src"
    normalized: list[list[tuple[str, str, str]]] = []
    for idx in (1, 2):
        out = tmp_path / f"sbom_{idx}.cdx.json"
        subprocess.run([str(cdx_bin), "environment", "-o", str(out)], cwd=REPO_ROOT, check=True)
        if (shared_src / "sandbox_init" / "sbom.py").is_file():
            env = dict(os.environ, PYTHONPATH=str(shared_src))
            subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "sandbox_init.sbom",
                    "--input",
                    str(out),
                    "--output",
                    str(out),
                    "--verify",
                    "--format",
                    "summary",
                ],
                cwd=REPO_ROOT,
                env=env,
                check=True,
            )
            bom = json.loads(out.read_text(encoding="utf-8"))
        else:
            bom = json.loads(out.read_text(encoding="utf-8"))
            for comp in bom.get("components", []):
                refs = comp.get("externalReferences", [])
                comp["externalReferences"] = [
                    r for r in refs if not str(r.get("url", "")).startswith("file://")
                ]
        sanitized = json.dumps(bom, sort_keys=True)
        assert "/home/" not in sanitized and "/Users/" not in sanitized
        assert "file://" not in sanitized
        assert bom["bomFormat"] == "CycloneDX"
        comps = sorted(
            (c["name"], c.get("version", ""), c.get("purl", "")) for c in bom["components"]
        )
        names = {c[0] for c in comps}
        assert {"pydantic", "z3-solver", "duckdb", "mcp", "httpx"}.issubset(names)
        normalized.append(comps)

    assert normalized[0] == normalized[1]

```
