"""Read-only metadata pre-read for the MINI_ENGINEERING smoke request (v2).

For one named nuPlan-mini DB it reads only log.logfile and log.map_version
(mode=ro&immutable=1, enforced by an SQLite authorizer), then hashes the maps
metadata JSON and records the identity of the one GPKG it names for that
location. The report uses the mini request's field shape. It refuses relative,
non-normalized or symlinked paths, non-regular files, files with more than one
hard link, SQLite sidecar files (-journal/-wal/-shm), unknown locations,
malformed versions and an existing output. It writes one new JSON file and
nothing else; any unexpected condition exits 2 without output.

v2 (review 059): map-side path validation, sidecar refusal, column authorizer,
request-shaped report, output serialized before it is created.
"""
import hashlib
import json
import os
import re
import sqlite3
import stat
import sys
from datetime import datetime, timezone
from pathlib import Path

LOCATIONS = frozenset({"us-nv-las-vegas-strip", "us-ma-boston", "us-pa-pittsburgh-hazelwood", "sg-one-north"})
VERSION = re.compile(r"[0-9]+(\.[0-9]+)+")
ALLOWED_COLUMNS = frozenset({("log", "logfile"), ("log", "map_version")})
SIDECARS = ("-journal", "-wal", "-shm")
MAP_DATASET_VERSION = "nuplan-maps-v1.0"


class Refused(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def canonical_path(path, what):
    require(isinstance(path, str) and os.path.isabs(path) and os.path.normpath(path) == path
            and os.path.realpath(path) == path, what + " must be an absolute, normalized, symlink-free path")


def regular_identity(path, what):
    canonical_path(path, what)
    info = os.lstat(path)
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, what + " must be a regular file with one hard link")
    return {"path": path, "size_bytes": info.st_size, "mtime_ns": info.st_mtime_ns,
            "st_dev": info.st_dev, "st_ino": info.st_ino, "st_nlink": info.st_nlink}


def no_sidecars(db_path):
    for suffix in SIDECARS:
        require(not os.path.lexists(db_path + suffix), "DB has an SQLite sidecar file " + suffix)


def authorizer(action, arg1, arg2, dbname, source):
    if action == sqlite3.SQLITE_SELECT:
        return sqlite3.SQLITE_OK
    if action == sqlite3.SQLITE_READ and (arg1, arg2) in ALLOWED_COLUMNS and dbname == "main" and source is None:
        return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


def read_log(db_path):
    connection = sqlite3.connect(Path(db_path).as_uri() + "?mode=ro&immutable=1", uri=True)
    try:
        connection.set_authorizer(authorizer)
        return connection.execute("SELECT logfile, map_version FROM log LIMIT 2").fetchall()
    finally:
        connection.close()


def read_json_nofollow(path):
    descriptor = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
    try:
        before = os.fstat(descriptor)
        chunks = []
        while True:
            chunk = os.read(descriptor, 1 << 20)
            if not chunk:
                break
            chunks.append(chunk)
        after = os.fstat(descriptor)
    finally:
        os.close(descriptor)
    require((before.st_size, before.st_mtime_ns, before.st_ino) == (after.st_size, after.st_mtime_ns, after.st_ino),
            "maps metadata changed while it was read")
    return b"".join(chunks)


def preread(db_path, maps_root, output):
    canonical_path(output, "output")
    require(output.endswith(".json") and not os.path.lexists(output), "output must be a new .json file")
    canonical_path(os.path.dirname(output), "output directory")
    require(db_path.endswith(".db"), "DB must be a .db file")
    db = regular_identity(db_path, "DB")
    no_sidecars(db_path)
    logs = read_log(db_path)
    no_sidecars(db_path)
    require(regular_identity(db_path, "DB") == db, "DB changed while it was read")
    require(len(logs) == 1, "DB must hold exactly one log")
    logfile, location = logs[0]
    require(isinstance(logfile, str) and isinstance(location, str) and location in LOCATIONS,
            "log.logfile/log.map_version must be strings naming a known nuPlan location")
    canonical_path(maps_root, "maps root")
    metadata_path = os.path.join(maps_root, MAP_DATASET_VERSION + ".json")
    metadata_identity = regular_identity(metadata_path, "maps metadata")
    raw = read_json_nofollow(metadata_path)
    require(regular_identity(metadata_path, "maps metadata") == metadata_identity, "maps metadata changed")
    version = json.loads(raw)[location]["version"]
    require(isinstance(version, str) and VERSION.fullmatch(version), "map version is malformed")
    gpkg_path = os.path.join(maps_root, location, version, "map.gpkg")
    require(gpkg_path.startswith(maps_root + os.sep), "GPKG must lie under the maps root")
    gpkg = regular_identity(gpkg_path, "GPKG")
    with open(os.path.abspath(sys.argv[0]), "rb") as handle:
        script_sha = hashlib.sha256(handle.read()).hexdigest()
    report = {"schema": "skillformer_mini_metadata_preread_v2", "logfile": logfile,
              "db": {"path": db_path, "size_bytes": db["size_bytes"], "mtime_ns": db["mtime_ns"], "map_name": location},
              "map_files": {location: {"path": gpkg_path, "size_bytes": gpkg["size_bytes"],
                                       "mtime_ns": gpkg["mtime_ns"], "version": version}},
              "map_metadata": {"path": metadata_path, "sha256": hashlib.sha256(raw).hexdigest()},
              "map_dataset_version": MAP_DATASET_VERSION,
              "file_identity": {"db": db, "map_metadata": metadata_identity, "gpkg": gpkg},
              "tables_read": ["log.logfile", "log.map_version"], "sqlite_version": sqlite3.sqlite_version,
              "python": sys.version.split()[0], "script_sha256": script_sha,
              "recorded_at_utc": datetime.now(timezone.utc).isoformat()}
    text = json.dumps(report, indent=2) + "\n"
    with open(output, "x", encoding="utf-8") as handle:
        handle.write(text)
    return report


def main(argv):
    if len(argv) != 3:
        print("usage: mini_metadata_preread_v2.py DB_PATH MAPS_ROOT OUTPUT_JSON", file=sys.stderr)
        return 2
    try:
        report = preread(*argv)
    except Exception as exc:  # Fail closed on anything unexpected; no output is created before the final write.
        print(type(exc).__name__ + ": " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
