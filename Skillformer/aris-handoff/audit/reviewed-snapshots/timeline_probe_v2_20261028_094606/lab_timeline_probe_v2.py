#!/usr/bin/env python3
"""Bounded timestamp-and-log-metadata timeline probe for registered nuPlan DBs.

Designed to be streamed to ``python3 -I -S -B -`` only after explicit user
approval.  It reads five hash-pinned registration CSVs, derives the registered
SkillFormer candidate pools, and for each selected recording opens its
registered DB shards read-only and immutable.  A column-level SQLite
authorizer allows only ``lidar_pc.timestamp`` and six ``log`` metadata
columns; positions, poses, boxes, tokens, futures and labels are never read.
It never writes a file, never lists a directory and never imports nuPlan or
project code.  It prints one JSON document to stdout.

Version 2 differs from v1 only in (a) the user-approved location rule
(2026-10-28: log.location may be the city label or that city's nuPlan map
name), (b) deterministic batches of the full stage, so that each approved
server run stays short, (c) the output records its timeout and throttle, and
(d) its schema id and tighter full-stage caps.  The read path is unchanged.
"""

from __future__ import annotations

import argparse
import bisect
import csv
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import signal
import sqlite3
import stat
import sys
import time
from typing import Any, Callable, Iterable, Mapping, Sequence
from urllib.parse import quote


