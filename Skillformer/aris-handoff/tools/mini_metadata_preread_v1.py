"""Read-only metadata pre-read for the MINI_ENGINEERING smoke request.

For one named nuPlan-mini DB it records identity metadata (size, mtime, inode,
hard-link count, realpath), reads only log.logfile and log.map_version
(mode=ro&immutable=1), then records the SHA-256 of the maps metadata JSON and
the identity metadata of the one GPKG that metadata names for that location.
It reads no lidar, pose, agent, traffic-light or future table, and writes one
JSON report to a new path. It refuses symlinks, non-normalized paths and DBs
with more than one hard link.
"""
import hashlib
import json
import os
import sqlite3
import sys
from pathlib import Path


def identity(path):
    info = os.stat(path, follow_symlinks=False)
    return {"path": str(path), "realpath": os.path.realpath(path), "size_bytes": info.st_size,
            "mtime_ns": info.st_mtime_ns, "st_dev": info.st_dev, "st_ino": info.st_ino, "st_nlink": info.st_nlink}


def fail(message):
    print(message, file=sys.stderr)
    raise SystemExit(2)


def main(db_path, maps_root, output):
    db, maps_root, output = Path(db_path), Path(maps_root), Path(output)
    if output.exists() or not output.parent.is_dir():
        fail("output must be a new file in an existing directory")
    if not db.is_absolute() or db.suffix != ".db" or os.path.normpath(db_path) != db_path:
        fail("DB must be a normalized absolute .db path")
    if db.is_symlink() or not db.is_file():
        fail("DB must be a regular file, not a symlink")
    before = identity(db)
    if before["st_nlink"] != 1:
        fail("DB has more than one hard link")
    connection = sqlite3.connect(db.as_uri() + "?mode=ro&immutable=1", uri=True)
    try:
        logs = connection.execute("SELECT logfile, map_version FROM log LIMIT 2").fetchall()
    finally:
        connection.close()
    if len(logs) != 1 or identity(db) != before:
        fail("DB must hold exactly one log and stay unchanged")
    logfile, location = logs[0]
    metadata_path = maps_root / "nuplan-maps-v1.0.json"
    raw = metadata_path.read_bytes()
    version = json.loads(raw)[location]["version"]
    gpkg = maps_root / location / version / "map.gpkg"
    report = {"schema": "skillformer_mini_metadata_preread_v1", "db": before, "logfile": logfile,
              "map_location": location, "map_version": version,
              "map_metadata": dict(identity(metadata_path), sha256=hashlib.sha256(raw).hexdigest()),
              "map_gpkg": identity(gpkg), "tables_read": ["log.logfile", "log.map_version"]}
    with open(output, "x", encoding="utf-8") as handle:
        handle.write(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        fail("usage: mini_metadata_preread_v1.py DB_PATH MAPS_ROOT OUTPUT_JSON")
    main(*sys.argv[1:4])
