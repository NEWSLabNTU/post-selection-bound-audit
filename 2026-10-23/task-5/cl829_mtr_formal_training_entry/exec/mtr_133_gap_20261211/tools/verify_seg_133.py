"""CL1017-10 section 2: check one finished seed-07 noise segment against its own receipts before it is copied off 133.

Usage: runtime/bin/python -I -B tools/verify_seg_133.py RUNTIME SEG_DIR
Checks: the latest END_*.json says range_complete; for each kind the LEDGER.jsonl lines cover exactly the expected
windows of the range once each (n2: every window; n1 and n1b: windows with outside candidates), each line's ordinal and
window id agree with INPUT.json, each listed shard exists with that SHA-256, and no shard is unlisted.
Then writes SHA256SUMS.txt (every file of the segment except SHA256SUMS.txt, SEG_VERIFIED.json and
NAS_COPY_VERIFIED.json, relative paths, sorted) and SEG_VERIFIED.json. Refuses when SEG_VERIFIED.json already exists.
Prints SEG_VERIFIED {json}; exit 0 pass, 3 refused or failed.
"""
import hashlib
import json
import os
import sys
import time
from pathlib import Path

KINDS = ("n1", "n1b", "n2")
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
    runtime, seg = Path(sys.argv[1]), Path(sys.argv[2])
    if (seg / "SEG_VERIFIED.json").exists():
        return fail("SEG_VERIFIED.json already exists")
    ends = sorted(seg.glob("END_*.json"))
    if not ends:
        return fail("no END receipt")
    end = json.loads(ends[-1].read_text())
    if not end.get("range_complete"):
        return fail("latest END receipt is not range_complete: %s" % ends[-1].name)
    lo, hi = end["range"]
    items = json.loads((runtime / "full_inputs" / "INPUT.json").read_text())["windows"]
    first = items[lo:hi]
    want = {"n2": [i["meta"]["window_id"] for i in first]}
    want["n1"] = want["n1b"] = [i["meta"]["window_id"] for i in first if i["meta"]["cand_ids"]]
    per_kind = {}
    for kind in KINDS:
        lines = [json.loads(x) for x in (seg / kind / "LEDGER.jsonl").read_text().splitlines()] \
            if (seg / kind / "LEDGER.jsonl").is_file() else []
        ids = [r["window_id"] for r in lines]
        if len(ids) != len(set(ids)) or set(ids) != set(want[kind]):
            return fail("%s ledger covers %d windows (%d distinct), expected %d" % (kind, len(ids), len(set(ids)), len(want[kind])))
        for r in lines:
            k = r["ordinal"]
            if not lo <= k < hi or items[k]["meta"]["window_id"] != r["window_id"]:
                return fail("%s ordinal %s does not match window %s" % (kind, k, r["window_id"]))
            if sha(seg / kind / r["file"]) != r["sha256"]:
                return fail("%s shard digest differs: %s" % (kind, r["file"]))
        listed = {r["file"] for r in lines}
        present = {"w/" + p.name for p in (seg / kind / "w").iterdir()} if (seg / kind / "w").is_dir() else set()
        if present != listed:
            return fail("%s has %d shards on disk, %d listed" % (kind, len(present), len(listed)))
        per_kind[kind] = {"windows": len(lines), "rows": sum(int(r["n_rows"]) for r in lines)}
    files = sorted(p for p in seg.rglob("*") if p.is_file() and p.name not in SKIP and not p.name.endswith(".tmp"))
    sums = "".join("%s  %s\n" % (sha(p), p.relative_to(seg).as_posix()) for p in files)
    atomic(seg / "SHA256SUMS.txt", sums)
    out = {"segment": seg.name, "range": [lo, hi], "windows": hi - lo, "end_receipt": ends[-1].name, "kinds": per_kind,
           "files": len(files), "bytes": sum(p.stat().st_size for p in files),
           "sha256sums_sha256": hashlib.sha256(sums.encode("utf-8")).hexdigest(),
           "verified_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    atomic(seg / "SEG_VERIFIED.json", json.dumps(out, sort_keys=True) + "\n")
    print("SEG_VERIFIED", json.dumps(out, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