CONTRACT_ID = "SF-OBS-BOUNDARY-20261026-v1"
PROBE_ID = "skillformer_nuplan_timeline_probe_v2"
EXTRACTION_ROOT = Path(
    "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2"
)
REGISTRATION_SPLITS = Path(
    "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/"
    "nuplan_v1.1_split_v2_manifest/runs/"
    "20261021T205755+0800_44b62882/inputs/split_registration_v2/splits"
)
REGISTRATION_SHA256 = {
    "train_development_full_db_extraction_allowlist.csv":
        "88f62b030f7063cd8e61f05fe3235ac1eb98198f6a82f3596d1968d602945db6",
    "train_pool_v2_recordings.csv":
        "ce7d2a1fb5bc6c0a4f7a74d00ef5b7517b9f21d29268b4a678edc533c30f387b",
    "development_v2_full_recordings.csv":
        "8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df",
    "confirmation_recordings.csv":
        "e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494",
    "sealed20_recordings.csv":
        "39073622e59573db4c66c2eb2d596f9a5611c7f96e5ed4d354f97bb4ebd0d838",
}
# The 117 known B-excluded parent recordings (100 all-role + 17 engineering
# pilot) from preflight/history_exposure.json; vehicle-days containing any of
# them leave the train-side reservoir (preregistration B2).
KNOWN_B_EXCLUSIONS = (
    "2021.05.12.22.28.35_veh-35",
    "2021.05.12.23.36.44_veh-35",
    "2021.06.07.11.59.52_veh-35",
    "2021.06.07.12.42.11_veh-38",
    "2021.06.07.13.42.27_veh-47",
    "2021.06.07.17.46.49_veh-35",
    "2021.06.07.17.48.02_veh-38",
    "2021.06.07.17.49.04_veh-47",
    "2021.06.07.18.29.03_veh-16",
    "2021.06.07.19.29.59_veh-38",
    "2021.06.07.19.43.00_veh-35",
    "2021.06.07.19.51.52_veh-47",
    "2021.06.08.12.00.19_veh-35",
    "2021.06.08.12.10.22_veh-38",
    "2021.06.08.12.11.33_veh-16",
    "2021.06.08.13.14.49_veh-47",
    "2021.06.08.13.23.30_veh-16",
    "2021.06.08.14.35.24_veh-26",
    "2021.06.08.14.36.49_veh-38",
    "2021.06.08.14.57.07_veh-47",
    "2021.06.08.17.25.03_veh-35",
    "2021.06.08.17.29.54_veh-16",
    "2021.06.08.17.36.50_veh-26",
    "2021.06.08.18.18.30_veh-38",
    "2021.06.08.18.19.18_veh-47",
    "2021.06.08.18.59.48_veh-12",
    "2021.06.08.19.16.23_veh-26",
    "2021.06.09.11.54.15_veh-12",
    "2021.06.09.14.03.17_veh-12",
    "2021.06.09.14.58.55_veh-35",
    "2021.06.14.19.22.11_veh-38",
    "2021.06.23.16.54.19_veh-35",
    "2021.06.28.15.02.02_veh-38",
    "2021.06.28.16.29.11_veh-38",
    "2021.07.24.00.36.59_veh-47",
    "2021.07.24.00.58.02_veh-12",
    "2021.07.24.03.01.39_veh-47",
    "2021.07.24.16.07.03_veh-35",
    "2021.07.24.16.41.10_veh-12",
    "2021.07.24.16.48.51_veh-17",
    "2021.07.24.16.51.13_veh-26",
    "2021.07.24.18.06.35_veh-35",
    "2021.07.24.19.24.15_veh-26",
    "2021.07.24.20.02.23_veh-47",
    "2021.07.24.20.37.45_veh-17",
    "2021.07.24.20.58.00_veh-35",
    "2021.07.24.22.45.30_veh-26",
    "2021.07.24.22.52.16_veh-35",
    "2021.07.24.22.53.21_veh-47",
    "2021.07.24.22.58.17_veh-37",
    "2021.07.24.23.59.52_veh-12",
    "2021.08.09.18.37.41_veh-28",
    "2021.08.17.16.57.11_veh-08",
    "2021.08.17.18.54.02_veh-45",
    "2021.08.24.12.39.05_veh-42",
    "2021.08.24.12.40.19_veh-45",
    "2021.08.24.13.20.17_veh-08",
    "2021.08.24.14.25.28_veh-42",
    "2021.08.24.15.09.18_veh-45",
    "2021.08.24.17.01.06_veh-45",
    "2021.08.24.17.34.27_veh-45",
    "2021.08.24.17.37.11_veh-08",
    "2021.08.24.17.45.37_veh-42",
    "2021.08.24.18.07.48_veh-45",
    "2021.08.24.18.30.46_veh-08",
    "2021.08.24.18.56.54_veh-45",
    "2021.08.24.19.26.32_veh-08",
    "2021.08.24.19.30.33_veh-45",
    "2021.08.30.14.54.34_veh-40",
    "2021.08.31.11.47.30_veh-40",
    "2021.08.31.12.21.30_veh-40",
    "2021.08.31.12.54.56_veh-40",
    "2021.08.31.14.01.15_veh-40",
    "2021.08.31.14.40.58_veh-40",
    "2021.08.31.16.37.21_veh-40",
    "2021.08.31.17.42.52_veh-40",
    "2021.09.13.13.03.21_veh-28",
    "2021.09.13.13.21.28_veh-39",
    "2021.09.13.13.38.29_veh-28",
    "2021.09.13.14.00.42_veh-39",
    "2021.09.13.14.16.34_veh-28",
    "2021.09.13.14.55.48_veh-28",
    "2021.09.13.17.14.37_veh-28",
    "2021.09.13.17.46.46_veh-28",
    "2021.09.13.18.55.39_veh-28",
    "2021.09.13.19.12.44_veh-39",
    "2021.09.13.19.54.33_veh-39",
    "2021.09.14.15.03.51_veh-45",
    "2021.09.14.16.46.51_veh-45",
    "2021.09.14.17.35.14_veh-45",
    "2021.09.14.18.43.41_veh-45",
    "2021.09.14.20.42.30_veh-45",
    "2021.09.16.15.12.03_veh-42",
    "2021.09.23.01.37.15_veh-53",
    "2021.09.23.01.44.00_veh-49",
    "2021.09.23.01.59.54_veh-51",
    "2021.09.23.02.58.49_veh-53",
    "2021.09.23.03.06.36_veh-49",
    "2021.09.23.03.29.13_veh-51",
    "2021.09.23.03.33.49_veh-53",
    "2021.09.23.04.02.57_veh-51",
    "2021.09.23.05.28.59_veh-53",
    "2021.09.23.06.04.24_veh-53",
    "2021.09.23.06.06.47_veh-51",
    "2021.09.23.06.10.51_veh-50",
    "2021.09.23.06.45.26_veh-50",
    "2021.09.23.06.47.56_veh-53",
    "2021.09.23.07.22.32_veh-53",
    "2021.09.23.07.55.03_veh-51",
    "2021.09.23.08.19.28_veh-53",
    "2021.09.23.08.31.59_veh-51",
    "2021.10.01.19.16.42_veh-28",
    "2021.10.05.04.03.05_veh-50",
    "2021.10.05.06.24.06_veh-50",
    "2021.10.05.06.57.40_veh-50",
    "2021.10.05.07.49.39_veh-52",
    "2021.10.06.07.26.10_veh-52",
)
KNOWN_B_EXCLUSIONS_SHA256 = "105bed04aae6d984131d2f64c64b73a2bc2c14f17a8ba941516db1ea8a9fc936"
EXPECTED_POOLS = {"reservoir": (356, 94), "v0": (133, 36)}
CITIES = ("boston", "las_vegas", "pittsburgh", "singapore")
# nuPlan map names per registered city label.  nuPlan stores the map name in
# log.map_version (nuplan-devkit NuPlanDB.map_name).  The stage A pilot
# (2026-10-28) observed log.location as the city label for las_vegas but as the
# map name for boston, pittsburgh and singapore; both forms are accepted.
CITY_MAPS = {
    "boston": ("us-ma-boston",),
    "las_vegas": ("us-nv-las-vegas-strip",),
    "pittsburgh": ("us-pa-pittsburgh-hazelwood",),
    "singapore": ("sg-one-north",),
}
QUARANTINED_ARCHIVE = "test"
ROLE_FIELDS = ("split", "vehicle_day", "recording_id", "archive", "city")

