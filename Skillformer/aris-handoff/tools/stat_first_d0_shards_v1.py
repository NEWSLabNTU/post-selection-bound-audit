"""Metadata-only stat of the four exact shards for the first frozen D0 parent.

The command has no path arguments, performs no directory listing or globbing,
and never opens a DB.  It emits one JSON object to stdout.  Running it on the
server remains a separately approved action.
"""
from __future__ import annotations

import json
import os
import stat
import sys

DATA_ROOT = "/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache"
PARENT = "2021.05.14.00.01.18_veh-30"
ROLE = "D0"
ARCHIVE = "train_vegas_1"
SHARDS = (
    DATA_ROOT + "/train_vegas_1/2021.05.14.00.01.18_veh-30_00016_00095.db",
    DATA_ROOT + "/train_vegas_1/2021.05.14.00.01.18_veh-30_00106_00508.db",
    DATA_ROOT + "/train_vegas_1/2021.05.14.00.01.18_veh-30_00519_01041.db",
    DATA_ROOT + "/train_vegas_1/2021.05.14.00.01.18_veh-30_01052_01259.db",
)


class Refused(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Refused(message)


def collect(shards=SHARDS, data_root=DATA_ROOT, parent=PARENT, archive=ARCHIVE, role=ROLE):
    """Return metadata from lstat/realpath only; no file content is opened."""
    require(isinstance(shards, tuple) and len(shards) == 4 and len(set(shards)) == 4,
            "the exact four unique shards are required")
    expected_dir = os.path.join(data_root, archive)
    rows = []
    for path in shards:
        require(isinstance(path, str) and os.path.isabs(path) and os.path.normpath(path) == path,
                "shard path must be absolute and normalized")
        require(os.path.dirname(path) == expected_dir and os.path.basename(path).startswith(parent + "_")
                and path.endswith(".db"), "shard is outside the exact parent/archive")
        require(os.path.realpath(path) == path, "shard path or an ancestor is a symlink")
        info = os.lstat(path)
        require(stat.S_ISREG(info.st_mode), "shard is not a regular file")
        rows.append({"path": path, "size_bytes": info.st_size, "mtime_ns": info.st_mtime_ns,
                     "ctime_ns": info.st_ctime_ns, "device": info.st_dev, "inode": info.st_ino,
                     "hard_links": info.st_nlink})
    return {"schema": "skillformer_first_d0_shard_stat_v1", "role": role, "parent_log": parent,
            "archive": archive, "shard_count": len(rows), "total_size_bytes": sum(r["size_bytes"] for r in rows),
            "db_files": rows, "data_opened": False, "directory_listed": False,
            "scope": "metadata-only os.lstat and os.path.realpath of four fixed paths"}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(not argv, "this fixed-scope script accepts no arguments")
        report = collect()
    except (Refused, OSError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps(report, sort_keys=True, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
