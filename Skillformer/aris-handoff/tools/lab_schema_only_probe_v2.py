#!/usr/bin/env python3
"""Bounded schema-only probe for one predeclared nuPlan SQLite DB.

This program is designed to be streamed to ``python3 -I -S -B -`` only after
explicit user approval.  It emits JSON to stdout and never writes an output
file.  It does not query table rows, initialize nuPlan, or import project code.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import signal
import sqlite3
import stat
import sys
import time
from typing import Any
from urllib.parse import quote


EXTRACTION_ROOT = Path(
    "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2"
)
APPROVED_RELATIVE_TARGETS = frozenset(
    {
        "data/cache/train_vegas_1/"
        "2021.05.13.17.53.42_veh-35_00005_00645.db"
    }
)
MAX_TIMEOUT_SECONDS = 20
MAX_SCHEMA_OBJECTS = 128
MAX_COLUMNS_PER_OBJECT = 128
MAX_NAME_BYTES = 512
MAX_CREATE_SQL_BYTES = 65536
MAX_OUTPUT_BYTES = 262144
SQLITE_PROGRESS_OPCODES = 100
MAX_REGISTRATION_BYTES = 8 * 1024 * 1024
MAX_REGISTRATION_ROWS = 10000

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


class ProbeError(RuntimeError):
    """Expected fail-closed probe error."""


def _alarm_handler(_signum: int, _frame: Any) -> None:
    raise TimeoutError("schema-only probe exceeded its internal timeout")


def _reject_symlink_chain(path: Path) -> None:
    current = Path(path.anchor)
    for component in path.parts[1:]:
        current /= component
        if current.is_symlink():
            raise ProbeError(f"symlink path component is forbidden: {current}")


def validate_target(root: Path, candidate: Path) -> tuple[Path, str]:
    """Validate one exact regular file with no symlink in its path chain."""
    if not candidate.is_absolute():
        raise ProbeError("--db must be an absolute path")
    expected_paths = {root / relative for relative in APPROVED_RELATIVE_TARGETS}
    if candidate not in expected_paths:
        raise ProbeError("DB path is not the exact predeclared lexical path")
    _reject_symlink_chain(root)
    _reject_symlink_chain(candidate)

    root_resolved = root.resolve(strict=True)
    candidate_resolved = candidate.resolve(strict=True)
    try:
        relative = candidate_resolved.relative_to(root_resolved).as_posix()
    except ValueError as exc:
        raise ProbeError("DB path escapes the registered extraction root") from exc

    if relative not in APPROVED_RELATIVE_TARGETS:
        raise ProbeError("DB path is not the single predeclared target")

    metadata = os.lstat(candidate_resolved)
    if not stat.S_ISREG(metadata.st_mode):
        raise ProbeError("DB target is not a regular file")
    if metadata.st_size <= 0:
        raise ProbeError("DB target is empty")
    return candidate_resolved, relative


def _read_registration(name: str) -> list[dict[str, str]]:
    path = REGISTRATION_SPLITS / name
    _reject_symlink_chain(path)
    metadata = os.lstat(path)
    if not stat.S_ISREG(metadata.st_mode):
        raise ProbeError(f"registration input is not a regular file: {name}")
    if not 0 < metadata.st_size <= MAX_REGISTRATION_BYTES:
        raise ProbeError(f"registration input exceeds its byte bound: {name}")
    expected = REGISTRATION_SHA256[name]
    with path.open("rb") as stream:
        content = stream.read(MAX_REGISTRATION_BYTES + 1)
    if len(content) > MAX_REGISTRATION_BYTES:
        raise ProbeError(f"registration input exceeds its byte bound: {name}")
    actual = hashlib.sha256(content).hexdigest()
    if actual != expected:
        raise ProbeError(f"registration hash mismatch: {name}")
    try:
        decoded = content.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ProbeError(f"registration input is not UTF-8: {name}") from exc
    with io.StringIO(decoded, newline="") as stream:
        rows: list[dict[str, str]] = []
        for index, row in enumerate(csv.DictReader(stream), start=1):
            if index > MAX_REGISTRATION_ROWS:
                raise ProbeError(f"registration row count exceeds bound: {name}")
            rows.append(row)
        return rows


def _reject_active_sidecars(path: Path) -> None:
    for suffix in ("-journal", "-wal", "-shm"):
        if Path(str(path) + suffix).exists():
            raise ProbeError(f"active or stale SQLite sidecar is forbidden: {suffix}")


def verify_registered_target(relative: str, size_bytes: int) -> dict[str, Any]:
    """Bind the exact DB path to hash-pinned train/development registration."""
    allow_rows = _read_registration(
        "train_development_full_db_extraction_allowlist.csv"
    )
    matches = [row for row in allow_rows if row.get("member_path") == relative]
    if len(matches) != 1:
        raise ProbeError("exact DB path is not a unique registered allowlist member")
    row = matches[0]
    try:
        registered_size = int(row["uncompressed_db_bytes"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ProbeError("registered DB size is missing or invalid") from exc
    if registered_size != size_bytes:
        raise ProbeError("DB size does not match the hash-pinned registration row")
    recording_id = row.get("recording_id", "")
    if not recording_id:
        raise ProbeError("registration row has no recording_id")

    role_members: dict[str, set[str]] = {}
    for role in (
        "train_pool_v2",
        "development_v2_full",
        "confirmation",
        "sealed20",
    ):
        rows = _read_registration(f"{role}_recordings.csv")
        role_members[role] = {item.get("recording_id", "") for item in rows}

    allowed_roles = [
        role
        for role in ("train_pool_v2", "development_v2_full")
        if recording_id in role_members[role]
    ]
    if len(allowed_roles) != 1:
        raise ProbeError("recording is not in exactly one allowed role")
    if recording_id in role_members["confirmation"]:
        raise ProbeError("recording belongs to forbidden confirmation role")
    if recording_id in role_members["sealed20"]:
        raise ProbeError("recording belongs to forbidden sealed20 role")
    return {
        "registration_hashes_verified": True,
        "exact_allowlist_member": True,
        "recording_id": recording_id,
        "allowed_role": allowed_roles[0],
        "confirmation_member": False,
        "sealed20_member": False,
        "registered_size_bytes": registered_size,
    }


def _schema_authorizer(
    action: int,
    arg1: str | None,
    arg2: str | None,
    _database: str | None,
    _source: str | None,
) -> int:
    """Allow only the bounded sqlite_schema SELECT used below."""
    if action == sqlite3.SQLITE_SELECT:
        return sqlite3.SQLITE_OK
    if action == sqlite3.SQLITE_READ:
        if arg1 in {"sqlite_master", "sqlite_schema"} and arg2 in {
            "type",
            "name",
            "sql",
        }:
            return sqlite3.SQLITE_OK
    if action == sqlite3.SQLITE_FUNCTION and str(arg2).lower() == "substr":
        return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


def _xinfo_authorizer(expected_table: str):
    """Permit one direct table_xinfo PRAGMA and deny every row read."""

    def authorize(
        action: int,
        arg1: str | None,
        arg2: str | None,
        _database: str | None,
        _source: str | None,
    ) -> int:
        if (
            action == sqlite3.SQLITE_PRAGMA
            and arg1 == "table_xinfo"
            and arg2 == expected_table
        ):
            return sqlite3.SQLITE_OK
        return sqlite3.SQLITE_DENY

    return authorize


def _decode_bounded(value: bytes, label: str, maximum: int) -> str:
    if len(value) > maximum:
        raise ProbeError(f"{label} exceeds the {maximum}-byte safety bound")
    try:
        return value.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ProbeError(f"{label} is not valid UTF-8") from exc


def _schema_rows(connection: sqlite3.Connection) -> list[dict[str, Any]]:
    objects: list[dict[str, Any]] = []
    connection.set_authorizer(_schema_authorizer)
    try:
        cursor = connection.execute(
            "SELECT type, "
            f"substr(CAST(name AS BLOB), 1, {MAX_NAME_BYTES + 1}), "
            f"substr(CAST(sql AS BLOB), 1, {MAX_CREATE_SQL_BYTES + 1}) "
            "FROM sqlite_schema WHERE type IN ('table', 'view') "
            f"ORDER BY type, name LIMIT {MAX_SCHEMA_OBJECTS + 1}"
        )
        rows = cursor.fetchmany(MAX_SCHEMA_OBJECTS + 1)
    finally:
        connection.set_authorizer(None)
    if len(rows) > MAX_SCHEMA_OBJECTS:
        raise ProbeError("schema object count exceeds the safety bound")

    checked_rows: list[tuple[str, str, str]] = []
    for object_type, name_blob, sql_blob in rows:
        name = _decode_bounded(bytes(name_blob), "schema object name", MAX_NAME_BYTES)
        if name.startswith("sqlite_"):
            continue
        create_sql = _decode_bounded(
            bytes(sql_blob or b""), "CREATE SQL", MAX_CREATE_SQL_BYTES
        )
        if str(object_type) != "table":
            raise ProbeError(f"views are forbidden by the schema-only contract: {name}")
        normalized_sql = " ".join(create_sql.lstrip().upper().split())
        if not normalized_sql.startswith("CREATE TABLE "):
            raise ProbeError(f"non-ordinary table is forbidden: {name}")
        checked_rows.append((str(object_type), name, create_sql))

    # Reject the whole DB before asking for any column metadata if even one
    # view, virtual table, or unrecognized declaration is present.
    for object_type, name, create_sql in checked_rows:
        quoted_name = name.replace("'", "''")
        connection.set_authorizer(_xinfo_authorizer(name))
        try:
            cursor = connection.execute(f"PRAGMA main.table_xinfo('{quoted_name}')")
            columns = cursor.fetchmany(MAX_COLUMNS_PER_OBJECT + 1)
        finally:
            connection.set_authorizer(None)
        if len(columns) > MAX_COLUMNS_PER_OBJECT:
            raise ProbeError(f"column count exceeds the safety bound: {name}")
        objects.append(
            {
                "type": str(object_type),
                "name": str(name),
                "columns": [
                    {
                        "cid": int(cid),
                        "name": str(column_name),
                        "declared_type": str(declared_type or ""),
                        "not_null": bool(not_null),
                        "default_present": default_value is not None,
                        "primary_key_position": int(primary_key_position),
                        "hidden": int(hidden),
                    }
                    for (
                        cid,
                        column_name,
                        declared_type,
                        not_null,
                        default_value,
                        primary_key_position,
                        hidden,
                    ) in columns
                ],
                "create_sql_sha256": hashlib.sha256(
                    str(create_sql or "").encode("utf-8")
                ).hexdigest(),
            }
        )
    return objects


def inspect_schema(
    path: Path, relative: str, sqlite_budget_seconds: float = 5.0
) -> dict[str, Any]:
    """Open one immutable read-only DB and read schema metadata only."""
    if not 0 < sqlite_budget_seconds <= MAX_TIMEOUT_SECONDS:
        raise ProbeError("SQLite budget must be between 0 and 20 seconds")
    _reject_active_sidecars(path)
    before = os.stat(path, follow_symlinks=False)
    deadline = time.monotonic() + sqlite_budget_seconds
    uri = "file:" + quote(path.as_posix(), safe="/") + "?mode=ro&immutable=1"
    connection = sqlite3.connect(uri, uri=True, timeout=0, isolation_level=None)
    try:
        connection.enable_load_extension(False)
        connection.execute("PRAGMA query_only=ON")
        connection.execute("PRAGMA temp_store=MEMORY")
        connection.execute("PRAGMA trusted_schema=OFF")
        connection.set_progress_handler(
            lambda: 1 if time.monotonic() >= deadline else 0,
            SQLITE_PROGRESS_OPCODES,
        )
        objects = _schema_rows(connection)
    finally:
        connection.close()

    after = os.stat(path, follow_symlinks=False)
    _reject_active_sidecars(path)
    before_fingerprint = (
        before.st_dev,
        before.st_ino,
        before.st_size,
        before.st_mtime_ns,
    )
    after_fingerprint = (
        after.st_dev,
        after.st_ino,
        after.st_size,
        after.st_mtime_ns,
    )
    if before_fingerprint != after_fingerprint:
        raise ProbeError("DB identity or metadata changed during the probe")
    canonical = json.dumps(
        objects, ensure_ascii=True, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return {
        "relative_path": relative,
        "size_bytes": after.st_size,
        "schema_object_count": len(objects),
        "schema_sha256": hashlib.sha256(canonical).hexdigest(),
        "objects": objects,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", required=True, help="Exact absolute DB path")
    parser.add_argument(
        "--timeout-seconds",
        type=int,
        default=10,
        help="Internal alarm, 1-20 seconds; external timeout must also be used",
    )
    return parser


def build_payload(result: dict[str, Any]) -> dict[str, Any]:
    """Build the machine-readable result without touching the filesystem."""
    return {
        "schema": "skillformer_nuplan_schema_only_probe_v2",
        "mode": "one_exact_db_sqlite_schema_only",
        "constraints": {
            "db_count": 1,
            "sqlite_uri": "mode=ro&immutable=1",
            "query_only": True,
            "temp_store": "MEMORY",
            "project_or_nuplan_imports": False,
            "table_row_queries": False,
            "views_allowed": False,
            "virtual_tables_allowed": False,
            "sqlite_authorizer_denies_row_reads": True,
            "future_or_label_reads": False,
            "remote_output_files": False,
        },
        "db": result,
    }


def serialize_payload(payload: dict[str, Any]) -> bytes:
    encoded = json.dumps(
        payload, ensure_ascii=True, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    if len(encoded) > MAX_OUTPUT_BYTES:
        raise ProbeError("JSON output exceeds the safety bound")
    return encoded


def main() -> int:
    args = build_parser().parse_args()
    if not 1 <= args.timeout_seconds <= MAX_TIMEOUT_SECONDS:
        raise ProbeError("--timeout-seconds must be between 1 and 20")
    if not hasattr(signal, "SIGALRM"):
        raise ProbeError("SIGALRM is required; run on the declared Linux host")

    signal.signal(signal.SIGALRM, _alarm_handler)
    signal.alarm(args.timeout_seconds)
    try:
        path, relative = validate_target(EXTRACTION_ROOT, Path(args.db))
        size_bytes = os.stat(path, follow_symlinks=False).st_size
        eligibility = verify_registered_target(relative, size_bytes)
        result = inspect_schema(
            path,
            relative,
            sqlite_budget_seconds=max(1.0, args.timeout_seconds - 2.0),
        )
        result["registration"] = eligibility
        encoded = serialize_payload(build_payload(result))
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