# Preregistration B5/B6: 2 s history, 3 s future, anchors every 5 s from the
# first time with complete history; a window is valid only inside one
# continuous frame segment whose consecutive gaps are at most 0.15 s.
HISTORY_US = 2_000_000
FUTURE_US = 3_000_000
STRIDE_US = 5_000_000
MAX_GAP_US = 150_000

LOG_COLUMNS = ("vehicle_name", "date", "timestamp", "logfile", "location", "map_version")
READ_TABLES = ("lidar_pc", "log")
AUTHORIZED_READS = frozenset(
    {("lidar_pc", "timestamp")} | {("log", column) for column in LOG_COLUMNS}
)
SCHEMA_READS = frozenset({("sqlite_master", "type"), ("sqlite_master", "name"), ("sqlite_master", "sql"),
                          ("sqlite_schema", "type"), ("sqlite_schema", "name"), ("sqlite_schema", "sql")})
STAGES = {
    "pilot": {"recordings_per_city": 1, "max_batches": 1, "max_timeout_seconds": 300, "max_read_mib": 2048, "max_output_bytes": 4 * 1024 * 1024},
    "full": {"recordings_per_city": None, "max_batches": 16, "max_timeout_seconds": 1800, "max_read_mib": 16384, "max_output_bytes": 16 * 1024 * 1024},
}
BATCH_RULE = "stage selection sorted by recording_id; batch K of N takes positions K-1, K-1+N, K-1+2N, ..."
BATCH_SPEC = re.compile(r"(?P<index>[1-9][0-9]?)/(?P<count>[1-9][0-9]?)")
MAX_REGISTRATION_BYTES = 8 * 1024 * 1024
MAX_REGISTRATION_ROWS = 10000
MAX_FRAMES_PER_DB = 400_000
MAX_LOG_ROWS = 4
FETCH_CHUNK = 65536
SQLITE_PROGRESS_OPCODES = 1000
DB_NAME = re.compile(r"^(?P<recording>.+)_\d{5}_\d{5}\.db$")


class ProbeError(RuntimeError):
    """Fail-closed integrity or safety error; aborts the whole run."""


def _alarm_handler(_signum: int, _frame: Any) -> None:
    raise TimeoutError("timeline probe exceeded its internal timeout")


def _sha256_lines(values: Iterable[str]) -> str:
    return hashlib.sha256("\n".join(sorted(values)).encode("utf-8")).hexdigest()


def check_exclusion_constant(values: Sequence[str] = KNOWN_B_EXCLUSIONS, expected: str = KNOWN_B_EXCLUSIONS_SHA256) -> None:
    if len(set(values)) != len(values) or _sha256_lines(values) != expected:
        raise ProbeError("embedded B-exclusion list does not match its pinned hash")


def _reject_symlink_chain(path: Path) -> None:
    current = Path(path.anchor)
    for component in path.parts[1:]:
        current /= component
        if current.is_symlink():
            raise ProbeError(f"symlink path component is forbidden: {current}")


def read_registration(directory: Path, name: str, expected_sha256: str) -> list[dict[str, str]]:
    """Read one CSV once, bound its size, verify its pinned hash, then parse."""
    path = directory / name
    _reject_symlink_chain(path)
    metadata = os.lstat(path)
    if not stat.S_ISREG(metadata.st_mode) or not 0 < metadata.st_size <= MAX_REGISTRATION_BYTES:
        raise ProbeError(f"registration input is not a bounded regular file: {name}")
    with path.open("rb") as stream:
        content = stream.read(MAX_REGISTRATION_BYTES + 1)
    if len(content) > MAX_REGISTRATION_BYTES:
        raise ProbeError(f"registration input exceeds its byte bound: {name}")
    if hashlib.sha256(content).hexdigest() != expected_sha256:
        raise ProbeError(f"registration hash mismatch: {name}")
    try:
        decoded = content.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ProbeError(f"registration input is not UTF-8: {name}") from exc
    rows: list[dict[str, str]] = []
    with io.StringIO(decoded, newline="") as stream:
        for index, row in enumerate(csv.DictReader(stream), start=1):
            if index > MAX_REGISTRATION_ROWS:
                raise ProbeError(f"registration row count exceeds bound: {name}")
            rows.append(row)
    return rows


