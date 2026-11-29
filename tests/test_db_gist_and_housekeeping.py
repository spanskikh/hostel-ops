from __future__ import annotations

from unittest.mock import MagicMock, patch

import pytest

from hostel_ops.contracts import CheckInEventProposal, LedgerLeg
from hostel_ops.storage import HostelClusterStore


def _sample_event(
    *,
    debit: int = 9000,
    credit: int = -9000,
) -> CheckInEventProposal:
    return CheckInEventProposal(
        event_id="evt_store_01",
        guest_name="Maria Lindner",
        bed_id="B-101-1",
        check_in_day=10,
        check_out_day=12,
        room_status="CLEAN",
        ledger_legs=[
            LedgerLeg(account="CASH_REGISTER", amount_cents=debit, memo="Cash"),
            LedgerLeg(account="ACCOMMODATION_REVENUE", amount_cents=credit, memo="Stay"),
        ],
    )


def test_init_schemas_enforces_btree_gist_and_integrity_constraints() -> None:
    HostelClusterStore.reset_schema_cache()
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
        store = HostelClusterStore(pg_dsn="postgresql://stub-ddl", duck_path=":memory:")
        store.init_schemas()

    joined = "\n".join(executed_sql)
    assert "CREATE EXTENSION IF NOT EXISTS btree_gist" in joined
    assert "EXCLUDE USING gist" in joined
    assert "int4range(check_in_day, check_out_day, '[)')" in joined
    assert "CHECK (clean_state IN ('CLEAN', 'DIRTY', 'MAINTENANCE'))" in joined
    assert "REFERENCES bookings(booking_id)" in joined


def test_init_schemas_is_cached_per_process() -> None:
    HostelClusterStore.reset_schema_cache()
    mock_conn = MagicMock()
    mock_ctx = MagicMock()
    mock_ctx.__enter__.return_value = mock_conn
    mock_ctx.__exit__.return_value = False

    with (
        patch("hostel_ops.storage.psycopg.connect", return_value=mock_ctx) as mock_pg,
        patch("hostel_ops.storage.duckdb.connect") as mock_duck,
    ):
        s1 = HostelClusterStore(pg_dsn="postgresql://stub-cache", duck_path=":memory:")
        s2 = HostelClusterStore(pg_dsn="postgresql://stub-cache", duck_path=":memory:")
        s1.init_schemas()
        s2.init_schemas()

    assert mock_pg.call_count == 1
    assert mock_duck.call_count == 1


def test_commit_verified_checkin_rolls_back_when_update_rowcount_is_zero() -> None:
    mock_conn = MagicMock()
    mock_tx = MagicMock()
    mock_tx.__enter__.return_value = None
    mock_tx.__exit__.return_value = False
    mock_conn.transaction.return_value = mock_tx

    update_cursor = MagicMock()
    update_cursor.rowcount = 0
    default_cursor = MagicMock()
    default_cursor.rowcount = 1

    def _exec_side_effect(sql: str, *args: object) -> MagicMock:
        if "UPDATE beds SET clean_state = 'DIRTY'" in str(sql):
            return update_cursor
        return default_cursor

    mock_conn.execute.side_effect = _exec_side_effect

    mock_ctx = MagicMock()
    mock_ctx.__enter__.return_value = mock_conn
    mock_ctx.__exit__.return_value = False

    store = HostelClusterStore(pg_dsn="postgresql://stub-tx", duck_path=":memory:")
    with patch("hostel_ops.storage.psycopg.connect", return_value=mock_ctx):
        with pytest.raises(ValueError, match="no longer CLEAN"):
            store.commit_verified_checkin(_sample_event())

    mock_tx.__exit__.assert_called_once()
    exc_type, exc_val, _tb = mock_tx.__exit__.call_args.args
    assert exc_type is ValueError
    assert isinstance(exc_val, ValueError)


def test_commit_verified_checkin_acquires_bed_for_update_lock_first() -> None:
    executed_sql: list[tuple[str, object]] = []
    mock_conn = MagicMock()
    mock_tx = MagicMock()
    mock_tx.__enter__.return_value = None
    mock_tx.__exit__.return_value = False
    mock_conn.transaction.return_value = mock_tx

    cursor = MagicMock()
    cursor.rowcount = 1

    def _record_exec(sql: str, params: object = None) -> MagicMock:
        executed_sql.append((str(sql), params))
        return cursor

    mock_conn.execute.side_effect = _record_exec

    mock_ctx = MagicMock()
    mock_ctx.__enter__.return_value = mock_conn
    mock_ctx.__exit__.return_value = False

    event = _sample_event()
    store = HostelClusterStore(pg_dsn="postgresql://stub-lock", duck_path=":memory:")
    with patch("hostel_ops.storage.psycopg.connect", return_value=mock_ctx):
        store.commit_verified_checkin(event)

    assert len(executed_sql) >= 3
    first_sql, first_params = executed_sql[0]
    assert "SELECT clean_state FROM beds WHERE bed_id = %s FOR UPDATE" in first_sql
    assert first_params == (event.bed_id,)
    assert "INSERT INTO bookings" in executed_sql[1][0]
    assert "UPDATE beds SET clean_state = 'DIRTY'" in executed_sql[-1][0]


@pytest.mark.parametrize(
    ("debit", "credit", "expected_msg"),
    [
        (9000, -8500, "Triple-entry imbalance"),
        (0, 0, "Zero-volume ledger entry"),
    ],
)
def test_commit_verified_checkin_rejects_invalid_ledger_before_db_write(
    debit: int, credit: int, expected_msg: str
) -> None:
    store = HostelClusterStore(pg_dsn="postgresql://stub-guard", duck_path=":memory:")
    with patch("hostel_ops.storage.psycopg.connect") as mock_pg:
        with pytest.raises(ValueError, match=expected_msg):
            store.commit_verified_checkin(_sample_event(debit=debit, credit=credit))
    mock_pg.assert_not_called()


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
