nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read-only: waits until seed 06, started after seed 07, has ended, at most 50 minutes, then reads both runs in full
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
for i in $(seq 1 50); do
  if grep -q 'AFTER07_END seed 07 did not' $P/cause_full_s06/AFTER07.log || cat $P/cause_full_s06/RUN_r[23].log 2> /dev/null | grep -qE 'CAUSE_END s06 (JUDGE_EXIT|STOPPED)'; then echo ALL_ENDED; break; fi
  sleep 60
done
date -Is
uptime
free -m | head -n 2
ps -u thsxw -o pid,etime,rss,args --sort=pid | grep -E 'diag_full|plan_cause|merge_cause|after07' | grep -v grep | cut -c1-120
cat $P/cause_full_s06/AFTER07.log
for s in s07 s06; do
  cd $P/cause_full_$s || continue
  echo "== $s"
  cat RUN.log
  for f in RUN_r2.log RUN_r3.log; do [ -f $f ] && echo "-- $f" && cat $f; done
  for f in PART_*.err; do grep -vE 'UserWarning|IntTensor' "$f" | head -n 6 | cut -c1-300; done
  [ -f MERGE.out ] && cat MERGE.out
  [ -f JUDGE_FULL.out ] && cat JUDGE_FULL.out
  [ -f DIAG64_FULL.json ] && find . -maxdepth 1 -type f | sort | xargs sha256sum
done
echo READ_DONE
