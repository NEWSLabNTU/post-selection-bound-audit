R=/home/thsxw/cl436_womd_reader
T=$R/t32
for i in $(seq 1 1060); do
  test -e $T/STOP && break
  test -e $T/DONE && break
  ps -u "$(id -un)" -o args | grep -F "tests_32/master.sh" | grep -v grep > /dev/null || { echo "master process absent"; break; }
  sleep 10
done
date -Ins
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo "== markers"
for p in $T/DONE $T/STOP; do test -e $p && echo "present $p" || echo "absent $p"; done
echo "== master log"
cat $R/t32.log
echo "== last steps"
for n in 14_harness_run 15_harness 16_packages_after; do f=$T/out/$n.txt; test -e $f || continue; echo "-- $n"; tail -n 25 $f | cut -c1-400; done
test -e $T/harness.time && grep -E "Elapsed|Maximum resident|Exit status" $T/harness.time
