# CL436 supplement 12, read-only wait: the first arms stage at formal scale (dev32), where the frozen 12 GiB limit applies.
# Returns when it has ended, on a STOP, when that master is gone, or after about three hours.
R=/home/thsxw/cl436_womd_reader
M=$R/t11/runs/formal/marks_20261006.jsonl
for i in $(seq 1 1060); do
  test -e $R/t11/STOP && break
  test -e $R/t11/DONE && break
  test -e $R/t33s/STOP && break
  test -e $M && grep '"arms.run"' $M | grep -q '"end"' && break
  ps -u "$(id -un)" -o args | grep -F "tests_s11/master11.sh" | grep -v grep > /dev/null || { echo "dev32 master absent"; break; }
  sleep 10
done
date -Ins
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo "== markers"
for p in t11/DONE t11/STOP t33/DONE t33s/PART2_DONE t33s/DONE t33s/STOP; do if test -e $R/$p; then echo "present $p $(cat $R/$p | head -c 300)"; else echo "absent $p"; fi; done
echo "== dev32 master"
tail -n 5 $R/t11.log
echo "== marks of the first seed"
test -e $M && cat $M
echo "== processes"
ps -u "$(id -un)" -o pid,etimes,rss,args | grep -E "tests_s11|tests_s12" | grep -v grep | cut -c1-220
echo "== dev33 master"
grep -E " (start|end) |^STOP" $R/t33.log | tail -n 12
echo "== end"
