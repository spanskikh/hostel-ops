"""Red-phase tests for hostel_ops.reporting (CR-053 / AC-06)."""

from __future__ import annotations

import ast
import hashlib
import inspect
from pathlib import Path
from typing import Any

import duckdb
import pytest
from pydantic import ValidationError

from hostel_ops import reporting
from hostel_ops.reporting import (
    ClusterDomainReport,
    export_hostel_report,
)

_ROLLUP_REQUIRED_KEYS: frozenset[str] = frozenset(
    {
        "schema_version",
        "repo",
        "domain",
        "generated_at_utc",
        "status",
        "metrics",
        "alerts",
    }
)


def _sha256_file(path: Path) -> str:
    """Return hex SHA-256 digest of a file for read-only invariance checks.

    Args:
        path: Path to the file to hash.

    Returns:
        Lowercase 64-character SHA-256 hex digest.
    """
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _seed_hostel_duckdb(
    db_path: Path,
    *,
    room_rows: list[tuple[Any, ...]] | None = None,
) -> None:
    """Create a room/crew DuckDB fixture for read-only report tests.

    Args:
        db_path: Destination path for the temporary DuckDB database.
        room_rows: Optional rows for room_cleaning_ledger.
    """
    con = duckdb.connect(str(db_path))
    try:
        con.execute(
            "CREATE TABLE room_cleaning_ledger ("
            "room_id VARCHAR, property_id VARCHAR, subtype VARCHAR, "
            "status VARCHAR, bed_count INTEGER, occupied_beds INTEGER, "
            "cleaning_sla_minutes INTEGER, cleaning_elapsed_minutes INTEGER, "
            "maintenance_downtime_minutes INTEGER, "
            "capacity_violation BOOLEAN)"
        )
        if room_rows:
            con.executemany(
                "INSERT INTO room_cleaning_ledger VALUES "
                "(?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                room_rows,
            )
    finally:
        con.close()


@pytest.mark.ac("AC-06")
def test_cluster_domain_report_v1_strict_forbid_and_frozen() -> None:
    """Verify ClusterDomainReport v1.0.0 enforces extra=forbid and frozen."""
    report = ClusterDomainReport(
        repo="hostel-ops",
        domain="hostel_room_crew",
        generated_at_utc="2026-12-18T09:30:00Z",
        status="OK",
        metrics={"total_rooms": 3, "bed_utilization_pct": 50.0},
        alerts=[],
    )
    assert report.schema_version == "1.0.0"
    assert report.repo == "hostel-ops"
    assert report.domain == "hostel_room_crew"

    # INVARIANT: serialized keys must match executive_rollup.py v1.0.0 schema.
    dumped = report.model_dump(mode="json")
    assert set(dumped.keys()) == _ROLLUP_REQUIRED_KEYS

    # INVARIANT: frozen=True forbids post-construction mutation.
    with pytest.raises(ValidationError):
        report.status = "ERROR"  # type: ignore[misc]

    # INVARIANT: extra="forbid" rejects unknown payload fields.
    with pytest.raises(ValidationError):
        ClusterDomainReport.model_validate(
            {
                "schema_version": "1.0.0",
                "repo": "hostel-ops",
                "domain": "hostel_room_crew",
                "generated_at_utc": "2026-12-18T09:30:00Z",
                "status": "OK",
                "metrics": {},
                "alerts": [],
                "rogue_key": "forbidden",
            }
        )


@pytest.mark.ac("AC-06")
def test_export_hostel_report_missing_and_empty_db_warn(
    tmp_path: Path,
) -> None:
    """Verify missing or empty DB returns WARN with zero file creation."""
    missing_db = tmp_path / "missing_hostel.duckdb"
    missing_rep = export_hostel_report(missing_db)
    assert isinstance(missing_rep, ClusterDomainReport)
    assert missing_rep.schema_version == "1.0.0"
    assert missing_rep.repo == "hostel-ops"
    assert missing_rep.domain == "hostel_room_crew"
    assert missing_rep.status == "WARN"
    assert missing_rep.metrics["total_rooms"] == 0
    assert len(missing_rep.alerts) >= 1
    # INVARIANT: missing DB read must never create a DuckDB file on disk.
    assert not missing_db.exists()

    empty_db = tmp_path / "empty_hostel.duckdb"
    _seed_hostel_duckdb(empty_db, room_rows=[])
    sha_before = _sha256_file(empty_db)
    empty_rep = export_hostel_report(empty_db)
    assert _sha256_file(empty_db) == sha_before
    assert empty_rep.status == "WARN"
    assert empty_rep.metrics["total_rooms"] == 0
    assert len(empty_rep.alerts) >= 1


