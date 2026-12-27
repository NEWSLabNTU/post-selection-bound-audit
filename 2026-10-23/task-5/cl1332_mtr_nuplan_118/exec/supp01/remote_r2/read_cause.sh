nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read-only: state of the two cause runs
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
date -Is
uptime
ps -u thsxw -o pid,ppid,etime,rss,args --sort=pid | grep -E 'cause|plan_cause|diag_full|run\.sh' | grep -v grep | cut -c1-150
for s in s07 s06; do
  cd $P/cause_full_$s || continue
  echo "== $s"
  cat RUN.log
  grep -E '^(COUNT|MARGIN|PLAN|NO_)' PLAN.out | cut -c1-420
  cat PLAN.err
  [ -f ORDER.txt ] && cat ORDER.txt && sha256sum PLAN.json ORDER.txt
  for f in PART_*.out; do [ -f "$f" ] && echo "-- $f" && tail -n 3 "$f" | cut -c1-300; done
  for f in PART_*.err; do [ -s "$f" ] && echo "-- $f" && tail -n 4 "$f" | cut -c1-300; done
  [ -f MERGE.out ] && cat MERGE.out
  [ -f JUDGE_FULL.out ] && cat JUDGE_FULL.out
  ls -la --time-style=full-iso | awk '{print $5, $7, $9}' | tail -n +4
done
echo READ_DONE
