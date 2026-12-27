# On the PC, reading only: 241 (read_241_r3.sh through ssh_log.py) every STEP s, 139 (read_hosts_r1.sh) every fourth time. Ends, so that the session reports, when the run of seed 06 writes
# an end of the 32-window check, a stop or its end line; when 139 shows a flag or finished its rows; or at UNTIL. A host without an answer is asked again at the next turn only; 3 misses in a row end it.
# usage: watch_cl1166.sh FIRST_WAIT STEP "YYYY-MM-DD HH:MM" WORD      (WORD: the step whose end is waited for, e.g. 06_cert32 or 06_order_certificate)
cd "D:/Codex/2026-10-23/task-5"; X=cl829_mtr_formal_training_entry/exec/cl1138_gpu1; nap() { read -t "$1" < <(sleep "$1") || true; }
until=$(date -d "$3" +%s); k=0; miss=0; nap "$1"
while :; do k=$((k+1)); f=$X/records/watch1166_241_$(date +%m%d_%H%M).txt
  PYTHONIOENCODING=utf-8:backslashreplace python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script $X/read_241_r3.sh --timeout 60 > $f 2>&1
  if grep -q '^READ_END' $f; then miss=0; m=$(awk '/^== run_s06$/{a=1;next} /^== /{a=0} a && $1>="2026-12-14T11:23"' $f | grep -E "ZQ_STEP_END $4 |ZQ_STOP|ZQ_NO_ROW|ZQ_DONE" ; awk '/^== run_s06$/{a=1;next} /^== /{a=0} a' $f | grep '^RUN_241_END' | grep -v '07:21:30')
    [ -n "$m" ] && { echo "WATCH_END 241 $f"; echo "$m" | cut -c1-600; exit; }; echo "ok 241 $(date +%H:%M) $(grep -E '^windows|^CERT32_RATE' $f | tr '\n' ' ')"
  else miss=$((miss+1)); echo "MISS 241 $(date +%H:%M)"; [ $miss -ge 3 ] && { echo "WATCH_END 241 did not answer 3 times"; exit; }; fi
  if [ $((k % 4)) = 0 ]; then nap 20; g=$X/records/watch1166_139_$(date +%m%d_%H%M).txt; timeout 100 ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.139 'bash -s' < $X/read_hosts_r1.sh > $g 2>&1
    grep -qE '^FLAGGED [1-9]| SQ_DONE ' $g && { echo "WATCH_END 139 $g"; grep -E '^FLAG|SQ_DONE' $g | cut -c1-300; exit; }; echo "ok 139 $(date +%H:%M) $(grep '^Q ' $g | tail -n 1 | cut -c1-150)"; fi
  [ "$(date +%s)" -ge "$until" ] && { echo "WATCH_END time"; exit; }; nap "$2"; done
