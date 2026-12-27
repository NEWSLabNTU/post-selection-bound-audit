"""Reference for the zero-amplitude check of seed 08: the 32 formal shards at ordinals k*5858//32 of the seed-08 formal
ledger on 139 (rule of pick_zero_windows.py). No model, no labels.
usage: python -I -B make_ref_s08.py make FORMAL_DIR OUT_DIR    on 139, after FORMAL_DIR/READBACK.json exists
       python -I -B make_ref_s08.py check OUT_DIR              re-hashes the 32 shards against ZERO_N2_WINDOWS_32.json
make writes OUT_DIR/ref_formal/w/<32 shards>, OUT_DIR/ZERO_N2_WINDOWS_32.json and last OUT_DIR/REF_READY.json; every file is
created exclusively. check writes REF_READY.json when it is missing. Exit 0 REF_OK, 3 REF_REFUSED.
"""
import hashlib
import json
import os
import sys
from pathlib import Path

WINDOWS, ACTIONS, COUNT = 5858, 3150786, 32


def put(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "xb") as f:
        f.write(raw); f.flush(); os.fsync(f.fileno())


def refuse(why):
    print("REF_REFUSED", why, flush=True); return 3


def main():
    mode = sys.argv[1]
    out = Path(sys.argv[3] if mode == "make" else sys.argv[2])
    picks_path = out / "ZERO_N2_WINDOWS_32.json"
    if mode == "make":
        formal = Path(sys.argv[2])
        if not (formal / "READBACK.json").is_file():
            return refuse("formal ledger not read back")
        raw = (formal / "LEDGER.jsonl").read_bytes()
        rows = [json.loads(x) for x in raw.splitlines()]
        if len(rows) != WINDOWS or len({r["window_id"] for r in rows}) != WINDOWS or sum(r["n_actions"] for r in rows) != ACTIONS:
            return refuse("formal ledger counts")
        picks = [dict(rows[k * WINDOWS // COUNT], ordinal=k * WINDOWS // COUNT) for k in range(COUNT)]
        for p in picks:
            data = (formal / p["file"]).read_bytes()
            if hashlib.sha256(data).hexdigest() != p["sha256"]:
                return refuse("shard " + p["file"])
            put(out / "ref_formal" / p["file"], data)
        put(picks_path, json.dumps({"rule": "ordinal = k * 5858 // 32, k = 0..31, in LEDGER.jsonl (manifest) order", "count": COUNT,
                                    "actions": sum(p["n_actions"] for p in picks), "formal_ledger_sha256": hashlib.sha256(raw).hexdigest(),
                                    "windows": picks}, indent=1).encode())
    picks = json.loads(picks_path.read_text())["windows"]
    if len(picks) != COUNT or [p["ordinal"] for p in picks] != [k * WINDOWS // COUNT for k in range(COUNT)]:
        return refuse("picks list")
    for p in picks:
        if hashlib.sha256((out / "ref_formal" / p["file"]).read_bytes()).hexdigest() != p["sha256"]:
            return refuse("shard " + p["file"])
    if not (out / "REF_READY.json").exists():
        put(out / "REF_READY.json", (json.dumps({"windows": COUNT, "picks_sha256": hashlib.sha256(picks_path.read_bytes()).hexdigest()}) + "\n").encode())
    print("REF_OK", COUNT, hashlib.sha256(picks_path.read_bytes()).hexdigest(), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
