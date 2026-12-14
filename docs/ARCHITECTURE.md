# Architecture & Formal Verification Design — `hostel-ops`

Domain-level architecture for neuro-symbolic check-in operations, housekeeping state machines, and triple-entry ledger accounting across `hippo` (`Z3` + `DuckDB`) and `rhino` (`PostgreSQL` + `btree_gist`). Part of the [`sandbox-init`](https://github.com/spanskikh/sandbox-init) cluster.

## 1. Transactional & Dual-Layer Invariant Topology
```mermaid
flowchart TD
    NOTE[Unstructured Check-In Note] --> LLM[Ollama: qwen2.5-coder:7b]
    PG[(rhino: PostgreSQL OLTP)] -->|Bed State & Active Bookings| Z3{Z3 Invariant Gate}
    LLM -->|CheckInEventProposal| Z3
    Z3 -->|Zero-Sum Legs & Disjoint Intervals & CLEAN & Bed Binding| TX[Atomic PostgreSQL TX]
    TX -->|EXCLUDE USING gist + FK + CHECK| PG
    TX -->|Audit Telemetry| DUCK[(DuckDB)]
    Z3 -->|UNSAT + unsat_core Violations| LLM
```

## 2. Architecture Decision Records (ADR)
- **ADR-HOS-001 (Defense-in-Depth Anti-Overbooking — CR-004 & CR-007):** `Z3` proves interval disjointness (`co <= b_ci OR ci >= b_co`) prior to commit, while `PostgreSQL` enforces `EXCLUDE USING gist (bed_id WITH =, int4range(check_in_day, check_out_day, '[)') WITH &&)` in the storage engine to eliminate TOCTOU race conditions.
- **ADR-HOS-002 (Idempotent DDL Catalog Migration & Process Caching — BUG-001 / CAPA-001 / BUG-010):** `init_schemas()` verifies `pg_constraint` explicitly via `DO $$ ... ALTER TABLE ... $$` (for `bookings_no_overlap_excl`, `beds_clean_state_chk`, and `triple_ledger_booking_id_fkey`) instead of relying on `CREATE TABLE IF NOT EXISTS`, and caches initialization per `(pg_dsn, duck_path)` in-process so hot-path MCP tool calls avoid repeated catalog locks.
- **ADR-HOS-003 (Triple-Entry Conservation & Pre-Commit Guard):** Every financial event requires balanced legs (`sum(amount_cents) == 0`) with strictly positive volume (`vol > 0`), enforced symbolically in `Z3` and re-verified before DB execution in `commit_verified_checkin`.
- **ADR-HOS-004 (Genuine Iterative Z3 `unsat_core()` & Cross-Bed State Binding — BUG-010 & BUG-011):** `verify_checkin_event` encodes every invariant under boolean assumption literals (`Implies(atom, expr)`), iteratively peels `solver.unsat_core()` to collect all failing cores deterministically into `HostelAuditVerdict.unsat_cores`, and enforces `event.bed_id == expected_bed_id` (`inv_bed_binding`) alongside a pre-commit assertion in `ingest_operator_checkin_note`.
- **ADR-HOS-005 (Manifest-Driven Cross-Cluster MCP Contract Parity — CR-048 & CAPA-020):** `tests/test_sbom_and_contracts.py` loads canonical sibling tool registries (`28` disjoint tools across `6` product/orchestrator repos including `telemetry-ops` and `logistics-ops` `v2.0.0`) and exact versions from sibling `../spanskikh/cluster_manifest.json` via stdlib `json`, falling back cleanly to an embedded `28`-tool baseline snapshot in standalone CI/Docker builds (`CAPA-015`).

## 3. Trade-offs & Risk Control Matrix
- **Cross-Bed Prompt Injection / Hallucination (`BUG-010`):** Enforced at both the `Z3` verifier (`inv_bed_binding` via `expected_bed_id`) and pre-commit `server.py` guard before `commit_verified_checkin` and `DuckDB` audit logging.
- **Ceremonial SMT Diagnostics (`BUG-011`):** Eliminated plain-Python violation recomputation; every reported violation maps 1:1 to a genuine `solver.unsat_core()` symbol returned by `Z3`.
- **Concurrent Booking & Clean-State TOCTOU (`BUG-001`, `BUG-006`):** Database-level `btree_gist` exclusion constraint (`23P01` `ExclusionViolation`), `beds.clean_state` `CHECK` constraint, `triple_ledger` foreign key to `bookings(booking_id)`, and optimistic `WHERE bed_id = %s AND clean_state = 'CLEAN'` rollback guard verified under unit and barrier-synchronized `asyncio` concurrency tests.
- **Stateful Schema Drift (`CAPA-001`):** Idempotent `pg_constraint` migration guards + live `@pytest.mark.integration` test against `rhino` (`CAPA-002`).
