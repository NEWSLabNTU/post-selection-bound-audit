#!/usr/bin/env python3
"""Read-only canonical ledger summary used around the v1.5 rehearsal."""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
from pathlib import Path


def canonical(value: object) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--database", type=Path, required=True)
    parser.add_argument("--token", required=True)
    args = parser.parse_args()
    db = args.database.resolve()
    connection = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA query_only=ON")
    integrity = connection.execute("PRAGMA integrity_check").fetchone()[0]
    tables = [
        row[0]
        for row in connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
        )
    ]
    records = {}
    for table in tables:
        records[table] = [
            dict(row) for row in connection.execute(f'SELECT * FROM "{table}" ORDER BY rowid')
        ]
    connection.close()
    target_rows = [row for row in records.get("reservations", []) if row.get("token") == args.token]
    target_events = [row for row in records.get("events", []) if row.get("token") == args.token]
    output = {
        "schema": "task-d-ledger-business-hash-check-v0.1",
        "database": str(db),
        "integrity_check": integrity,
        "record_counts": {name: len(rows) for name, rows in records.items()},
        "table_sha256": {
            name: hashlib.sha256(canonical(rows)).hexdigest() for name, rows in records.items()
        },
        "business_records_sha256": hashlib.sha256(canonical(records)).hexdigest(),
        "target_reservations": target_rows,
        "target_events": target_events,
    }
    print(json.dumps(output, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
