"""CL1189 section 3 item 5, for every verified zero segment: where a window differs from its S0 by more than 1e-4 m (64 queries) or in Top-1, the difference must lie in the last batch only, and that batch must have
another number of rows than the batch S0 was computed in (first batch of the window's action list: 128 rows or the whole list). Reads only. Counts for item 4 come from R_WINDOWS.jsonl alone.
usage: python3 -I -B check_cause.py SEGMENT_FOLDER [..]     exit 0 every cause found, 4 not"""
import hashlib, json, sys
from pathlib import Path
bad = 0
for seg in map(Path, sys.argv[1:]):
    v, raw = json.loads((seg / "SEG_VERIFIED.json").read_text()), (seg / "R_WINDOWS.jsonl").read_bytes()
    if "%s  R_WINDOWS.jsonl" % hashlib.sha256(raw).hexdigest() not in (seg / "SHA256SUMS.txt").read_text().splitlines():
        print("CAUSE_REFUSED", seg.name, "R_WINDOWS.jsonl is not the verified one"); bad += 1; continue
    n2 = {d["window_id"]: d["n_rows"] for d in map(json.loads, (seg / "n2/LEDGER.jsonl").read_text().splitlines())}
    W = [json.loads(x) for x in raw.decode().splitlines()]
    out, eq128 = [], [0, 0]
    for w in W:
        s0 = min(128, n2[w["window_id"]])
        full = max(w["full_batches_max_64_m"], w["full_batches_max_six_m"])
        differs = max(w["max_64_m"], w["max_six_m"]) > 1e-4 or not w["top1_same"]
        why = []
        if full > 1e-4 or w["full_batches_top1_differs"]: why.append("full batches %.6f m, Top-1 rows %d" % (full, w["full_batches_top1_differs"]))
        if differs and w["last_batch_rows"] == s0: why.append("last batch has the %d rows of the batch of S0" % s0)
        if w["last_batch_rows"] == 128:
            eq128[0] += 1
            if w["max_64_m"] or w["max_prob"] or not w["top1_same"]: eq128[1] += 1; why.append("last batch of 128 rows differs at all")
        if why: out.append((w["ordinal"], "; ".join(why)))
    over, top = [w for w in W if w["max_six_m"] > 1e-3], [w for w in W if not w["top1_same"]]
    both = [w for w in top if w["max_six_m"] > 1e-3]
    fail = [w for w in W if w["max_six_m"] > 1e-3 or not w["top1_same"]]
    assert len(fail) == sum(not w["pass"] for w in W)
    rows = sum(w["rows"] for w in W)
    print("CAUSE", seg.name, "FOUND" if not out else "NOT_FOUND", json.dumps({"seed": v["seed"], "hosts": v["hosts"], "windows_with_n1": len(W), "above_1e-4_or_top1": sum(max(w["max_64_m"], w["max_six_m"]) > 1e-4 or not w["top1_same"] for w in W),
          "only_above_1e-3": len(over) - len(both), "only_top1": len(top) - len(both), "both": len(both), "not_passed": len(fail), "last_batch_rows_not_passed": sum(w["last_batch_rows"] for w in fail), "rows": rows,
          "max_full_batches_m": max([max(w["full_batches_max_64_m"], w["full_batches_max_six_m"]) for w in W], default=0.0), "last_batch_128_windows": eq128[0], "of_these_differ": eq128[1]}, sort_keys=True))
    for k, t in out: print("CAUSE_UNKNOWN", seg.name, "ordinal", k, t)
    bad += bool(out)
sys.exit(4 if bad else 0)
