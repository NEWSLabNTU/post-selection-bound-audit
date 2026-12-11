# CL447 supplement 14: read-only status of the rehearsal
nvidia-smi -L
R=/mnt/evo/thsxw/cl447_s14_rehearsal
for i in $(seq 1 27); do test -e $R/log/state && break; sleep 10; done
date -Iseconds
echo "state=$(cat $R/log/state 2>/dev/null) start=$(cat $R/log/start) finished=$(cat $R/log/finished 2>/dev/null)"
cd $R/log
for f in *; do echo "--- $f"; tail -c 1100 "$f"; echo; done
for d in pipe self; do test -d $R/$d/run || continue; echo "##### $d/run"; cd $R/$d/run; for f in state *.rc *.stderr accept.stdout ties.stdout inputs.stdout product_after.txt; do test -f "$f" && { echo "--- $f"; tail -c 1500 "$f"; echo; }; done; done
