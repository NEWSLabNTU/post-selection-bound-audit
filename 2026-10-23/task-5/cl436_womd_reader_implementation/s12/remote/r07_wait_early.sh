R=/home/thsxw/cl436_womd_reader
for i in $(seq 1 120); do
  test -e $R/t33s/STOP && break
  grep -q "start 05_make_t4a" $R/t33.log && break
  ps -u "$(id -un)" -o args | grep -F "tests_s12/master33.sh" | grep -v grep > /dev/null || { echo "master absent"; break; }
  sleep 5
done
date -Ins
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo "== master log"
cat $R/t33.log
for n in 01_packages_before 02_core 03_pretest 04_boundary; do
  f=$R/t33/out/$n.txt
  test -e $f || continue
  echo "-- $n"
  grep -E "^## .*compared|^FAIL|^note against|Ran 8|^OK$" $f | cut -c1-1500
  tail -n 12 $R/t33/out/$n.err | cut -c1-500
done
