nvidia-smi
D=/home/thsxw/cl131/policy_real_cl231
echo "=== 3 ps (second)"
date --iso-8601=seconds
if ps -p 699474 >/dev/null 2>&1; then ps -o pid,stat,etime,time,%cpu,args -p 699474; else echo "699474 NOT PRESENT"; for f in $D/driver.status $D/run.rc; do echo "--- $f"; ls -l --time-style=full-iso "$f"; cat "$f"; echo "<EOF>"; done; fi
