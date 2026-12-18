# Changelog

All notable changes and formal Change Requests (CRs) for `hostel-ops` are documented in this file.

## [1.2.0] - 2026-12-18 — CR-053: Product end-user workflow UIs, Z3 guards, read-only DuckDB reporting & 6-repo executive rollup (FEAT-034..037)
### Objective & Risk Mitigated
- **Traceability:** Change Request `CR-053` (`CAPA-025`).
- **Summary:** Product end-user workflow UIs, Z3 guards, read-only DuckDB reporting & 6-repo executive rollup (FEAT-034..037)

## [1.1.0] - 2026-12-14 — CR-050: Manifest-Driven Cluster Version & Contract Sync (`CAPA-026`, `CAPA-025`)
### Objective & Risk Mitigated
- **Closed Residual Risk:** Replaced brittle fallback-vs-live version equality checks and stale `sandbox-init` version assumptions in `tests/test_sbom_and_contracts.py` with stdlib-only dynamic `spanskikh/cluster_manifest.json` resolution paired with a forward-compatible SemVer-floor standalone CI fallback (`>=` on fallback, exact `==` on live manifest), preventing recurring `CAPA-025` minor-bump cascades across sibling repositories.
- **Traceability:** Change Request `CR-050` (`CAPA-026`, `CAPA-025`, `CAPA-020`, `CAPA-022`).

### Added & Changed
- `tests/test_sbom_and_contracts.py`: Added strict SemVer parser `_parse_semver()`, provenance-aware `_load_cluster_manifest_with_source()`, `_assert_version_compatible()`, fail-closed malformed manifest rejection (`AC-03`), forward-compatible fallback floor parity (`AC-02`), and synchronized `_FALLBACK_MANIFEST` floors to `CR-050` (`hostel-ops` `1.1.0`, `sandbox-init` `1.4.0`, `abstract-ops` `2.1.0`, `interview-ops` `1.1.0`, `logistics-ops` `2.1.0`, `telemetry-ops` `0.2.0`).
- `pyproject.toml` & `CHANGELOG.md`: Synchronized `CAPA-025` minor bump `1.0.0 -> 1.1.0`.

### Verification Evidence
- `./scripts/run_logged.sh cr050_ruff -- .venv/bin/ruff check src tests`: `All checks passed!` (`EXIT_CODE: 0`).
- `./scripts/run_logged.sh cr050_mypy -- .venv/bin/mypy src tests --strict`: `Success: no issues found in 16 source files` (`EXIT_CODE: 0`).
- `.venv/bin/pytest -v -m "not integration"`: `50 passed, 2 deselected` (`EXIT_CODE: 0`).

## [Unreleased] - 2026-12-14 — CR-048: Cross-Cluster MCP Tool Baseline Sync (`FEAT-031`)
### Objective & Risk Mitigated
- **Closed Residual Risk:** Replaced stale hardcoded 5-repo / `20`-tool `CLUSTER_CONTRACTS` assertions in `tests/test_sbom_and_contracts.py` with a stdlib-only `spanskikh/cluster_manifest.json` loader and an embedded `28`-tool / `6`-service standalone CI fallback (including `telemetry-ops` `0.2.0` on `rhino` and `logistics-ops` `2.0.0`), eliminating cross-cluster contract drift without adding external dependencies or bumping `[project].version` (`1.0.0`).
- **Traceability:** Change Request `CR-048` (`FEAT-031`, `CAPA-020`, `CAPA-021`, `CAPA-022`), `ADR-HOS-005`.

### Added & Changed
- `tests/test_sbom_and_contracts.py`: Added `_FALLBACK_MANIFEST`, `_CLUSTER_NODE_BUDGETS`, `_load_cluster_manifest()`, `_build_cluster_contracts()`, `@*.tool` AST decorator fallback in `_extract_mcp_tool_names()`, exact sibling `pyproject.toml` version parity assertions, and `@pytest.mark.ac("AC-01".."AC-03")` contract/fallback/AST tests.
- `pyproject.toml`: Registered `"ac: acceptance criteria traceability marker"` under `[tool.pytest.ini_options] markers` (keeping `[project].version = "1.0.0"` unchanged).
- `docs/ARCHITECTURE.md`: Recorded `ADR-HOS-005` for manifest-driven cross-cluster contract parity.

### Verification Evidence
- `./scripts/run_logged.sh cr048_ruff -- .venv/bin/ruff check src tests`: `All checks passed!` (`EXIT_CODE: 0`).
- `./scripts/run_logged.sh cr048_mypy -- .venv/bin/mypy src tests --strict`: `Success: no issues found in 16 source files` (`EXIT_CODE: 0`).
- `.venv/bin/pytest -v -m "not integration"`: `49 passed, 2 deselected` (`EXIT_CODE: 0`).

## [1.0.0] - 2026-11-29 — CR-034: Release v1.0.0 Cluster Version Sync & Contract Parity
### Objective & Risk Mitigated
- **Closed Residual Risk:** Synchronized v1.0.0 version freeze and CycloneDX SBOM / MCP contract parity for the spanskikh/sandbox-init Release Evidence Bundle (CR-034).
- **Traceability:** Change Request `CR-034` (`FEAT-008`), `CAPA-011` (`pyproject.toml` bumped to `1.0.0`, `tests/test_sbom_and_contracts.py`, `docs/ENGINEERING_PROFILE.md`, `CHANGELOG.md`).

