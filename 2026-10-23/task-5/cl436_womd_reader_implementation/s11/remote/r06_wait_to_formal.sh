R=/home/thsxw/cl436_womd_reader
T=$R/t11
for i in $(seq 1 350); do
  test -e $T/STOP && break
  test -e $T/DONE && break
  grep -q "start formal_cohort" $R/t11.log && break
  ps -u "$(id -un)" -o args | grep -F "tests_s11/master11.sh" | grep -v grep > /dev/null || { echo "master process absent"; break; }
  sleep 10
done
date -Ins
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo "== master log"
cat $R/t11.log
echo "== step outputs"
for f in $T/out/*.txt; do echo "-- $(basename $f)"; grep -E "^## .*compared|^FAIL|^note|totals|\"rc\"|bytes" $f | head -40 | cut -c1-700; done
echo "== error streams of failed steps"
test -e $T/STOP && { n=$(cut -d: -f1 $T/STOP); tail -n 30 $T/out/$n.err 2>/dev/null; tail -n 12 $T/out/$n.txt 2>/dev/null | cut -c1-600; }
echo "== capacity now"
df -B1 --output=avail,target /mnt/evo /home; grep MemAvailable /proc/meminfo
