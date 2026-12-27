"""CL1017-35: check one finished segment of noise_reg.py before it is copied. Derived from verify_curve_seg.py (bcb4269f) for the
sets 0p1m (n1, n1b, n2) and n2_0p01m (n2); n2 covers every window, n1 and n1b the replaceable ones.
Usage: runtime/bin/python -I -B tools/verify_reg_seg.py RUNTIME SEG_DIR SEED SET AMP_M
Writes SHA256SUMS.txt and SEG_VERIFIED.json; refuses when SEG_VERIFIED.json exists. Exit 0 pass, 3 refused or failed.
"""
import hashlib
import io
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

EXPERIMENT = {"n1": 1, "n2": 2, "n1b": 3}
SETS = {"0p1m": {"n1": 0, "n1b": 0, "n2": 1}, "n2_0p01m": {"n2": 0}}
METRES = {"0p1m": 0.1, "n2_0p01m": 0.01}
SKIP = {"SHA256SUMS.txt", "SEG_VERIFIED.json", "NAS_COPY_VERIFIED.json"}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def atomic(p, text):
    tmp = Path(str(p) + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, p)


def fail(msg):
    print("SEG_VERIFY_FAILED", msg, flush=True)
    return 3


def main():
    runtime, seg, seed, name, amp = Path(sys.argv[1]), Path(sys.argv[2]), 20261000 + int(sys.argv[3]), sys.argv[4], float(sys.argv[5])
    if METRES[name] != amp:
        return fail("set %s is not %s m" % (name, amp))
    if (seg / "SEG_VERIFIED.json").exists():
        return fail("SEG_VERIFIED.json already exists")
    ends = sorted(seg.glob("END_*.json"))
    if not ends:
        return fail("no END receipt")
    end = json.loads(ends[-1].read_text())
    if not end.get("range_complete"):
        return fail("latest END receipt is not range_complete: %s" % ends[-1].name)
    if (end["seed"], end["set"], end["amplitude_m"]) != (seed, name, amp):
        return fail("END receipt is for seed %s set %s amplitude %s" % (end["seed"], end["set"], end["amplitude_m"]))
    lo, hi = end["range"]
    items = json.loads((runtime / "full_inputs" / "INPUT.json").read_text())["windows"]
    per_kind = {}
    for kind, amp_idx in SETS[name].items():
        want = {i["meta"]["window_id"]: k for k, i in enumerate(items[lo:hi], start=lo) if kind == "n2" or i["meta"]["cand_ids"]}
        ledger = seg / kind / "LEDGER.jsonl"
        lines = [json.loads(x) for x in ledger.read_text().splitlines()] if ledger.is_file() else []
        ids = [r["window_id"] for r in lines]
        if len(ids) != len(set(ids)) or set(ids) != set(want):
            return fail("%s ledger covers %d windows (%d distinct), expected %d" % (kind, len(ids), len(set(ids)), len(want)))
        for r in lines:
            if want[r["window_id"]] != r["ordinal"]:
                return fail("%s ordinal %s does not match window %s" % (kind, r["ordinal"], r["window_id"]))
            data = (seg / kind / r["file"]).read_bytes()
            if hashlib.sha256(data).hexdigest() != r["sha256"]:
                return fail("%s shard digest differs: %s" % (kind, r["file"]))
            with np.load(io.BytesIO(data), allow_pickle=False) as x:
                side = json.loads(bytes(x["side_json"]).decode("utf-8"))
            meta = items[r["ordinal"]]["meta"]
            metres = side["epsilon_m" if kind == "n2" else "amplitude_m"]
            n = 31 * len(meta["cand_ids"]) + (sum(s is not None for s in meta["slot_ids"]) if kind == "n2" else 0)
            got = (side["window_id"], side["kind"], side["seed"], side["amp_idx"], metres, side["stream"], side["n_rows"], r["n_rows"])
            if got != (r["window_id"], kind, seed, amp_idx, amp, [20261117, EXPERIMENT[kind], amp_idx, meta["noise_window_index"]], n, n):
                return fail("%s shard %s records seed %s amplitude %s stream %s" % (kind, r["file"], side["seed"], metres, side["stream"]))
        listed = {r["file"] for r in lines}
        present = {"w/" + p.name for p in (seg / kind / "w").iterdir()} if (seg / kind / "w").is_dir() else set()
        if present != listed:
            return fail("%s has %d shards on disk, %d listed" % (kind, len(present), len(listed)))
        per_kind[kind] = {"windows": len(lines), "rows": sum(int(r["n_rows"]) for r in lines)}
    files = sorted(p for p in seg.rglob("*") if p.is_file() and p.name not in SKIP and not p.name.endswith(".tmp"))
    sums = "".join("%s  %s\n" % (sha(p), p.relative_to(seg).as_posix()) for p in files)
    atomic(seg / "SHA256SUMS.txt", sums)
    out = {"segment": seg.name, "seed": seed, "set": name, "amplitude_m": amp, "range": [lo, hi], "windows": hi - lo,
           "end_receipt": ends[-1].name, "kinds": per_kind, "files": len(files), "bytes": sum(p.stat().st_size for p in files),
           "sha256sums_sha256": hashlib.sha256(sums.encode("utf-8")).hexdigest(),
           "verified_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    atomic(seg / "SEG_VERIFIED.json", json.dumps(out, sort_keys=True) + "\n")
    print("SEG_VERIFIED", json.dumps(out, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
