"""CL1017-28: check one finished curve segment before it is copied. Derived from verify_seg_133.py (20bce972) for the kinds
n1 and n1b; in addition every shard's own record must name the seed, amplitude, amplitude index and random stream asked for.
Usage: runtime/bin/python -I -B tools/verify_curve_seg.py RUNTIME SEG_DIR SEED AMP_IDX AMP_M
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

EXPERIMENT = {"n1": 1, "n1b": 3}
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
    runtime, seg, seed, amp_idx, amp = Path(sys.argv[1]), Path(sys.argv[2]), 20261000 + int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
    if (seg / "SEG_VERIFIED.json").exists():
        return fail("SEG_VERIFIED.json already exists")
    ends = sorted(seg.glob("END_*.json"))
    if not ends:
        return fail("no END receipt")
    end = json.loads(ends[-1].read_text())
    if not end.get("range_complete"):
        return fail("latest END receipt is not range_complete: %s" % ends[-1].name)
    if (end["seed"], end["amp_idx"], end["amplitude_m"]) != (seed, amp_idx, amp):
        return fail("END receipt is for seed %s amplitude %s index %s" % (end["seed"], end["amplitude_m"], end["amp_idx"]))
    lo, hi = end["range"]
    items = json.loads((runtime / "full_inputs" / "INPUT.json").read_text())["windows"]
    want = {i["meta"]["window_id"]: k for k, i in enumerate(items[lo:hi], start=lo) if i["meta"]["cand_ids"]}
    per_kind = {}
    for kind in EXPERIMENT:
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
            index = items[r["ordinal"]]["meta"]["noise_window_index"]
            got = (side["window_id"], side["kind"], side["seed"], side["amp_idx"], side["amplitude_m"], side["stream"], side["n_rows"])
            if got != (r["window_id"], kind, seed, amp_idx, amp, [20261117, EXPERIMENT[kind], amp_idx, index], 31 * side["L"]):
                return fail("%s shard %s records seed %s amplitude %s stream %s" % (kind, r["file"], side["seed"], side["amplitude_m"], side["stream"]))
        listed = {r["file"] for r in lines}
        present = {"w/" + p.name for p in (seg / kind / "w").iterdir()} if (seg / kind / "w").is_dir() else set()
        if present != listed:
            return fail("%s has %d shards on disk, %d listed" % (kind, len(present), len(listed)))
        per_kind[kind] = {"windows": len(lines), "rows": sum(int(r["n_rows"]) for r in lines)}
    files = sorted(p for p in seg.rglob("*") if p.is_file() and p.name not in SKIP and not p.name.endswith(".tmp"))
    sums = "".join("%s  %s\n" % (sha(p), p.relative_to(seg).as_posix()) for p in files)
    atomic(seg / "SHA256SUMS.txt", sums)
    out = {"segment": seg.name, "seed": seed, "amp_idx": amp_idx, "amplitude_m": amp, "range": [lo, hi], "windows_replaceable": len(want),
           "end_receipt": ends[-1].name, "kinds": per_kind, "files": len(files), "bytes": sum(p.stat().st_size for p in files),
           "sha256sums_sha256": hashlib.sha256(sums.encode("utf-8")).hexdigest(),
           "verified_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    atomic(seg / "SEG_VERIFIED.json", json.dumps(out, sort_keys=True) + "\n")
    print("SEG_VERIFIED", json.dumps(out, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
