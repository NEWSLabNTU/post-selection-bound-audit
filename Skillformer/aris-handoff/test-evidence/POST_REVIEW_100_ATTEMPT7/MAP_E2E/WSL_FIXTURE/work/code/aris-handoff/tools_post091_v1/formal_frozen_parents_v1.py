"""Strict reader for the SHA-pinned run03 frozen parent-role CSV.

The helper reads only the explicitly pinned CSV.  It never lists a directory or
opens a nuPlan DB/map.  Callers supply their own fail-closed ``require``
function so refusal types remain local to each command-line tool.
"""
from __future__ import annotations

import csv
import hashlib
import io
import os
import re
import stat
from pathlib import Path


SHA = re.compile(r"[0-9a-f]{64}")
MAX_BYTES = 8 << 20
PIN_KEYS = frozenset({"path", "sha256"})
HEADER = (
    "role", "recording_id", "vehicle_day", "city", "pool", "archive",
    "db_shards", "frames", "grid_points", "valid_anchors_provisional",
    "metadata_verified",
)
ROLES = frozenset({"D0", "V0", "A", "B"})
PARENT = re.compile(r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+")


def _under(path, root, what, require):
    require(isinstance(path, str) and os.path.isabs(path) and os.path.normpath(path) == path,
            what + " must be absolute and normalized")
    root = os.path.abspath(root)
    require(os.path.commonpath((path, root)) == root, what + " is outside the approved work root")
    require(os.path.realpath(path) == path, what + " path or an ancestor is a symlink")


def _positive_int(value, what, require):
    require(isinstance(value, str) and value.isdigit() and int(value) > 0,
            what + " must be a positive integer")
    return int(value)


def load_frozen_parents(pin, work_root, require):
    """Return frozen rows keyed by ``recording_id`` after exact-byte validation."""
    require(isinstance(pin, dict) and set(pin) == PIN_KEYS
            and isinstance(pin.get("sha256"), str) and SHA.fullmatch(pin["sha256"]),
            "parents.csv pin differs")
    path = pin["path"]
    _under(path, work_root, "parents.csv", require)
    info = os.lstat(path)
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
            "parents.csv must be a single-link regular file")
    require(0 < info.st_size <= MAX_BYTES, "parents.csv size differs")
    raw = Path(path).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == pin["sha256"], "parents.csv SHA-256 differs")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("parents.csv is not UTF-8") from exc
    reader = csv.DictReader(io.StringIO(text, newline=""))
    require(tuple(reader.fieldnames or ()) == HEADER, "parents.csv header differs")
    rows = {}
    for line_number, raw_row in enumerate(reader, 2):
        require(set(raw_row) == set(HEADER) and all(value is not None for value in raw_row.values()),
                "parents.csv row %d fields differ" % line_number)
        parent = raw_row["recording_id"]
        require(PARENT.fullmatch(parent or "") is not None and parent not in rows,
                "parents.csv parent is invalid or duplicated")
        require(raw_row["role"] in ROLES, "parents.csv role differs")
        require(raw_row["archive"] and "/" not in raw_row["archive"]
                and "\\" not in raw_row["archive"], "parents.csv archive differs")
        require(raw_row["city"] and raw_row["vehicle_day"] and raw_row["pool"],
                "parents.csv identity fields are empty")
        require(raw_row["metadata_verified"] == "True", "parents.csv metadata is not verified")
        rows[parent] = {
            **raw_row,
            "db_shards": _positive_int(raw_row["db_shards"], "parents.csv db_shards", require),
            "frames": _positive_int(raw_row["frames"], "parents.csv frames", require),
            "grid_points": _positive_int(raw_row["grid_points"], "parents.csv grid_points", require),
            "valid_anchors_provisional": _positive_int(
                raw_row["valid_anchors_provisional"], "parents.csv valid anchors", require),
        }
    require(rows, "parents.csv is empty")
    return rows


def role_parents(rows, role):
    """Return the sorted complete frozen parent set for one role."""
    return sorted(parent for parent, row in rows.items() if row["role"] == role)
