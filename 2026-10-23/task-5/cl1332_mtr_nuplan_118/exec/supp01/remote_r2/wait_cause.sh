nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read-only: waits until both cause runs have ended or one has stopped, at most 50 minutes, then reads their state
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
for i in $(seq 1 50); do
  n=$(cat $P/cause_full_s07/RUN.log $P/cause_full_s06/RUN.log | grep -c CAUSE_END)
  if [ $n -ge 2 ]; then echo BOTH_ENDED; break; fi
  if cat $P/cause_full_s07/RUN.log $P/cause_full_s06/RUN.log | grep -q 'CAUSE_END.*STOPPED'; then echo ONE_STOPPED; break; fi
  sleep 60
done
date -Is
uptime
ps -u thsxw -o pid,etime,rss,args --sort=pid | grep -E 'diag_full|plan_cause|merge_cause' | grep -v grep | cut -c1-120
for s in s07 s06; do
  cd $P/cause_full_$s || continue
  echo "== $s"
  cat RUN.log
  for f in PART_*.out; do [ -f "$f" ] && echo "-- $f" && tail -n 3 "$f" | cut -c1-200; done
  for f in PART_*.err; do grep -vE 'UserWarning|IntTensor' "$f" | head -n 6 | cut -c1-300; done
  [ -f MERGE.out ] && cat MERGE.out
  [ -f JUDGE_FULL.out ] && cat JUDGE_FULL.out
  [ -f DIAG64_FULL.json ] && sha256sum *
done
echo READ_DONE
