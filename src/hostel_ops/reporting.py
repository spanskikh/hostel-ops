"""Read-only room and cleaning crew reporting for hostel-ops (FEAT-037)."""

from __future__ import annotations

from collections import Counter
from collections.abc import Mapping, Sequence
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

REPORT_REPO = "hostel-ops"
REPORT_DOMAIN = "hostel_room_crew"

ReportStatus = Literal["OK", "WARN", "ERROR"]


class ClusterDomainReport(BaseModel):
    """Frozen v1.0.0 executive rollup contract for hostel-ops."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    schema_version: Literal["1.0.0"] = "1.0.0"
    repo: str = Field(min_length=1, max_length=64)
    domain: str = Field(min_length=1, max_length=64)
    generated_at_utc: str = Field(min_length=1, max_length=64)
    status: ReportStatus
    metrics: dict[str, Any] = Field(default_factory=dict)
    alerts: list[str] = Field(default_factory=list)


def _utc_now_iso() -> str:
    """Return current UTC timestamp in ISO-8601 Z format."""
    return datetime.now(tz=UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _empty_metrics() -> dict[str, Any]:
    """Return zeroed baseline metrics for missing or empty sources."""
    return {
        "total_rooms": 0,
        "total_beds": 0,
        "occupied_beds": 0,
        "bed_utilization_pct": 0.0,
        "by_status": {},
        "by_subtype": {},
        "cleaning_sla_breaches": 0,
        "out_of_service_count": 0,
        "maintenance_downtime_minutes": 0,
        "capacity_violation_count": 0,
    }


def _evaluate_alerts_and_status(
    metrics: Mapping[str, Any],
) -> tuple[ReportStatus, list[str]]:
    """Derive report status and structured alerts from room metrics."""
    total_rooms = int(metrics.get("total_rooms", 0))
    if total_rooms == 0:
        return "WARN", ["EMPTY_LEDGER: 0 rooms available for reporting."]

    alerts: list[str] = []
    status: ReportStatus = "OK"

    cap_violations = int(metrics.get("capacity_violation_count", 0))
    if cap_violations > 0:
        status = "ERROR"
        alerts.append(
            f"CAPACITY_VIOLATION: {cap_violations} room(s) exceeded beds."
        )

    sla_breaches = int(metrics.get("cleaning_sla_breaches", 0))
    if sla_breaches > 0:
        if status == "OK":
            status = "WARN"
        alerts.append(
            f"CLEANING_SLA_BREACH: {sla_breaches} room(s) breached SLA."
        )

    oos_count = int(metrics.get("out_of_service_count", 0))
    downtime = int(metrics.get("maintenance_downtime_minutes", 0))
    if oos_count > 0 or downtime > 0:
        if status == "OK":
            status = "WARN"
        alerts.append(
            f"MAINTENANCE_LOCK: {oos_count} out_of_service "
            f"({downtime} min downtime)."
        )

    return status, alerts


def compute_room_metrics(
    rows: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Compute room/bed utilization, SLA breaches, and downtime metrics."""
    if not rows:
        return _empty_metrics()

    by_status: Counter[str] = Counter()
    by_subtype: Counter[str] = Counter()
    total_beds = 0
    occupied_beds = 0
    sla_breaches = 0
    oos_count = 0
    downtime_total = 0
    cap_violations = 0

    for row in rows:
        st = str(row.get("status", "available_clean"))
        sub = str(row.get("subtype", "hotel-like"))
        beds = int(row.get("bed_count", 0))
        occ = int(row.get("occupied_beds", 0))
        sla_min = int(row.get("cleaning_sla_minutes", 0))
        elapsed_min = int(row.get("cleaning_elapsed_minutes", 0))
        downtime = int(row.get("maintenance_downtime_minutes", 0))
        cap_flag = bool(row.get("capacity_violation", False))

        by_status[st] += 1
        by_subtype[sub] += 1
        total_beds += beds
        occupied_beds += occ
        if elapsed_min > sla_min and sla_min > 0:
            sla_breaches += 1
        if st == "out_of_service":
            oos_count += 1
        downtime_total += max(0, downtime)
        if cap_flag or occ > beds:
            cap_violations += 1

    if total_beds > 0:
        utilization_pct = round(100.0 * occupied_beds / total_beds, 2)
    else:
        utilization_pct = 0.0

    return {
        "total_rooms": len(rows),
        "total_beds": total_beds,
        "occupied_beds": occupied_beds,
        "bed_utilization_pct": utilization_pct,
        "by_status": dict(sorted(by_status.items())),
        "by_subtype": dict(sorted(by_subtype.items())),
        "cleaning_sla_breaches": sla_breaches,
        "out_of_service_count": oos_count,
        "maintenance_downtime_minutes": downtime_total,
        "capacity_violation_count": cap_violations,
    }


