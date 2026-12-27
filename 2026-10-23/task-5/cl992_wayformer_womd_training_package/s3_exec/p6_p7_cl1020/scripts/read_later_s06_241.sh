# read-only: one reading of seed 06's later chain (CL1028 section 5; every 30 minutes)
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv
R=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
W=$R/waiter_s06_later
echo "READING $(date '+%F %T %z')"
nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r q m; do
  u=$(ps -o user:20= -p $q); echo "PROC $q $u $m"
  case "$u" in thsxw*) tr '\0' '\n' < /proc/$q/environ | grep '^PYTORCH' ;; esac
done
grep -E '"kind": "(launch|segment_start|segment_end|done|stop|stopped|failed)"' $W/events.jsonl
echo "SEALED_COUNT $(grep -c '"kind": "segment_end".*"sealed": true' $W/events.jsonl)"
tail -n 1 $W/events.jsonl
for f in $(ls -t $W/console_* | head -n 1); do echo "== $f"; tail -n 4 $f | cut -c1-600; done
for d in $R/sets/s06_*; do [ -e $d/FAILED.json ] && { echo "FAILED_FILE $d"; cat $d/FAILED.json; echo; }; done
df -B1 --output=avail /mnt/evo | tail -n 1
pid=$(sed -n 's/.*"kind": "armed", "pid": \([0-9]*\).*/\1/p' $W/events.jsonl | tail -n 1)
[ -d /proc/$pid ] && echo "WAITER $pid alive" || echo "WAITER $pid gone"
if [ -e $W/EXIT.json ]; then echo "CHAIN_EXIT"; cat $W/EXIT.json; echo; fi
echo "READ_OK"
