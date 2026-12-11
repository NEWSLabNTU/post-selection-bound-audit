"""Synthetic-only rev4 target-filesystem validation; never imports project data."""
import json
import os
import shutil
import sys
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from adapter.bounded_writer import (
    BudgetCoordinator,
    FrozenLimits,
    HardLimitStop,
    StateMismatchStop,
    _tree_allocated_bytes,
)


def limits(cap):
    return FrozenLimits(
        fixed_data_budget_bytes=16 * 1024 * 1024,
        reserve_free_bytes=1,
        filesystem_allocation_quantum=4096,
        manifest_hard_limit_bytes=256 * 1024,
        writer_allocation_hard_limit_bytes=cap,
        directory_entry_allocation_upper_bound_bytes=8192,
    )


def main():
    base = ROOT / os.environ.get("REV4_RUN_NAME", "run")
    if base.exists():
        raise RuntimeError("synthetic run directory already exists")
    base.mkdir()
    results = {"schema": "gate-f-rev4-linux-synthetic-v1"}

    # Pre-write cap: rejected payload must not exist.
    cap_root = base / "cap"
    c = BudgetCoordinator(cap_root, limits(2 * 1024 * 1024))
    tx = c.begin_recording("r", 16 * 1024 * 1024)
    before = _tree_allocated_bytes(cap_root)
    rejected = tx.staging_dir / "too-large.bin"
    try:
        tx.write_bytes(
            "too-large.bin", b"x" * (2 * 1024 * 1024),
            component="payload", hard_limit_bytes=2 * 1024 * 1024 + 1,
        )
        raise AssertionError("over-cap artifact unexpectedly accepted")
    except HardLimitStop:
        pass
    assert not rejected.exists()
    results["prewrite_cap"] = {
        "cap": 2 * 1024 * 1024,
        "before": before,
        "after": _tree_allocated_bytes(cap_root),
        "artifact_absent": True,
    }

    # Many small files and nested directories stay inside the live 16 MiB cap.
    many_root = base / "many"
    c2 = BudgetCoordinator(many_root, limits(16 * 1024 * 1024))
    tx2 = c2.begin_recording("r", 16 * 1024 * 1024)
    for index in range(256):
        tx2.write_bytes(
            f"scenarios/{index:08d}.bin", b"x",
            component="payload", hard_limit_bytes=1,
        )
    allocated_many = _tree_allocated_bytes(many_root)
    assert allocated_many <= 16 * 1024 * 1024
    results["many_small"] = {"files": 256, "allocated": allocated_many}

    # Exactly one fixed state residue after replace failure; retry is blocked.
    state_root = base / "state"
    c3 = BudgetCoordinator(state_root, limits(2 * 1024 * 1024))
    state = c3._read_state()
    with mock.patch("adapter.bounded_writer.os.replace", side_effect=OSError("synthetic")):
        try:
            c3._write_state(state)
            raise AssertionError("replace failure not surfaced")
        except OSError:
            pass
        try:
            c3._write_state(state)
            raise AssertionError("fixed residue did not block retry")
        except StateMismatchStop:
            pass
    residues = list(state_root.glob("budget_state.next.tmp"))
    assert len(residues) == 1
    assert not list(state_root.glob(".budget_state.*.tmp"))
    results["state_residue"] = {
        "fixed_residue_count": 1,
        "uuid_residue_count": 0,
        "allocated": _tree_allocated_bytes(state_root),
    }

    statvfs = os.statvfs(base)
    results["filesystem"] = {
        "frsize": statvfs.f_frsize,
        "block_size": statvfs.f_bsize,
        "device": base.stat().st_dev,
    }
    results["max_payload_bytes"] = 2 * 1024 * 1024
    results["total_live_allocated"] = _tree_allocated_bytes(base)
    assert results["total_live_allocated"] <= 16 * 1024 * 1024
    results["passed"] = True
    print(json.dumps(results, sort_keys=True))


if __name__ == "__main__":
    main()
