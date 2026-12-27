"""CL1123: one line per seed for arms V and R from the SEG_VERIFIED.json files of its segments: the segments cover windows 0 to 5858 once
each, the totals equal the registered ones. usage: python -I -B sum_zero.py SEG_VERIFIED.json [..]    exit 0 all complete, 4 not."""
import json
import sys
from pathlib import Path

WANT = {"V_windows": 5858, "V_windows_bitwise_equal": 5858, "V_actions": 3150786, "R_rows": 2996460}


def summed(parts):
    cover = sorted(k for p in parts for k in range(*p["range"]))
    tot = {k: sum(p["totals"][k] for p in parts) for k in parts[0]["totals"]}
    r = {k: (max if k.startswith("max") else sum)(p["R"][k] for p in parts) for k in parts[0]["R"]}
    good = len({p["seed"] for p in parts}) == 1 and cover == list(range(5858)) and all(tot[k] == v for k, v in WANT.items()) and len({p["checkpoint_sha256"] for p in parts}) == 1 \
        and r["top1_differs"] == 0 and r["max_64_m"] <= 1e-3
    return good, {"seed": parts[0]["seed"], "segments": len(parts), "windows_covered": len(cover), **tot, **r, "files": sum(p["files"] for p in parts), "bytes": sum(p["bytes"] for p in parts)}


def main():
    parts, ok = [json.loads(Path(p).read_text()) for p in sys.argv[1:]], True
    for s in sorted({p["seed"] for p in parts}):
        good, out = summed([p for p in parts if p["seed"] == s])
        ok &= good
        print("ZERO_TOTAL", "PASS" if good else "INCOMPLETE", json.dumps(out, sort_keys=True), flush=True)
    return 0 if ok else 4


if __name__ == "__main__":
    sys.exit(main())
