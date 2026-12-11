"""Synthetic-data driver that invokes the real formal_data_extract_v5.main entry.

Only the native data source is replaced by the already-reviewed synthetic worker
from test_formal_scaleup_v5. All control gates, v5 storage, per-parent spawn,
manifests, completion summary and the public argparse entry remain real.
"""
from __future__ import annotations

import argparse
import json
import multiprocessing
import os
import sys
from multiprocessing import resource_tracker, shared_memory
from pathlib import Path
from unittest.mock import patch

import formal_data_extract_v5 as target
from test_formal_scaleup_v5 import World, v4_worker


def run(root):
    root = Path(root).resolve()
    if root.exists() or not root.parent.is_dir():
        raise RuntimeError("synthetic work root must be a new directory")
    root.mkdir()
    fixtures = root / "fixtures"
    fixtures.mkdir()
    world = World(fixtures)
    entries = world.extraction("full_wrapper_D0", "D0", 4, max_seconds=90,
                               per_parent_max_seconds=40, max_records=100)
    output = root / "formal_output"

    # Force the stdlib resource tracker to exist while the formal entry and its
    # own spawn workers run.  It should exit naturally at interpreter shutdown.
    shared = shared_memory.SharedMemory(create=True, size=1)
    tracker_pid = getattr(resource_tracker._resource_tracker, "_pid", None)
    shared.buf[0] = 1
    shared.close()
    shared.unlink()

    argv = []
    for name in ("policy", "freeze", "parents", "request", "contract"):
        path, digest = entries[name]
        argv.extend(("--" + name, str(path), "--" + name + "-sha256", digest))
    argv.extend(("--output", str(output)))
    with patch.object(target, "_parent_worker", v4_worker):
        code = target.main(argv)
    meta = {"schema": "skillformer_synthetic_formal_entry_v1", "formal_entry": "formal_data_extract_v5.main",
            "synthetic_worker": "test_formal_scaleup_v5.v4_worker", "role": "D0",
            "resource_tracker_pid": tracker_pid, "resource_tracker_started": type(tracker_pid) is int,
            "formal_exit_code": code, "output": str(output), "pid": os.getpid()}
    print(json.dumps(meta, sort_keys=True), file=sys.stderr)
    return code


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True)
    args = parser.parse_args(argv)
    try:
        return run(args.root)
    except (OSError, RuntimeError, ValueError) as exc:
        print(type(exc).__name__ + ": " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    multiprocessing.freeze_support()
    raise SystemExit(main())
