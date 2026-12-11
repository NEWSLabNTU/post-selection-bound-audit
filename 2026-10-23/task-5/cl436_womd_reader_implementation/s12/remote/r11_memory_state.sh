# CL436 supplement 12, read-only: state of both sequences, and what the small pre-run measured for the arms stage
# (memory limit inside the frozen arms core). Paths inside this task's directory on 241 only.
R=/home/thsxw/cl436_womd_reader
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins
echo "== markers"
for p in t11/DONE t11/STOP t33/DONE t33s/PART2_DONE t33s/DONE t33s/STOP; do if test -e $R/$p; then echo "present $p"; else echo "absent $p"; fi; done
echo "== processes"
ps -u "$(id -un)" -o pid,etimes,ni,rss,args | grep -E "tests_s11|tests_s12|standin[.]|womdr[.]entry" | grep -v grep | cut -c1-220
echo "== steps"
grep -E " (start|end) " $R/t33.log | tail -n 8
tail -n 2 $R/t11.log
echo "== small pre-run, dev32, RUN.json"
cat $R/t11/runs/smoke/RUN.json
echo
echo "== small pre-run, dev32, arms checks in the seed aggregates"
for s in 20261006 20261007 20261008; do
  grep -n -A6 '"checks"' $R/t11/runs/smoke/run/seed/$s/SEED_AGGREGATES.json | head -24
done
echo "== layout totals"
head -c 700 $R/t11/layout.json | cut -c1-700
echo
echo "== end"
