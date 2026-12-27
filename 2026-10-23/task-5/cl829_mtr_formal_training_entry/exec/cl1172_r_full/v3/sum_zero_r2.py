"""CL1172 section 1 item 3: arms V and R of every seed, once over all hosts and once per host, from the finished segments of zero_share.py (cl1172).
usage: python -I -B sum_zero_r2.py SEGMENT_FOLDER [..]      (each with SEG_VERIFIED.json and R_WINDOWS.jsonl)
Says COMPLETE when the segments of a seed cover windows 0 to 5858 once each with the registered totals. R is judged per window at the registered limit (six returned modes
<= 1e-3 m, Top-1 the same) and is never called passed while one window is above it. Exit 0 all seeds complete, 4 not. Judges nothing else, changes nothing."""
import hashlib
import json
import sys
from pathlib import Path

WANT = {"V_windows": 5858, "V_windows_bitwise_equal": 5858, "V_actions": 3150786, "R_rows": 2996460}
BINS = ((1, 31), (32, 63), (64, 95), (96, 127), (128, 128))


def load(folder):
    folder = Path(folder)
    seg, raw = json.loads((folder / "SEG_VERIFIED.json").read_text()), (folder / "R_WINDOWS.jsonl").read_bytes()
    if not any(x == "%s  R_WINDOWS.jsonl" % hashlib.sha256(raw).hexdigest() for x in (folder / "SHA256SUMS.txt").read_text().splitlines()):
        raise SystemExit("REFUSED %s: R_WINDOWS.jsonl is not the verified one" % folder)
    rows = [json.loads(x) for x in raw.decode().splitlines()]
    if len(rows) != seg["totals"]["R_windows"] or sum(not x["pass"] for x in rows) != seg["R"]["windows_not_passed"]:
        raise SystemExit("REFUSED %s: lines and totals differ" % folder)
    return seg, rows


def table(parts):
    segs, rows = [p[0] for p in parts], [x for p in parts for x in p[1]]
    over = [x for x in rows if not x["pass"]]
    cover = sorted(k for s in segs for k in range(*s["range"]))
    out = {"segments": len(segs), "windows": len(cover), "windows_once_each": len(set(cover)) == len(cover), **{k: sum(s["totals"][k] for s in segs) for k in segs[0]["totals"]},
           "R_windows_above_1e-4_m": sum(x["above_1e-4"] for x in rows), "R_windows_above_1e-3_m": sum(x["above_1e-3"] for x in rows), "R_windows_top1_differs": sum(not x["top1_same"] for x in rows),
           "R_windows_not_passed": len(over), "R_share_of_windows": len(over) / len(rows) if rows else None, "R_rows_in_last_batches_not_passed": sum(x["last_batch_rows"] for x in over),
           "R_windows_with_a_difference_in_full_batches": sum(x["full_batches_max_six_m"] > 0 for x in rows), "max_six_m": max([x["max_six_m"] for x in rows], default=0.0),
           "max_64_m": max([x["max_64_m"] for x in rows], default=0.0), "max_prob": max([x["max_prob"] for x in rows], default=0.0),
           "by_last_batch_rows": {"%d-%d" % b: [sum(b[0] <= x["last_batch_rows"] <= b[1] for x in rows), sum(b[0] <= x["last_batch_rows"] <= b[1] for x in over)] for b in BINS}}
    out["R_registered"] = "PASS" if not over else "NOT_PASSED"
    complete = cover == list(range(5858)) and all(out[k] == v for k, v in WANT.items()) and len({s["checkpoint_sha256"] for s in segs}) == 1
    return complete, out


def main(folders):
    parts, ok = [load(f) for f in folders], True
    for seed in sorted({s["seed"] for s, _ in parts}):
        mine = [p for p in parts if p[0]["seed"] == seed]
        complete, out = table(mine)
        ok &= complete
        print("ZERO_SEED", seed, "COMPLETE" if complete else "INCOMPLETE", json.dumps(out, sort_keys=True), flush=True)
        for host in sorted({("+".join(p[0]["hosts"]) or "host_not_named") for p in mine}):
            print("ZERO_HOST", seed, host, json.dumps(table([p for p in mine if ("+".join(p[0]["hosts"]) or "host_not_named") == host])[1], sort_keys=True), flush=True)
    return 0 if ok else 4


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
