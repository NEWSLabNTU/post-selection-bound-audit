# On the PC, reading only, one turn every STEP s: 241, then 133, then 139, 20 s apart. Ends, so that the session reports: 133 writes KEEP_STOP or a flag after 11:55, 139 writes a flag, 241's twin or a row
# of 241 ends in a stop, the twin is done, or UNTIL. A host without an answer is asked again at the next turn only; 3 turns in a row without any host end it.
# CL1182: also the zero instances of 241 (a stop, the end of 241g0 by its waiting limit) and the eight rows.
# usage: watch_cl1182.sh FIRST_WAIT STEP "YYYY-MM-DD HH:MM"
cd "D:/Codex/2026-10-23/task-5"; X=cl829_mtr_formal_training_entry/exec; W=$X/cl1172_pos06; nap() { read -t "$1" < <(sleep "$1") || true; }
until=$(date -d "$3" +%s); miss=0; nap "$1"; BAD=' SQ_(STOP|GAVE_UP|NAS_SLOW|NAS_DOWN|SPACE_LOW|CLAIM_AGAIN|FILE_ERROR|DONE) ?| KEEP_(STOP|DONE|PAUSE|REFUSED)'
while :; do s=$(date +%m%d_%H%M); n=0; f=$X/cl1182_run/records/w_241_$s.txt; end=
  PYTHONIOENCODING=utf-8:backslashreplace python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script $W/read_241_w.sh --timeout 60 > $f 2>&1
  if grep -q '^READ_END' $f; then n=1; echo "241 $s $(grep -E '^TWIN' $f | cut -c1-200) $(grep '^POS ' $f | tail -n 1 | cut -c1-160)"; end=$(grep -E '^(Q_|POS )' $f | awk '$2>="2026-12-14T13:27"' | grep -E 'ZQ_STOP|PQ_STOP|PQ_DONE rows|ZQ_SPACE_LOW|ZERO_CHECK_FAILED|ZQ_STEP_END 06_order_certificate|ZQ_NO_ROW|ZQ_DONE'); fi; nap 20
  for h in 133 139; do g=$X/cl1182_run/records/w_${h}_$s.txt; timeout 100 ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.$h "P=/mnt/wd/thsxw; [ -d \$P/thsxw_mtr_womd_share_pkg_20261212 ] || P=/var/tmp; cd \$P/thsxw_mtr_womd_share_pkg_20261212 && cat keep_share_133.log 2>/dev/null; tail -n 60 queue.log | cut -c1-330; nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader | sed 's/^/CARD /'; echo READ_END" > $g 2>&1
    if grep -q '^READ_END' $g; then n=$((n+1)); echo "$h $s $(grep -E ' SQ_(COMPUTED|CLAIMED)' $g | tail -n 2 | cut -c1-150 | tr '\n' ' ') $(grep '^CARD' $g)"; m=$(awk '$1>="2026-12-14T13:27"' $g | grep -E "$BAD"); [ -n "$m" ] && end="$end $h: $m"; fi; nap 15; done
  [ -n "$end" ] && { echo "WATCH_END $end" | cut -c1-1500; exit; }
  [ $n = 0 ] && miss=$((miss+1)) || miss=0; [ $miss -ge 3 ] && { echo "WATCH_END no host answered 3 times"; exit; }
  [ "$(date +%s)" -ge "$until" ] && { echo "WATCH_END time"; exit; }; nap "$2"; done
