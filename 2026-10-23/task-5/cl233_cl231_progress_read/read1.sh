nvidia-smi
D=/home/thsxw/cl131/policy_real_cl231
echo "=== DATE"; date --iso-8601=seconds
echo "=== 1 own.timing.json"
ls -l --time-style=full-iso $D/logs/own.timing.json
cat $D/logs/own.timing.json; echo "<EOF>"
echo "=== 2 own.stderr tail -n 30"
ls -l --time-style=full-iso $D/logs/own.stderr
tail -n 30 $D/logs/own.stderr; echo "<EOF>"
echo "=== 3 ps"
date --iso-8601=seconds
if ps -p 699474 >/dev/null 2>&1; then ps -o pid,stat,etime,time,%cpu,args -p 699474; else echo "699474 NOT PRESENT"; for f in $D/driver.status $D/run.rc; do echo "--- $f"; ls -l --time-style=full-iso "$f"; cat "$f"; echo "<EOF>"; done; fi
