# read-only, 241: every stop or end since SINCE in the logs of this line (whole logs, not the last lines), the twin, both cards, and the cause check of CL1189 on each verified zero segment
echo "READ_START $(date -Iseconds)"; R=/home/thsxw/mtr_formal_241/cl1138_gpu1; SINCE=2026-12-14T17:49
for f in run_s06/queue.log run_s06_gpu0/queue.log run_s06_gpu1b/queue.log pos06/rows.log pos06/pad3_job.log pos06/zero_g0.log pos06/release_g1.log pos06/last_row.log pos06/pad_r2_job.log s08_share/share.log s08/wait.log s08/run_s08/queue.log; do [ -f $R/$f ] || continue
  awk -v s=$SINCE '$1>=s || /^RUN_.*_END/' $R/$f | grep -E 'ZQ_(STOP|SPACE_LOW|NO_ROW|DONE)|ZERO_CHECK_FAILED|ZQ_STEP_END 06_order_certificate|PQ_(STOP|DONE)|W3_(END|STOP|RUN)|G0_(HOLD|STARTED|DONE|STOP)|RG_(RELEASED|STOP)|LR_(TAKEN|GO|STARTED|STOP|END)|W4_(RUN|END|STOP|LEFT)|SH_(ROWS|FAILED|END|LIMIT)| W_|S08_|ZQ_ROW_DONE' | cut -c1-420 | sed "s#^#EV $f #"
  echo "LAST $f $(tail -n 1 $R/$f | cut -c1-200)"; done
/usr/bin/python3 -I -B - $R/run_s06/ledgers/06_order_certificate/LEDGER.jsonl $R/out/s06_ordercert/ledger/w <<'P'
import json, os, sys, time
t = [(os.stat(os.path.join(sys.argv[2], os.path.basename(r["file"]))).st_mtime, r["n_actions"]) for r in (json.loads(x) for x in open(sys.argv[1]) if x.endswith("}\n"))]
now, done = time.time(), sum(a for _, a in t)
for lo in (14 * 60 + 20, None):
    s = time.mktime(time.strptime("2026-12-14 14:20", "%Y-%m-%d %H:%M")) if lo else now - 1500
    r = max(1e-9, sum(a for m, a in t if m > s) / (now - s)); print("TWIN %d of 148468 actions, %s %.2f per s, end %s" % (done, "since 14:20" if lo else "last 25 min", r, time.strftime("%m-%d %H:%M", time.localtime(now + (148468 - done) / r))))
P
for f in $(ls -t $R/run_s06_gpu1b/logs/06_seg_*[0-9].log $R/run_s06/logs/06_seg_*[0-9].log $R/run_s06_gpu0/logs/06_seg_*[0-9].log $R/pos06/run/logs/06__*.log 2>/dev/null | head -n 3); do echo "-- $(basename $f) $(grep -E '^NOISE_(PROGRESS|END)' $f | tail -n 1 | cut -c1-260)"; done
[ -f $R/run_s06/STOP_ALL ] && echo "EV STOP_ALL there"
S=$(for d in $R/out/s06_zero/zero/seg_*; do [ -f $d/SEG_VERIFIED.json ] && echo $d; done); [ -n "$S" ] && /usr/bin/python3 -I -B - $S <<'C'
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
C
ls $R/pos06/run/out 2>/dev/null | head -n 3; ls -d $R/out/s06_curves/amp3_3p0m/seg_* 2>/dev/null | wc -l | sed 's/^/ROWS_PLACED /'
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader; df -B1 --output=avail,target /home | tail -n 1; echo "READ_END $(date -Iseconds)"
