R=/home/thsxw/cl436_womd_reader
T=$R/t11
for i in $(seq 1 1060); do
  test -e $T/STOP && break
  test -e $T/DONE && break
  grep -q "start formal_run" $R/t11.log && break
  ps -u "$(id -un)" -o args | grep -F "tests_s11/master11.sh" | grep -v grep > /dev/null || { echo "master process absent"; break; }
  sleep 10
done
date -Ins
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo "== master log"
cat $R/t11.log
echo "== outputs"
for n in formal_cohort capacity_before_run; do test -e $T/out/$n.txt && { echo "-- $n"; tail -n 6 $T/out/$n.txt | cut -c1-500; tail -n 6 $T/out/$n.err | cut -c1-300; }; done
echo "== capacity now"
df -B1 --output=avail,target /mnt/evo /home; grep MemAvailable /proc/meminfo
