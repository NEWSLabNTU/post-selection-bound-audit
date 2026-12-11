R=/home/thsxw/cl436_womd_reader
for i in $(seq 1 1060); do
  test -e $R/t33s/STOP && break
  test -e $R/t33s/PART2_DONE && break
  ps -u "$(id -un)" -o args | grep -F "tests_s12/master33.sh" | grep -v grep > /dev/null || { echo "master absent"; break; }
  sleep 10
done
date -Ins
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo "== master log"
cat $R/t33.log
echo "== summaries"
for f in $R/t33/out/*.txt $R/t33s/out/*.txt; do
  test -e $f || continue
  echo "-- ${f#$R/}"
  grep -E "^## .*compared|^FAIL|^note files|^note against|^note counts|NOT EVALUATED|^note S1 files" $f | cut -c1-900
done
echo "== stop"
test -e $R/t33s/STOP && { cat $R/t33s/STOP; n=$(cut -d: -f1 $R/t33s/STOP); for d in t33 t33s; do test -e $R/$d/out/$n.err && tail -n 25 $R/$d/out/$n.err; test -e $R/$d/out/$n.txt && tail -n 25 $R/$d/out/$n.txt | cut -c1-700; done; }
echo "== dev32 master"
tail -n 4 $R/t11.log
echo "== end"