def _role_rows(rows: list[dict[str, str]], name: str) -> dict[str, dict[str, str]]:
    table: dict[str, dict[str, str]] = {}
    for row in rows:
        if any(not row.get(field) for field in ROLE_FIELDS):
            raise ProbeError(f"{name} row lacks a registered identity field")
        recording = row["recording_id"]
        if recording in table:
            raise ProbeError(f"{name} repeats recording {recording}")
        table[recording] = {field: row[field] for field in ROLE_FIELDS}
    return table


def build_pools(
    registration: Mapping[str, list[dict[str, str]]],
    *,
    exclusions: Sequence[str],
    expected_pools: Mapping[str, tuple[int, int]],
) -> dict[str, Any]:
    """Derive the reservoir (B2/B3) and V0 (B1) pools from registered fields only."""
    train = _role_rows(registration["train_pool_v2_recordings.csv"], "train_pool_v2")
    development = _role_rows(registration["development_v2_full_recordings.csv"], "development_v2_full")
    forbidden = {
        row.get("recording_id", "")
        for name in ("confirmation_recordings.csv", "sealed20_recordings.csv")
        for row in registration[name]
    }
    if set(train) & set(development):
        raise ProbeError("train and development pools overlap")
    if (set(train) | set(development)) & forbidden:
        raise ProbeError("a candidate recording is registered as confirmation or sealed20")
    missing = sorted(set(exclusions) - set(train))
    if missing:
        raise ProbeError(f"known B exclusions are not train_pool_v2 members: {missing[:3]}")
    excluded_days = {train[recording]["vehicle_day"] for recording in exclusions}
    pools = {
        "reservoir": sorted(
            (row for row in train.values() if row["vehicle_day"] not in excluded_days and row["archive"] != QUARANTINED_ARCHIVE),
            key=lambda row: row["recording_id"],
        ),
        "v0": sorted(
            (row for row in development.values() if row["archive"] != QUARANTINED_ARCHIVE),
            key=lambda row: row["recording_id"],
        ),
    }
    for name, rows in pools.items():
        observed = (len(rows), len({row["vehicle_day"] for row in rows}))
        if observed != tuple(expected_pools[name]):
            raise ProbeError(f"{name} pool {observed} differs from the registered capacity {tuple(expected_pools[name])}")
        if {row["city"] for row in rows} - set(CITIES):
            raise ProbeError(f"{name} pool contains an unexpected city label")
    return {"pools": pools, "excluded_vehicle_days": sorted(excluded_days)}


