# CL436 supplement 12, read-only: is the supplement 11 run on dev32 under way, and where is it.
R=/home/thsxw/cl436_womd_reader
T=$R/t11
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins
echo "== markers"
for m in DONE STOP; do if test -e $T/$m; then echo "present $m: $(cat $T/$m)"; else echo "absent $m"; fi; done
echo "== processes of this run"
ps -u "$(id -un)" -o pid,etime,ni,rss,args | grep -E "tests_s11/(master11|m_cohort|m_run|m_timed|t_check11)" | grep -v grep | cut -c1-260
echo "== master log"
cat $R/t11.log
echo "== capacity"
df -B1 --output=avail,target /mnt/evo /home
grep MemAvailable /proc/meminfo
echo "== names that supplement 12 would use"
for p in dev_33 t33 t12 tests_s12 harness_33; do if test -e $R/$p; then echo "present $p"; else echo "absent $p"; fi; done
echo "== end"