@pytest.mark.ac("AC-06")
def test_export_hostel_report_healthy_metrics_and_readonly_sha256(
    tmp_path: Path,
) -> None:
    """Verify healthy DB exports OK, SLA/utilization metrics, and SHA-256."""
    db_path = tmp_path / "hostel_ok.duckdb"
    _seed_hostel_duckdb(
        db_path,
        room_rows=[
            (
                "RM-HTL-101",
                "PROP-HTL-01",
                "hotel-like",
                "occupied",
                2,
                2,
                45,
                30,
                0,
                False,
            ),
            (
                "RM-DRM-201",
                "PROP-DRM-01",
                "dormitory",
                "occupied",
                6,
                4,
                60,
                45,
                0,
                False,
            ),
            (
                "RM-COT-501",
                "PROP-COT-01",
                "cottage",
                "available_clean",
                4,
                0,
                90,
                50,
                0,
                False,
            ),
        ],
    )
    sha_before = _sha256_file(db_path)
    report = export_hostel_report(db_path)
    sha_after = _sha256_file(db_path)

    # INVARIANT: read_only=True DuckDB connection must preserve file SHA-256.
    assert sha_before == sha_after
    assert report.schema_version == "1.0.0"
    assert report.repo == "hostel-ops"
    assert report.domain == "hostel_room_crew"
    assert report.status == "OK"
    assert report.alerts == []

    metrics = report.metrics
    assert metrics["total_rooms"] == 3
    assert metrics["total_beds"] == 12
    assert metrics["occupied_beds"] == 6
    assert metrics["bed_utilization_pct"] == 50.0
    assert metrics["by_status"]["occupied"] == 2
    assert metrics["by_status"]["available_clean"] == 1
    assert metrics["by_subtype"]["hotel-like"] == 1
    assert metrics["by_subtype"]["dormitory"] == 1
    assert metrics["by_subtype"]["cottage"] == 1
    assert metrics["cleaning_sla_breaches"] == 0
    assert metrics["out_of_service_count"] == 0
    assert metrics["maintenance_downtime_minutes"] == 0
    assert metrics["capacity_violation_count"] == 0


@pytest.mark.ac("AC-06")
def test_export_hostel_report_sla_warn_and_capacity_error_escalation(
    tmp_path: Path,
) -> None:
    """Verify SLA breaches escalate to WARN and capacity breach to ERROR."""
    db_warn = tmp_path / "hostel_warn.duckdb"
    _seed_hostel_duckdb(
        db_warn,
        room_rows=[
            (
                "RM-SHL-101",
                "PROP-SHL-01",
                "shelter",
                "cleaning_in_progress",
                8,
                0,
                45,
                75,
                0,
                False,
            ),
            (
                "RM-APT-201",
                "PROP-APT-01",
                "apartment",
                "out_of_service",
                4,
                0,
                60,
                0,
                180,
                False,
            ),
        ],
    )
    sha_warn_before = _sha256_file(db_warn)
    warn_rep = export_hostel_report(db_warn)
    assert _sha256_file(db_warn) == sha_warn_before
    assert warn_rep.status == "WARN"
    assert warn_rep.metrics["cleaning_sla_breaches"] == 1
    assert warn_rep.metrics["out_of_service_count"] == 1
    assert warn_rep.metrics["maintenance_downtime_minutes"] == 180
    assert any("SLA" in alert.upper() for alert in warn_rep.alerts)

    # Capacity violation breaks headcount <= bed_count -> ERROR escalation.
    db_err = tmp_path / "hostel_err.duckdb"
    _seed_hostel_duckdb(
        db_err,
        room_rows=[
            (
                "RM-DRM-999",
                "PROP-DRM-01",
                "dormitory",
                "occupied",
                4,
                6,
                45,
                80,
                0,
                True,
            ),
        ],
    )
    sha_err_before = _sha256_file(db_err)
    err_rep = export_hostel_report(db_err)
    assert _sha256_file(db_err) == sha_err_before
    assert err_rep.status == "ERROR"
    assert err_rep.metrics["capacity_violation_count"] == 1
    assert any("CAPACITY" in alert.upper() for alert in err_rep.alerts)
    assert any("SLA" in alert.upper() for alert in err_rep.alerts)


@pytest.mark.ac("AC-06")
def test_export_hostel_report_accepts_in_memory_snapshot() -> None:
    """Verify snapshot mode returns valid ClusterDomainReport cleanly."""
    report = export_hostel_report(
        room_snapshot={
            "total_rooms": 5,
            "by_status": {"available_clean": 3, "occupied": 2},
            "by_subtype": {
                "hotel-like": 1,
                "shelter": 1,
                "dormitory": 1,
                "apartment": 1,
                "cottage": 1,
            },
            "total_beds": 20,
            "occupied_beds": 10,
            "bed_utilization_pct": 50.0,
            "cleaning_sla_breaches": 0,
            "out_of_service_count": 0,
            "maintenance_downtime_minutes": 0,
            "capacity_violation_count": 0,
        }
    )
    assert report.schema_version == "1.0.0"
    assert report.repo == "hostel-ops"
    assert report.domain == "hostel_room_crew"
    assert report.status == "OK"
    assert report.metrics["total_rooms"] == 5
    assert report.metrics["bed_utilization_pct"] == 50.0
    assert report.alerts == []


@pytest.mark.ac("AC-06")
def test_reporting_module_has_zero_sandbox_init_imports() -> None:
    """Verify AST of hostel_ops.reporting contains zero sandbox_init."""
    source = Path(inspect.getsourcefile(reporting) or "").read_text("utf-8")
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert not alias.name.startswith("sandbox_init")
        elif isinstance(node, ast.ImportFrom) and node.module:
            assert not node.module.startswith("sandbox_init")