def map_shards(allow_rows: list[dict[str, str]], recordings: Iterable[str]) -> dict[str, list[tuple[str, int]]]:
    """Registered (relative path, size) shards for each recording; exact and complete.

    Every allowlist row (not only selected ones) must name a DB file that
    belongs to its registered recording, so no shard of a selected recording
    can hide under another recording_id.
    """
    wanted = set(recordings)
    shards: dict[str, list[tuple[str, int]]] = {recording: [] for recording in wanted}
    seen_paths: set[str] = set()
    for row in allow_rows:
        recording = row.get("recording_id", "")
        relative = row.get("member_path", "")
        match = DB_NAME.match(PurePosixPath(relative).name)
        if not recording or not match or match.group("recording") != recording:
            raise ProbeError(f"registered DB name does not belong to its recording: {relative}")
        if relative in seen_paths:
            raise ProbeError(f"registered DB path repeats: {relative}")
        seen_paths.add(relative)
        if recording not in wanted:
            continue
        try:
            size = int(row["uncompressed_db_bytes"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ProbeError(f"registered DB size is missing or invalid: {relative}") from exc
        if size <= 0:
            raise ProbeError(f"registered DB size is not positive: {relative}")
        shards[recording].append((relative, size))
    empty = sorted(recording for recording, items in shards.items() if not items)
    if empty:
        raise ProbeError(f"recordings without registered shards: {empty[:3]}")
    return {recording: sorted(items) for recording, items in shards.items()}


def parse_batch(spec: str, stage: str) -> tuple[int, int]:
    """'K/N' with 1 <= K <= N <= the stage's batch bound."""
    match = BATCH_SPEC.fullmatch(spec)
    if not match:
        raise ProbeError("--batch must be K/N")
    index, count = int(match.group("index")), int(match.group("count"))
    if not 1 <= index <= count <= STAGES[stage]["max_batches"]:
        raise ProbeError("--batch is outside the stage bound")
    return index, count


def select_recordings(pools: Mapping[str, list[dict[str, str]]], stage: str, batch: tuple[int, int] = (1, 1)) -> list[str]:
    """Pilot: per city the candidate with the smallest pinned hash key; full: everything, split by BATCH_RULE."""
    index, count = batch
    if not 1 <= index <= count <= STAGES[stage]["max_batches"]:
        raise ProbeError("batch is outside the stage bound")
    rows = [row for name in ("reservoir", "v0") for row in pools[name]]
    if STAGES[stage]["recordings_per_city"] is None:
        return sorted(row["recording_id"] for row in rows)[index - 1::count]

    def key(row: Mapping[str, str]) -> str:
        return hashlib.sha256(f"{CONTRACT_ID}|timeline-pilot-v1|{row['recording_id']}".encode("utf-8")).hexdigest()

    chosen = []
    for city in CITIES:
        candidates = sorted((row for row in rows if row["city"] == city), key=key)
        chosen.extend(row["recording_id"] for row in candidates[: STAGES[stage]["recordings_per_city"]])
    return sorted(chosen)


def validate_db_path(root: Path, relative: str, registered_size: int) -> Path:
    """Exact registered regular file under the root, no symlink in its chain."""
    pure = PurePosixPath(relative)
    if pure.is_absolute() or ".." in pure.parts or not relative:
        raise ProbeError(f"registered DB path is not a clean relative path: {relative}")
    candidate = root.joinpath(*pure.parts)
    _reject_symlink_chain(root)
    _reject_symlink_chain(candidate)
    resolved_root = root.resolve(strict=True)
    resolved = candidate.resolve(strict=True)
    try:
        resolved.relative_to(resolved_root)
    except ValueError as exc:
        raise ProbeError(f"DB path escapes the registered extraction root: {relative}") from exc
    metadata = os.lstat(resolved)
    if not stat.S_ISREG(metadata.st_mode):
        raise ProbeError(f"DB target is not a regular file: {relative}")
    if metadata.st_size != registered_size:
        raise ProbeError(f"DB size differs from its registration: {relative}")
    return resolved


def _authorizer(action: int, arg1: str | None, arg2: str | None, _database: str | None, _source: str | None) -> int:
    """Column-level allowlist: lidar_pc.timestamp and six log metadata columns."""
    if action == sqlite3.SQLITE_SELECT:
        return sqlite3.SQLITE_OK
    if action == sqlite3.SQLITE_READ and (arg1, arg2) in AUTHORIZED_READS:
        return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


def _schema_authorizer(action: int, arg1: str | None, arg2: str | None, _database: str | None, _source: str | None) -> int:
    """Allow only the bounded sqlite_schema lookup used by _require_ordinary_tables."""
    if action == sqlite3.SQLITE_SELECT:
        return sqlite3.SQLITE_OK
    if action == sqlite3.SQLITE_READ and (arg1, arg2) in SCHEMA_READS:
        return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


def _require_ordinary_tables(connection: sqlite3.Connection, name: str) -> None:
    """Both read tables must be ordinary tables, not views or virtual tables."""
    connection.set_authorizer(_schema_authorizer)
    try:
        rows = connection.execute(
            "SELECT type, name, sql FROM sqlite_master WHERE name IN ('lidar_pc', 'log') LIMIT 3"
        ).fetchall()
    finally:
        connection.set_authorizer(None)
    found = {}
    for object_type, object_name, sql in rows:
        normalized = " ".join(str(sql or "").upper().split())
        if object_type != "table" or not normalized.startswith("CREATE TABLE "):
            raise ProbeError(f"{object_name} is not an ordinary table in {name}")
        found[object_name] = True
    if set(found) != set(READ_TABLES):
        raise ProbeError(f"lidar_pc and log must both exist exactly once in {name}")


def _reject_sidecars(path: Path) -> None:
    for suffix in ("-journal", "-wal", "-shm"):
        if Path(str(path) + suffix).exists():
            raise ProbeError(f"active or stale SQLite sidecar is forbidden: {path.name}{suffix}")


def _identity(metadata: os.stat_result) -> tuple[int, int, int, int, int]:
    return (metadata.st_dev, metadata.st_ino, metadata.st_size, metadata.st_mtime_ns, metadata.st_ctime_ns)


def read_db(path: Path, deadline: float) -> dict[str, Any]:
    """Read lidar_pc.timestamp and log metadata from one immutable read-only DB."""
    if time.monotonic() >= deadline:
        raise ProbeError("stage deadline reached before opening the next DB")
    _reject_sidecars(path)
    before = os.stat(path, follow_symlinks=False)
    uri = "file:" + quote(path.as_posix(), safe="/") + "?mode=ro&immutable=1"
    connection = sqlite3.connect(uri, uri=True, timeout=0, isolation_level=None)
    timestamps: list[int] = []
    try:
        if hasattr(connection, "enable_load_extension"):
            connection.enable_load_extension(False)
        connection.execute("PRAGMA query_only=ON")
        connection.execute("PRAGMA temp_store=MEMORY")
        connection.execute("PRAGMA trusted_schema=OFF")
        connection.set_progress_handler(lambda: 1 if time.monotonic() >= deadline else 0, SQLITE_PROGRESS_OPCODES)
        _require_ordinary_tables(connection, path.name)
        connection.set_authorizer(_authorizer)
        log_rows = connection.execute(f"SELECT {', '.join(LOG_COLUMNS)} FROM log").fetchmany(MAX_LOG_ROWS + 1)
        cursor = connection.execute("SELECT timestamp FROM lidar_pc")
        while True:
            chunk = cursor.fetchmany(FETCH_CHUNK)
            if not chunk:
                break
            for (value,) in chunk:
                if not isinstance(value, int) or isinstance(value, bool) or value < 0:
                    raise ProbeError(f"non-integer lidar_pc timestamp in {path.name}")
                timestamps.append(value)
            if len(timestamps) > MAX_FRAMES_PER_DB:
                raise ProbeError(f"lidar_pc frame count exceeds its bound in {path.name}")
            # The progress handler covers long statements; this covers chunk loops.
            if time.monotonic() >= deadline:
                raise ProbeError(f"stage deadline reached while reading {path.name}")
    finally:
        connection.close()
    after = os.stat(path, follow_symlinks=False)
    _reject_sidecars(path)
    if _identity(before) != _identity(after):
        raise ProbeError(f"DB identity or metadata changed during the probe: {path.name}")
    if len(log_rows) > MAX_LOG_ROWS:
        raise ProbeError(f"log row count exceeds its bound in {path.name}")
    return {
        "timestamps": timestamps,
        "log_rows": [
            {column: (value if isinstance(value, (int, float)) or value is None else str(value)[:256]) for column, value in zip(LOG_COLUMNS, row)}
            for row in log_rows
        ],
        "atime_changed": before.st_atime_ns != after.st_atime_ns,
    }


TIMELINE_RULE = {
    "history_us": HISTORY_US, "future_us": FUTURE_US, "stride_us": STRIDE_US, "max_gap_us": MAX_GAP_US,
    "origin": "first time with complete history = start of the first segment lasting at least history, plus history",
    "grid": "t_k = origin + k * stride while t_k + future <= last_frame",
    "valid": "[t_k - history, t_k + future] lies inside one segment whose consecutive frame gaps are <= max_gap",
    "anchor_identity": "(recording, t_k in microseconds); extraction snaps to the nearest frame, ties to the earlier one",
}


def anchor_grid(segments: Sequence[Sequence[int]], last_frame: int) -> dict[str, Any]:
    """Grid origin, grid size and valid k ranges from segment bounds (shared with the validator)."""
    origin = next((start + HISTORY_US for start, end in segments if end - start >= HISTORY_US), None)
    starts = [segment[0] for segment in segments]
    ranges: list[list[int]] = []
    grid_points = 0
    valid = 0
    if origin is not None:
        k = 0
        while origin + k * STRIDE_US + FUTURE_US <= last_frame:
            anchor = origin + k * STRIDE_US
            index = bisect.bisect_right(starts, anchor - HISTORY_US) - 1
            if index >= 0 and anchor + FUTURE_US <= segments[index][1]:
                valid += 1
                if ranges and ranges[-1][1] == k - 1:
                    ranges[-1][1] = k
                else:
                    ranges.append([k, k])
            grid_points += 1
            k += 1
    return {"origin_us": origin, "grid_points": grid_points, "valid_anchors": valid, "valid_k_ranges": ranges}


def timeline_windows(timestamps: Iterable[int]) -> dict[str, Any]:
    """Apply the registered B5 anchor rule to one merged recording timeline."""
    raw = list(timestamps)
    frames = sorted(set(raw))
    rule = dict(TIMELINE_RULE)
    if not frames:
        return {"status": "no_frames", "frames": 0, "rule": rule, "grid_points": 0, "valid_anchors": 0, "valid_k_ranges": []}
    segments = []
    start = previous = frames[0]
    gaps_over = 0
    max_gap = 0
    for value in frames[1:]:
        gap = value - previous
        max_gap = max(max_gap, gap)
        if gap > MAX_GAP_US:
            gaps_over += 1
            segments.append((start, previous))
            start = value
        previous = value
    segments.append((start, previous))
    first, last = frames[0], frames[-1]
    grid = anchor_grid(segments, last)
    return {
        "status": "ok",
        "rule": rule,
        "frames": len(frames),
        "duplicate_frames_removed": len(raw) - len(frames),
        "first_frame_us": first,
        "last_frame_us": last,
        "segments": len(segments),
        "segment_bounds": [[segment_start, segment_end] for segment_start, segment_end in segments],
        "gaps_over_limit": gaps_over,
        "max_gap_us": max_gap,
        "origin_us": grid["origin_us"],
        "grid_points": grid["grid_points"],
        "valid_anchors": grid["valid_anchors"],
        "invalid_anchors": grid["grid_points"] - grid["valid_anchors"],
        "valid_k_ranges": grid["valid_k_ranges"],
    }


def metadata_check(recording: str, registered_city: str, shard_reports: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Parent-identity checks from log metadata (shared with the validator).

    A parent is metadata-verified only if every shard has exactly one log row,
    every logfile is the recording ID or starts with it followed by '_', every
    log.location equals the registered city label or that city's nuPlan map
    name, every log.map_version (any '.gpkg' suffix removed) is that city's
    nuPlan map, and every vehicle number equals the recording's 'veh-NN'
    number as an integer.
    """
    logs = [shard["log"] for shard in shard_reports if shard["log"] is not None]
    logfiles = sorted({str(log["logfile"]) for log in logs})
    locations = sorted({str(log["location"]) for log in logs})
    map_names = sorted({str(log["map_version"]).replace(".gpkg", "") for log in logs})
    vehicles = sorted({str(log["vehicle_name"]) for log in logs})

    def vehicle_number(value: str) -> int | None:
        digits = re.sub(r"\D", "", value)
        return int(digits) if digits else None

    expected_vehicle = vehicle_number(recording.rsplit("_", 1)[-1])
    checks = {
        "every_shard_has_one_log_row": bool(shard_reports) and all(shard["log_rows"] == 1 for shard in shard_reports),
        "logfile_matches_recording": bool(logfiles) and all(value == recording or value.startswith(recording + "_") for value in logfiles),
        "location_matches_city": bool(locations) and all(
            value == registered_city or value in CITY_MAPS.get(registered_city, ()) for value in locations
        ),
        "map_matches_city": bool(map_names) and all(value in CITY_MAPS.get(registered_city, ()) for value in map_names),
        "vehicle_matches_recording": bool(vehicles) and expected_vehicle is not None and all(vehicle_number(value) == expected_vehicle for value in vehicles),
    }
    return {
        "logfiles": logfiles,
        "locations": locations,
        "map_names": map_names,
        "vehicle_names": vehicles,
        **checks,
        "metadata_verified": all(checks.values()),
    }


def read_io_counters() -> dict[str, int]:
    counters = {}
    with open("/proc/self/io", "r", encoding="ascii") as stream:
        for line in stream:
            key, _, value = line.partition(":")
            counters[key.strip()] = int(value.strip())
    return counters


def run(
    *,
    stage: str,
    root: Path,
    splits: Path,
    registration_sha256: Mapping[str, str],
    exclusions: Sequence[str],
    expected_pools: Mapping[str, tuple[int, int]],
    max_read_bytes: int,
    deadline: float,
    timeout_seconds: int,
    throttle_ms: int,
    batch: tuple[int, int] = (1, 1),
    io_reader: Callable[[], Mapping[str, int]] = read_io_counters,
) -> dict[str, Any]:
    """Execute one stage batch and return the JSON payload; aborts on any integrity error."""
    started = time.monotonic()
    io_start = io_reader()
    registration = {name: read_registration(splits, name, digest) for name, digest in registration_sha256.items()}
    derived = build_pools(registration, exclusions=exclusions, expected_pools=expected_pools)
    pools = derived["pools"]
    selected = select_recordings(pools, stage, batch)
    if not selected:
        raise ProbeError("the requested batch selects no recording")
    shards = map_shards(registration["train_development_full_db_extraction_allowlist.csv"], selected)
    pool_of = {row["recording_id"]: name for name, rows in pools.items() for row in rows}
    rows_by_id = {row["recording_id"]: row for rows in pools.values() for row in rows}
    recordings = []
    db_count = 0
    atime_changes = 0
    for recording in selected:
        timestamps: list[int] = []
        shard_reports = []
        for relative, size in shards[recording]:
            path = validate_db_path(root, relative, size)
            result = read_db(path, deadline)
            db_count += 1
            atime_changes += int(result["atime_changed"])
            timestamps.extend(result["timestamps"])
            logs = result["log_rows"]
            shard_reports.append({
                "member_path": relative,
                "size_bytes": size,
                "frames": len(result["timestamps"]),
                "log_rows": len(logs),
                "log": logs[0] if len(logs) == 1 else None,
            })
            read_bytes = io_reader()["read_bytes"] - io_start["read_bytes"]
            if read_bytes > max_read_bytes:
                raise ProbeError(f"disk read budget exceeded after {db_count} DBs: {read_bytes} bytes")
            if time.monotonic() >= deadline:
                raise ProbeError("stage deadline reached")
            time.sleep(throttle_ms / 1000.0)
        row = rows_by_id[recording]
        recordings.append({
            "recording_id": recording,
            "pool": pool_of[recording],
            "vehicle_day": row["vehicle_day"],
            "city": row["city"],
            "archive": row["archive"],
            "shards": shard_reports,
            "metadata_check": metadata_check(recording, row["city"], shard_reports),
            "timeline": timeline_windows(timestamps),
        })
    io_end = io_reader()
    return {
        "schema": PROBE_ID,
        "contract_id": CONTRACT_ID,
        "stage": stage,
        "batch": {"index": batch[0], "count": batch[1], "rule": BATCH_RULE},
        "limits": {"timeout_seconds": timeout_seconds, "throttle_ms": throttle_ms},
        "constraints": {
            "sqlite_uri": "mode=ro&immutable=1",
            "query_only": True,
            "temp_store": "MEMORY",
            "authorized_reads": sorted(f"{table}.{column}" for table, column in AUTHORIZED_READS),
            "positions_poses_boxes_tokens_futures_labels_read": False,
            "directory_listing": False,
            "remote_output_files": False,
            "project_or_nuplan_imports": False,
        },
        "registration": {
            "hashes_verified": sorted(registration_sha256),
            "excluded_vehicle_days": derived["excluded_vehicle_days"],
            "pool_counts": {name: {"recordings": len(rows), "vehicle_days": len({row["vehicle_day"] for row in rows})} for name, rows in pools.items()},
            "pool_rows": {name: rows for name, rows in pools.items()},
        },
        "selected_recordings": selected,
        "recordings": recordings,
        "io": {
            "db_files_opened": db_count,
            "read_bytes": io_end["read_bytes"] - io_start["read_bytes"],
            "rchar": io_end.get("rchar", 0) - io_start.get("rchar", 0),
            # Measured before the single stdout write: storage writes and write calls of the probe itself.
            "write_bytes": io_end.get("write_bytes", 0) - io_start.get("write_bytes", 0),
            "wchar": io_end.get("wchar", 0) - io_start.get("wchar", 0),
            "max_read_bytes": max_read_bytes,
            "wall_seconds": round(time.monotonic() - started, 3),
            "atime_changed_files": atime_changes,
        },
    }


def serialize(payload: Mapping[str, Any], max_bytes: int) -> bytes:
    encoded = json.dumps(payload, ensure_ascii=True, sort_keys=True, separators=(",", ":")).encode("utf-8")
    if len(encoded) > max_bytes:
        raise ProbeError("JSON output exceeds the stage bound")
    return encoded


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=sorted(STAGES), required=True)
    parser.add_argument("--batch", required=True, help="K/N; the pilot allows only 1/1")
    parser.add_argument("--timeout-seconds", type=int, required=True)
    parser.add_argument("--max-read-mib", type=int, required=True)
    parser.add_argument("--throttle-ms", type=int, required=True)
    return parser


def check_arguments(args: argparse.Namespace) -> tuple[int, int]:
    """Stage bounds for every argument; returns the parsed batch.  Runs before any read."""
    limits = STAGES[args.stage]
    batch = parse_batch(args.batch, args.stage)
    if not 1 <= args.timeout_seconds <= limits["max_timeout_seconds"]:
        raise ProbeError("--timeout-seconds exceeds the stage bound")
    if not 1 <= args.max_read_mib <= limits["max_read_mib"]:
        raise ProbeError("--max-read-mib exceeds the stage bound")
    if not 0 <= args.throttle_ms <= 1000:
        raise ProbeError("--throttle-ms must be between 0 and 1000")
    return batch


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    limits = STAGES[args.stage]
    batch = check_arguments(args)
    if not hasattr(signal, "SIGALRM") or not Path("/proc/self/io").exists():
        raise ProbeError("SIGALRM and /proc/self/io are required; run on the declared Linux host")
    check_exclusion_constant()
    signal.signal(signal.SIGALRM, _alarm_handler)
    signal.alarm(args.timeout_seconds)
    try:
        payload = run(
            stage=args.stage,
            root=EXTRACTION_ROOT,
            splits=REGISTRATION_SPLITS,
            registration_sha256=REGISTRATION_SHA256,
            exclusions=KNOWN_B_EXCLUSIONS,
            expected_pools=EXPECTED_POOLS,
            max_read_bytes=args.max_read_mib * 1024 * 1024,
            deadline=time.monotonic() + max(1.0, args.timeout_seconds - 5.0),
            timeout_seconds=args.timeout_seconds,
            throttle_ms=args.throttle_ms,
            batch=batch,
        )
        encoded = serialize(payload, limits["max_output_bytes"])
        sys.stdout.buffer.write(encoded + b"\n")
        sys.stdout.buffer.flush()
    finally:
        signal.alarm(0)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, sqlite3.Error, ProbeError, TimeoutError) as exc:
        print(f"BLOCKED: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(2)
