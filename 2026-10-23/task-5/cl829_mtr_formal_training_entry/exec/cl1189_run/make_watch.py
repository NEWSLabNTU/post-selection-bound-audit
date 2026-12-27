from pathlib import Path
c = Path("check_cause.py").read_text(encoding="utf-8")
r = '''# read-only, 241: every stop or end since SINCE in the logs of this line (whole logs, not the last lines), the twin, both cards, and the cause check of CL1189 on each verified zero segment
echo "READ_START $(date -Iseconds)"; R=/home/thsxw/mtr_formal_241/cl1138_gpu1; SINCE=2026-12-14T14:18
for f in run_s06/queue.log run_s06_gpu0/queue.log run_s06_gpu1b/queue.log pos06/rows.log pos06/pad3_job.log; do
  awk -v s=$SINCE '$1>=s || /^RUN_.*_END/' $R/$f | grep -E 'ZQ_(STOP|SPACE_LOW|NO_ROW|DONE)|ZERO_CHECK_FAILED|ZQ_STEP_END 06_order_certificate|PQ_(STOP|DONE)|W3_(END|STOP)|ZQ_ROW_DONE' | cut -c1-420 | sed "s#^#EV $f #"
  echo "LAST $f $(tail -n 1 $R/$f | cut -c1-200)"; done
/usr/bin/python3 -I -B - $R/run_s06/ledgers/06_order_certificate/LEDGER.jsonl $R/out/s06_ordercert/ledger/w <<'P'
import json, os, sys, time
t = [(os.stat(os.path.join(sys.argv[2], os.path.basename(r["file"]))).st_mtime, r["n_actions"]) for r in (json.loads(x) for x in open(sys.argv[1]) if x.endswith("}\\n"))]
now, done = time.time(), sum(a for _, a in t)
for lo in (14 * 60 + 20, None):
    s = time.mktime(time.strptime("2026-12-14 14:20", "%Y-%m-%d %H:%M")) if lo else now - 1500
    r = max(1e-9, sum(a for m, a in t if m > s) / (now - s)); print("TWIN %d of 148468 actions, %s %.2f per s, end %s" % (done, "since 14:20" if lo else "last 25 min", r, time.strftime("%m-%d %H:%M", time.localtime(now + (148468 - done) / r))))
P
for f in $(ls -t $R/run_s06_gpu1b/logs/06_seg_*[0-9].log $R/run_s06/logs/06_seg_*[0-9].log $R/pos06/run/logs/06__*.log 2>/dev/null | head -n 3); do echo "-- $(basename $f) $(grep -E '^NOISE_(PROGRESS|END)' $f | tail -n 1 | cut -c1-260)"; done
[ -f $R/run_s06/STOP_ALL ] && echo "EV STOP_ALL there"
S=$(for d in $R/out/s06_zero/zero/seg_*; do [ -f $d/SEG_VERIFIED.json ] && echo $d; done); [ -n "$S" ] && /usr/bin/python3 -I -B - $S <<'C'
CODE
C
ls $R/pos06/run/out 2>/dev/null | head -n 3; ls -d $R/out/s06_curves/amp3_3p0m/seg_* 2>/dev/null | wc -l | sed 's/^/ROWS_PLACED /'
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader; df -B1 --output=avail,target /home | tail -n 1; echo "READ_END $(date -Iseconds)"
'''.replace("CODE\n", c)
Path("read_241_w2.sh").write_bytes(r.encode())
w = Path("../cl1182_run/watch_cl1182.sh").read_text(encoding="utf-8")
i = w.index("  PYTHONIOENCODING"); j = w.index("nap 20\n")
w = w[:i] + '''  PYTHONIOENCODING=utf-8:backslashreplace python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script $X/cl1189_run/read_241_w2.sh --timeout 60 > $f 2>&1
  if grep -q '^READ_END' $f; then n=1; echo "241 $s"; grep -E '^(TWIN|-- |CAUSE|EV|ROWS_PLACED)' $f | cut -c1-420; end=$(grep -E '^EV .*(ZQ_STOP|PQ_|W3_|ZERO_CHECK_FAILED|SPACE_LOW|STOP_ALL|ZQ_STEP_END 06_order|ZQ_NO_ROW|ZQ_DONE)|NOT_FOUND|CAUSE_(UNKNOWN|REFUSED)' $f); fi; ''' + w[j:]
w = w.replace("cl1182_run/records", "cl1189_run/records").replace('"2026-12-14T13:27"', '"2026-12-14T14:14"').replace("watch_cl1182.sh FIRST_WAIT", "watch_cl1189.sh FIRST_WAIT").replace("cl1182_run", "cl1189_run")
Path("watch_cl1189.sh").write_bytes(w.encode())
