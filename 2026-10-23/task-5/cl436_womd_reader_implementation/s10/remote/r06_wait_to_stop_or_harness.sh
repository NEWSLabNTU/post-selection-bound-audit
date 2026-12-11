R=/home/thsxw/cl436_womd_reader
T=$R/t32
for i in $(seq 1 340); do
  test -e $T/STOP && break
  test -e $T/DONE && break
  grep -q "start 14_harness_run" $R/t32.log && break
  ps -u "$(id -un)" -o args | grep -F "tests_32/master.sh" | grep -v grep > /dev/null || { echo "master process absent"; break; }
  sleep 10
done
date -Ins
echo "== master log"
cat $R/t32.log
echo "== step summaries"
for f in $T/out/*.txt; do echo "-- $(basename $f)"; grep -E "^## .*compared [0-9]+, failed|^FAIL|Traceback|Error" $f | head -40; tail -n 2 $f | cut -c1-300; done
