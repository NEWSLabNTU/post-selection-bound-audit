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
