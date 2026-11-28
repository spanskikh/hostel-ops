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