def _read_duckdb_rows_readonly(db_path: Path) -> list[dict[str, Any]]:
    """Read room_cleaning_ledger rows using read_only=True DuckDB mode."""
    import duckdb

    con = duckdb.connect(str(db_path), read_only=True)
    try:
        tables = {
            row[0]
            for row in con.execute(
                "SELECT table_name FROM information_schema.tables"
            ).fetchall()
        }
        if "room_cleaning_ledger" not in tables:
            return []
        cursor = con.execute(
            "SELECT room_id, property_id, subtype, status, bed_count, "
            "occupied_beds, cleaning_sla_minutes, cleaning_elapsed_minutes, "
            "maintenance_downtime_minutes, capacity_violation "
            "FROM room_cleaning_ledger"
        )
        cols = [
            "room_id",
            "property_id",
            "subtype",
            "status",
            "bed_count",
            "occupied_beds",
            "cleaning_sla_minutes",
            "cleaning_elapsed_minutes",
            "maintenance_downtime_minutes",
            "capacity_violation",
        ]
        return [dict(zip(cols, rec, strict=True)) for rec in cursor.fetchall()]
    finally:
        con.close()


def export_hostel_report(
    db_path: Path | str | None = None,
    *,
    room_snapshot: Mapping[str, Any] | None = None,
) -> ClusterDomainReport:
    """Export a ClusterDomainReport v1.0.0 from DuckDB or snapshot data."""
    now = _utc_now_iso()

    if room_snapshot is not None:
        metrics = dict(_empty_metrics())
        metrics.update(dict(room_snapshot))
        status, alerts = _evaluate_alerts_and_status(metrics)
        return ClusterDomainReport(
            repo=REPORT_REPO,
            domain=REPORT_DOMAIN,
            generated_at_utc=now,
            status=status,
            metrics=metrics,
            alerts=alerts,
        )

    if db_path is None:
        return ClusterDomainReport(
            repo=REPORT_REPO,
            domain=REPORT_DOMAIN,
            generated_at_utc=now,
            status="WARN",
            metrics=_empty_metrics(),
            alerts=["NO_SOURCE: neither db_path nor snapshot provided."],
        )

    resolved = Path(db_path)
    if not resolved.is_file():
        return ClusterDomainReport(
            repo=REPORT_REPO,
            domain=REPORT_DOMAIN,
            generated_at_utc=now,
            status="WARN",
            metrics=_empty_metrics(),
            alerts=[f"MISSING_DB: database not found ({resolved.name})."],
        )

    rows = _read_duckdb_rows_readonly(resolved)
    if not rows:
        return ClusterDomainReport(
            repo=REPORT_REPO,
            domain=REPORT_DOMAIN,
            generated_at_utc=now,
            status="WARN",
            metrics=_empty_metrics(),
            alerts=["EMPTY_DB: room_cleaning_ledger contains 0 rows."],
        )

    metrics = compute_room_metrics(rows)
    status, alerts = _evaluate_alerts_and_status(metrics)
    return ClusterDomainReport(
        repo=REPORT_REPO,
        domain=REPORT_DOMAIN,
        generated_at_utc=now,
        status=status,
        metrics=metrics,
        alerts=alerts,
    )
