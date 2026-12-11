# -*- coding: utf-8 -*-
"""Read-only benchmark of D0 batch access on the server: memory-mapped versus copied into memory (test only; v1).

Why: the first diagnostic run spends ~1.2 s per update, ~73% of it blocked in folio_wait_bit_common (major page
faults on D0's memory-mapped agents/matrix arrays while the shared disk is saturated). This measures, on our own D0
store and nothing else:
1. the bytes of the memory-mapped arrays (agents, matrix) across all D0 parents;
2. time per random 32-record batch read from the memory maps (as the trainer reads them);
3. time to copy every parent's arrays into memory (sequential reads), checking MemAvailable first and refusing if
   it would leave less than 16 GiB;
4. time per random 32-record batch read from memory.
No writes; the copy is released at exit.
usage: python -I -B bench_d0_access_v1.py
"""
from __future__ import annotations

import json
import random
import time
from pathlib import Path

import numpy as np

D0 = Path("/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_roles_d0_20261106_v1/D0/inputs")
NAMES = ("agents", "matrix")
MARGIN = 16 << 30
BATCHES = 150


def mem_available():
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) * 1024
    raise RuntimeError("MemAvailable missing")


def batches(groups, rng, count):
    counts = [len(g["agents"]) for g in groups]
    total = sum(counts)
    starts = np.cumsum([0] + counts[:-1])
    picks = []
    for _ in range(count):
        batch = []
        for i in rng.sample(range(total), 32):
            parent = int(np.searchsorted(starts, i, side="right") - 1)
            batch.append((parent, i - int(starts[parent])))
        picks.append(batch)
    return picks


def time_reads(groups, picks):
    started = time.monotonic()
    checksum = 0.0
    for batch in picks:
        for parent, position in batch:
            for name in NAMES:
                checksum += float(np.asarray(groups[parent][name][position]).reshape(-1)[:4].sum())
    return (time.monotonic() - started) / len(picks), checksum


def main():
    directories = sorted(p for p in D0.iterdir() if p.is_dir())
    groups = [{name: np.load(d / (name + ".npy"), mmap_mode="r", allow_pickle=False) for name in NAMES}
              for d in directories]
    mapped = sum(g[name].nbytes for g in groups for name in NAMES)
    rng = random.Random(1109)
    report = {"parents": len(groups), "mapped_bytes": mapped, "mem_available_before": mem_available()}
    report["mmap_seconds_per_batch"], _ = time_reads(groups, batches(groups, rng, BATCHES))
    available = mem_available()
    if available < mapped + MARGIN:
        report["copy"] = "REFUSED: MemAvailable %d < mapped %d + 16 GiB" % (available, mapped)
    else:
        started = time.monotonic()
        copies = [{name: np.array(g[name]) for name in NAMES} for g in groups]
        report["copy_seconds"] = time.monotonic() - started
        report["mem_available_after_copy"] = mem_available()
        report["memory_seconds_per_batch"], _ = time_reads(copies, batches(copies, rng, BATCHES))
    print(json.dumps(report, indent=1))


if __name__ == "__main__":
    main()
