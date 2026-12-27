nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read-only: waits until both seeds have their plan and the first part is over (or a run has ended), at most 50 minutes
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
for i in $(seq 1 100); do
  n=0
  for s in s07 s06; do
    if grep -q CAUSE_END $P/cause_full_$s/RUN.log || [ -f $P/cause_full_$s/DIAG64_PART_00.json ]; then n=$((n+1)); fi
  done
  [ $n -eq 2 ] && break
  sleep 30
done
date -Is
for s in s07 s06; do
  cd $P/cause_full_$s || continue
  echo "== $s"
  cat RUN.log
  grep -E '^(COUNT|MARGIN|PLAN|NO_)' PLAN.out | cut -c1-420
  cat PLAN.err
  [ -f ORDER.txt ] && cat ORDER.txt && sha256sum PLAN.json ORDER.txt
  for f in PART_*.out PART_*.err; do [ -s "$f" ] && echo "-- $f" && tail -n 4 "$f" | cut -c1-300; done
done
echo READ_DONE
