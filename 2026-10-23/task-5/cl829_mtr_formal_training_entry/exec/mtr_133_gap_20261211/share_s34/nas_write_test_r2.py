"""CL1020-34 section B item 2, second measurement: one whole curve-sized segment (N1 and N1b of windows 3000-3749) through the Writer of
noise_share.py (6 threads, running ledger on the local disk), handed over as fast as it takes it. Source: the voided float32
segment, local disk. Then every file is read back from the NAS and compared. No card, no labels.
usage (cwd = a curve folder, CURVE_SEED set): runtime/bin/python -B nas_write_test_r2.py SRC_SEG OUT_DIR LEDGER_DIR"""
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

argv, sys.argv = sys.argv, sys.argv[:1]
import noise_share as s
b = s.b
src, out, led = Path(argv[1]), Path(argv[2]), Path(argv[3])
kinds = ("n1", "n1b")
rows = {k: [json.loads(x) for x in (src / k / "LEDGER.jsonl").read_text().splitlines()] for k in kinds}
for k in kinds:
    (out / k / "w").mkdir(parents=True)
    (led / k).mkdir(parents=True)
w, t0, total, read_s = s.Writer(led), time.monotonic(), 0, 0.0
for i in range(len(rows["n1"])):
    t = time.monotonic()
    job = [(k, (src / k / rows[k][i]["file"]).read_bytes(), {x: v for x, v in rows[k][i].items() if x != "sha256"}) for k in kinds]
    read_s += time.monotonic() - t
    total += sum(len(j[1]) for j in job)
    w.put(out, job)
    if i % 100 == 0:
        print("NAS_WRITE2_PROGRESS window %d bytes %d wall_s %.1f" % (i, total, time.monotonic() - t0), flush=True)
w.close()
wall = time.monotonic() - t0
v = sorted(w.shard_s)
print("NAS_WRITE2 windows %d shards %d bytes %d wall_s %.1f MB_per_s %.1f s_per_window %.3f shard_p50_s %.3f shard_p95_s %.3f shard_max_s %.2f source_read_s %.1f" %
      (len(rows["n1"]), len(v), total, wall, total / wall / 1e6, wall / len(rows["n1"]), v[len(v) // 2], v[int(.95 * len(v))], v[-1], read_s), flush=True)
same = all((led / k / "LEDGER.jsonl").read_bytes() == (src / k / "LEDGER.jsonl").read_bytes() for k in kinds)
t = time.monotonic()
with ThreadPoolExecutor(6) as pool:
    bad = sum(pool.map(lambda q: b.sha256_file(str(out / q[0] / q[1]["file"])) != q[1]["sha256"], [(k, r) for k in kinds for r in rows[k]]))
print("NAS_READBACK2 differing_shards %d ledgers_equal %s read_s %.1f" % (bad, same, time.monotonic() - t), flush=True)
