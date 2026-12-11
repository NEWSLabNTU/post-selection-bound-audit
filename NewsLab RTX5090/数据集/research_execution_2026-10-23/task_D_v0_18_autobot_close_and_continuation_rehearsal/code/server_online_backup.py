#!/usr/bin/env python3
"""Create a consistent SQLite online backup; never raw-copy the live database."""

from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import time
from pathlib import Path


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--destination", type=Path, required=True)
    args = parser.parse_args()
    if args.destination.exists():
        raise RuntimeError("destination already exists")
    args.destination.parent.mkdir(parents=True, exist_ok=False)
    source_uri = f"file:{args.source}?mode=ro"
    with sqlite3.connect(source_uri, uri=True) as source, sqlite3.connect(args.destination) as destination:
        source.backup(destination)
        integrity = destination.execute("PRAGMA integrity_check").fetchall()
    result = {
        "schema": "task-d-v0.18-sqlite-online-backup-v0.1",
        "created_at_epoch": time.time(),
        "source": str(args.source),
        "destination": str(args.destination),
        "method": "sqlite3.Connection.backup from mode=ro source connection",
        "destination_sha256": sha256(args.destination),
        "destination_bytes": args.destination.stat().st_size,
        "integrity_check": integrity,
        "pass": integrity == [("ok",)],
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
