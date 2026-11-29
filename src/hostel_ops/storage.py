from __future__ import annotations

import os
import threading
from pathlib import Path

import duckdb
import psycopg

from hostel_ops.contracts import CheckInEventProposal, ExistingBooking, RoomCleanState

DEFAULT_DSN = os.getenv(
    "POSTGRES_DSN", "postgresql://dev:dev@127.0.0.1:15432/hostel_ops"
)
DEFAULT_DUCKDB = os.getenv("AUDIT_DB_PATH", "data/hostel_analytics.duckdb")

_INIT_LOCK = threading.Lock()
_DUCK_LOCK = threading.Lock()
_INITIALIZED_SCHEMAS: set[tuple[str, str]] = set()


class HostelClusterStore:
    """Hybrid persistence store: PostgreSQL OLTP + DuckDB audit log."""

    def __init__(
        self,
        pg_dsn: str | None = None,
        duck_path: str | Path | None = None,
    ) -> None:
        self._pg_dsn = (
            pg_dsn if pg_dsn is not None else os.getenv("POSTGRES_DSN", DEFAULT_DSN)
        )
        resolved_duck = (
            duck_path
            if duck_path is not None
            else os.getenv("AUDIT_DB_PATH", DEFAULT_DUCKDB)
        )
        self._duck_path = str(resolved_duck)
        if self._duck_path != ":memory:":
            Path(self._duck_path).parent.mkdir(parents=True, exist_ok=True)

    @classmethod
    def reset_schema_cache(cls) -> None:
        """Clear process-level schema initialization cache (primarily for tests)."""
        with _INIT_LOCK:
            _INITIALIZED_SCHEMAS.clear()

    def init_schemas(self, *, force: bool = False) -> None:
        """Idempotently initialize PostgreSQL and DuckDB schemas once per process."""
        cache_key = (self._pg_dsn, self._duck_path)
        with _INIT_LOCK:
            if not force and cache_key in _INITIALIZED_SCHEMAS:
                return
            self._apply_schemas()
            _INITIALIZED_SCHEMAS.add(cache_key)

    def _apply_schemas(self) -> None:
        with psycopg.connect(self._pg_dsn, autocommit=True) as conn:
            conn.execute("CREATE EXTENSION IF NOT EXISTS btree_gist;")
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS beds (
                    bed_id VARCHAR(32) PRIMARY KEY,
                    room_code VARCHAR(16) NOT NULL,
                    clean_state VARCHAR(16) NOT NULL,
                    CONSTRAINT beds_clean_state_chk
                        CHECK (clean_state IN ('CLEAN', 'DIRTY', 'MAINTENANCE'))
                );
                """
            )
            conn.execute(
                """
                DO $$
                BEGIN
                    IF NOT EXISTS (
                        SELECT 1 FROM pg_constraint WHERE conname = 'beds_clean_state_chk'
                    ) THEN
                        ALTER TABLE beds
                        ADD CONSTRAINT beds_clean_state_chk
                        CHECK (clean_state IN ('CLEAN', 'DIRTY', 'MAINTENANCE'));
                    END IF;
                END
                $$;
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
                    booking_id VARCHAR(64) NOT NULL
                        CONSTRAINT triple_ledger_booking_id_fkey
                        REFERENCES bookings(booking_id),
                    account VARCHAR(32) NOT NULL,
                    amount_cents INTEGER NOT NULL,
                    memo VARCHAR(128) NOT NULL,
                    created_at TIMESTAMPTZ DEFAULT now()
                );
                """
            )
            conn.execute(
                """
                DO $$
                BEGIN
                    IF NOT EXISTS (
                        SELECT 1 FROM pg_constraint
                        WHERE conname = 'triple_ledger_booking_id_fkey'
                    ) THEN
                        ALTER TABLE triple_ledger
                        ADD CONSTRAINT triple_ledger_booking_id_fkey
                        FOREIGN KEY (booking_id) REFERENCES bookings(booking_id);
                    END IF;
                END
                $$;
                """
            )

        with _DUCK_LOCK:
            duck = duckdb.connect(self._duck_path)
            try:
                self._ensure_duckdb_schema(duck)
            finally:
                duck.close()

    def _ensure_duckdb_schema(self, duck: duckdb.DuckDBPyConnection) -> None:
        duck.execute("SET memory_limit='512MB'; SET threads=2;")
        duck.execute(
            """
            CREATE TABLE IF NOT EXISTS event_audit_log (
                ts TIMESTAMP DEFAULT current_timestamp,
                event_id VARCHAR NOT NULL,
                bed_id VARCHAR NOT NULL,
                status VARCHAR NOT NULL,
                volume_cents INTEGER NOT NULL,
                violations_count INTEGER NOT NULL,
                details VARCHAR DEFAULT ''
            );
            """
        )
        duck.execute(
            "ALTER TABLE event_audit_log "
            "ADD COLUMN IF NOT EXISTS details VARCHAR DEFAULT '';"
        )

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
        balance = sum(leg.amount_cents for leg in event.ledger_legs)
        if balance != 0:
            raise ValueError(f"Triple-entry imbalance: sum(amount_cents)={balance} != 0")
        positive_volume = sum(max(0, leg.amount_cents) for leg in event.ledger_legs)
        if positive_volume <= 0:
            raise ValueError("Zero-volume ledger entry is forbidden")

        with psycopg.connect(self._pg_dsn) as conn:
            with conn.transaction():
                conn.execute(
                    "SELECT clean_state FROM beds WHERE bed_id = %s FOR UPDATE;",
                    (event.bed_id,),
                )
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

    def log_audit(
        self,
        event_id: str,
        bed_id: str,
        status: str,
        volume: int,
        v_cnt: int,
        details: str = "",
    ) -> None:
        with _DUCK_LOCK:
            duck = duckdb.connect(self._duck_path)
            try:
                self._ensure_duckdb_schema(duck)
                duck.execute(
                    "INSERT INTO event_audit_log "
                    "(ts, event_id, bed_id, status, volume_cents, "
                    "violations_count, details) "
                    "VALUES (current_timestamp, ?, ?, ?, ?, ?, ?);",
                    [event_id, bed_id, status, volume, v_cnt, details],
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
                    raise ValueError(
                        f"Bed '{bed_id}' is in MAINTENANCE and cannot be marked CLEAN"
                    )
                conn.execute(
                    "UPDATE beds SET clean_state = 'CLEAN' WHERE bed_id = %s;",
                    (bed_id,),
                )
        return "CLEAN"
