"""CL1020-34 section B item 2: write one whole curve-sized segment (N1 and N1b of windows 3000-3749) to the NAS the way the noise
programs write it: per window two shards with atomic_write_bytes (temporary file, fsync, rename), then one ledger line per kind
with fsync. Source: the voided float32 segment on the local disk, read into memory before the clock runs. No card, no labels.
usage (cwd = a curve folder, CURVE_SEED set): runtime/bin/python -B tools/../nas_write_test_r1.py SRC_SEG OUT_DIR"""
import json
import os
import sys
import time
from pathlib import Path

argv, sys.argv = sys.argv, sys.argv[:1]
import noise_curve as c
b = c.b
src, out = Path(argv[1]), Path(argv[2])
rows = {k: [json.loads(x) for x in (src / k / "LEDGER.jsonl").read_text().splitlines()] for k in ("n1", "n1b")}
assert [r["window_id"] for r in rows["n1"]] == [r["window_id"] for r in rows["n1b"]]
out.mkdir(parents=True, exist_ok=False)
for k in rows:
    (out / k / "w").mkdir(parents=True)
shard, line, window, total = [], [], [], 0
t0 = time.time()
for i in range(len(rows["n1"])):
    data = {k: (src / k / rows[k][i]["file"]).read_bytes() for k in rows}
    w0 = time.monotonic()
    for k in rows:
        t = time.monotonic()
        sha = b.atomic_write_bytes(str(out / k / rows[k][i]["file"]), data[k])
        shard.append(time.monotonic() - t)
        total += len(data[k])
        assert sha == rows[k][i]["sha256"]
    for k in rows:
        t = time.monotonic()
        with open(out / k / "LEDGER.jsonl", "a", encoding="utf-8") as f:
            f.write(b.canonical_json(rows[k][i]) + "\n"); f.flush(); os.fsync(f.fileno())
        line.append(time.monotonic() - t)
    window.append(time.monotonic() - w0)
    if i % 100 == 0:
        print("NAS_WRITE_PROGRESS window %d bytes %d write_s %.1f" % (i, total, sum(window)), flush=True)
q = lambda v, p: sorted(v)[min(len(v) - 1, int(p * len(v)))]
s = sum(window)
print("NAS_WRITE_TEST windows %d shards %d bytes %d write_s %.1f MB_per_s %.1f shard_p50_s %.3f shard_p95_s %.3f shard_max_s %.2f ledger_lines_s %.1f window_max_s %.2f wall_s %.0f" %
      (len(window), len(shard), total, s, total / s / 1e6, q(shard, .5), q(shard, .95), max(shard), sum(line), max(window), time.time() - t0), flush=True)
