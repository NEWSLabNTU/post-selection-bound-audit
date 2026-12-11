"""One-off, local only: does per-record rchar track map size?  Seven saved receipts, leave-one-out.  Connects to nothing."""
import json
from pathlib import Path

ROOT = Path(r"D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\SCALEOUT_BATCHES_20261031")
pts = []
for batch in ("calib01", "calib02", "calib03", "calib05", "calib06", "calib07"):
    for folder in sorted(p for p in (ROOT / batch / "BATCH_EXTRACT_ATTEMPT1").iterdir() if p.is_dir()):
        r = json.loads((folder / "parent_receipt.json").read_bytes())
        res, lim = r["resource"], r["limits"]
        pts.append(dict(p=r["parent_log"], n=r["records"], s=lim["shard_bytes"], m=lim["map_bytes"], rc=res["rchar"], lim=lim["rchar"], rb=res["read_bytes"], rss=res["max_rss_kib"], wall=res["gnu_time"]["wall_clock_text"]))


def solve(X, y):
    k = len(X[0])
    a = [[sum(r[i] * r[j] for r in X) for j in range(k)] for i in range(k)]
    b = [sum(r[i] * v for r, v in zip(X, y)) for i in range(k)]
    for i in range(k):
        q = max(range(i, k), key=lambda t: abs(a[t][i]))
        a[i], a[q] = a[q], a[i]
        b[i], b[q] = b[q], b[i]
        for t in range(i + 1, k):
            f = a[t][i] / a[i][i]
            a[t] = [u - f * v for u, v in zip(a[t], a[i])]
            b[t] -= f * b[i]
    o = [0.0] * k
    for i in reversed(range(k)):
        o[i] = (b[i] - sum(a[i][j] * o[j] for j in range(i + 1, k))) / a[i][i]
    return o


MODELS = {
    "const+n": lambda p: [1.0, p["n"]],
    "const+n+s": lambda p: [1.0, p["n"], p["s"]],
    "const+n+n*m": lambda p: [1.0, p["n"], p["n"] * p["m"] / 1e9],
    "n+n*m": lambda p: [p["n"], p["n"] * p["m"] / 1e9],
    "const+n*m": lambda p: [1.0, p["n"] * p["m"] / 1e9],
}
print("parent n shard_MB map_MB rchar_GB per_rec_MB ratio read_GB rss_GiB wall")
for p in pts:
    print(p["p"], p["n"], p["s"] // 1000000, p["m"] // 1000000, "%.3f %.2f %.3f %.3f %.2f" % (p["rc"] / 1e9, p["rc"] / p["n"] / 1e6, p["rc"] / p["lim"], p["rb"] / 1e9, p["rss"] / 1048576), p["wall"])
y = [p["rc"] for p in pts]
for name, f in MODELS.items():
    c = solve([f(p) for p in pts], y)
    train = [(sum(u * v for u, v in zip(c, f(p))) - p["rc"]) / p["rc"] for p in pts]
    loo = []
    for i, p in enumerate(pts):
        rest = [q for j, q in enumerate(pts) if j != i]
        ci = solve([f(q) for q in rest], [q["rc"] for q in rest])
        loo.append((sum(u * v for u, v in zip(ci, f(p))) - p["rc"]) / p["rc"])
    print(name, ["%.4g" % v for v in c], "train max %.0f%%" % (100 * max(abs(v) for v in train)), "LOO", ["%+.0f" % (100 * v) for v in loo], "LOO max %.0f%%" % (100 * max(abs(v) for v in loo)))
    if name in ("const+n+n*m",):
        t = dict(n=527, s=344297472, m=186761216)
        print("   calib04 estimate GB %.3f ratio %.3f" % (sum(u * v for u, v in zip(c, f(t))) / 1e9, sum(u * v for u, v in zip(c, f(t))) / 2661105664))