### Verification Evidence
- `./scripts/run_logged.sh v100_ruff -- .venv/bin/ruff check src tests`: `All checks passed!` (`EXIT_CODE: 0`).
- `./scripts/run_logged.sh v100_mypy -- .venv/bin/mypy src tests --strict`: `Success: no issues found in 16 source files` (`EXIT_CODE: 0`).
- `./scripts/run_logged.sh v100_pytest -- .venv/bin/pytest -v -m "not integration"`: `47 passed, 2 deselected` (`EXIT_CODE: 0`).

## [0.10.2] - 2026-11-29 — Phase B Verification Remediation (`BUG-010`, `BUG-011`, `CAPA-015`, `CAPA-016`)
### Objective & Risk Mitigated
- **Closed Residual Risk:** Eliminated cross-bed state-binding bypass and audit-log spoofing (`BUG-010`), replaced ceremonial `Z3` tracking predicates with genuine iterative `solver.unsat_core()` extraction (`BUG-011`), hardened PEP 517 packaging, non-root `Dockerfile`, `docker-compose.yml` healthchecks, and CI/test hygiene (`CAPA-015`), and synchronized `README.md`, `docs/ARCHITECTURE.md`, and `docs/ENGINEERING_PROFILE.md` (`CAPA-016`).
- **Traceability:** Phase B Verification Re-Audit (`audits/phase_b_verification_re_audit_report_hostel_ops_v0_10_1.md`); `BUG-010`, `BUG-011`, `CAPA-015`, `CAPA-016`.

### Fixed & Changed
- **BUG-010 (Cross-Bed State-Binding & Storage Integrity):** Added `expected_bed_id: str | None = None` (`inv_bed_binding`) in `src/hostel_ops/verifier.py`, forwarded `expected_bed_id=bed_id` in `src/hostel_ops/cegis.py`, enforced pre-commit `res.event.bed_id == bed_id` in `src/hostel_ops/server.py`, and hardened `src/hostel_ops/storage.py` with `beds.clean_state` `CHECK`, `triple_ledger` `REFERENCES bookings(booking_id)`, pre-commit zero-sum/volume guards, thread-locked `DuckDB` writes, and process-level `init_schemas()` caching.
- **BUG-011 (Genuine Iterative Z3 `unsat_core()`):** Refactored `verify_checkin_event` to encode invariants under assumption literals (`Implies(atom, expr)`), iteratively peel `solver.unsat_core()` to collect all minimal cores deterministically into `HostelAuditVerdict.unsat_cores`, and removed dead `reasons["inv_clean"]` and plain-Python `if` violation recomputation.
- **CAPA-015 (Packaging, Non-Root Docker, Compose, Env Vars & Tests):** Added PEP 517 `[build-system]` and `[tool.setuptools.packages.find]` (`version = "0.10.2"`) in `pyproject.toml`; hardened `Dockerfile` (`USER appuser`, `pip install --no-cache-dir .`) and `docker-compose.yml` (`pg_isready` `healthcheck`, `condition: service_healthy`, `host-gateway`, `stdin_open: true`, named volumes); standardized `POSTGRES_DSN` and `OLLAMA_URL` defaults across `src/` and `tests/`; aligned `.github/workflows/ci.yml`; added `httpx.MockTransport` CEGIS tests (`tests/test_cegis_mock_transport.py`), `rowcount == 0` rollback and balance-guard unit tests, and expanded `Hypothesis` fuzzing.
- **CAPA-016 (Hygiene & Docs Sync):** Replaced username-specific path regex in `tests/test_release_hygiene.py` with generic `r"/(?:home|Users)/[A-Za-z0-9._-]+/"` plus non-`.git` Docker fallback; updated `cegis.py::_offline_demo()` to print `unsat_cores` and `violations`; refreshed `README.md`, `docs/ARCHITECTURE.md`, and `docs/ENGINEERING_PROFILE.md`.

### Verification Evidence
- `./scripts/run_logged.sh v0102_final_ruff -- .venv/bin/ruff check src tests`: `All checks passed!` (`0` errors).
- `./scripts/run_logged.sh v0102_final_mypy -- .venv/bin/mypy src tests --strict`: `Success: no issues found in 16 source files`.
- `./scripts/run_logged.sh v0102_final_pytest -- .venv/bin/pytest -v -m "not integration"`: `45 passed, 2 deselected`.

## [0.10.1] - 2026-11-28

### Fixed
- **BUG-006:** Pass authoritative PostgreSQL `clean_state` into `verify_checkin_event` and guard `commit_verified_checkin` with `WHERE clean_state = 'CLEAN'`.
- **CAPA-014 & FEAT-011:** Add English-only `*.py` hygiene gate, deduplicated `CHANGELOG.md`, standalone Docker setup, and `--offline` demo (genuine `Z3 unsat_core()` extraction completed in `v0.10.2` under `BUG-011`).

### Verification Evidence
- Commit `dc4e07f`: `./scripts/run_logged.sh v0101_ruff` (`0` errors), `v0101_mypy` (`0` issues), `v0101_pytest` (`31 passed, 2 deselected`).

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
