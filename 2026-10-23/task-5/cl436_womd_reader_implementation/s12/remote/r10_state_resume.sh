# CL436 supplement 12 after CL530, read-only: both sequences' state. Paths inside this task's directory on 241 only.
R=/home/thsxw/cl436_womd_reader
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins
echo "== markers"
for p in t11/DONE t11/STOP t33/DONE t33s/PART2_DONE t33s/DONE t33s/STOP; do if test -e $R/$p; then echo "present $p $(cat $R/$p | head -c 300)"; else echo "absent $p"; fi; done
echo "== processes"
ps -u "$(id -un)" -o pid,etimes,ni,rss,args | grep -E "tests_s11|tests_s12|standin[.]|womdr[.]entry" | grep -v grep | cut -c1-260
echo "== dev33 master log, steps"
grep -E " (start|end) |^STOP|^== part|all steps" $R/t33.log
echo "== dev32 master log, last lines"
tail -n 4 $R/t11.log
echo "== finished steps of dev33"
for f in $R/t33/out/*.txt $R/t33s/out/*.txt; do
  test -e $f || continue
  echo "-- ${f#$R/} $(sha256sum $f | cut -c1-64)"
  grep -E "^## .*compared|^FAIL|^note against|^note files|^note counts|NOT EVALUATED|^note S1 files" $f | cut -c1-800
done
echo "== error streams that are not empty"
for f in $R/t33/out/*.err $R/t33s/out/*.err; do
  test -s $f || continue
  echo "-- ${f#$R/}"
  tail -n 5 $f | cut -c1-300
done
echo "== capacity"
df -B1 --output=avail,target /mnt/evo /home
grep MemAvailable /proc/meminfo
echo "== script digests now"
for d in tests_s11 tests_s12; do (cd $R/$d && sha256sum -c --quiet TESTS.sha256 && echo "unchanged $d"); done
echo "== end"
