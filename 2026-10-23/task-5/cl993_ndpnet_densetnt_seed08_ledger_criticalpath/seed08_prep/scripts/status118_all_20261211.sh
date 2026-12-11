nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# Read-only status of every NDPNet/DenseTNT training on 118 (12-11, for the server-work list). Writes nothing, sends no signal.
R=/home/thsxw/ndpnet_womd_prep_20261202
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202
echo "=== compute apps"; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
echo "=== time $(date --iso-8601=seconds) boot $(cat /proc/sys/kernel/random/boot_id)"
echo "=== ps thsxw python"; ps -u thsxw -o pid,ppid,lstart,etime,pcpu,rss,args | grep -E 'PID|python|bash .*(run|wait|supervis)' | grep -v grep | cut -c1-320
for O in "$R/formal_06_07" "$R/formal_08"; do
  echo "=== NDPNet $O"; ls -la --time-style=full-iso "$O" 2>&1 | head -30
  echo "--- supervisor.log tail"; tail -6 "$O/supervisor.log" 2>&1 | cut -c1-400
  for s in 20261007 20261008; do
    test -e "$O/$s.log" || continue
    echo "--- $s.log: last ADAMW_UPDATED"; tail -c 65536 "$O/$s.log" | grep ADAMW_UPDATED | tail -1 | cut -c1-300
    echo "--- $s.log mtime $(stat -c %y "$O/$s.log")"
    echo "--- $s.log tail"; tail -c 900 "$O/$s.log"
    echo; echo "--- $s gpu_memory epoch_end count $(grep -c epoch_end "$O/$s/gpu_memory.jsonl" 2>/dev/null)"
    ls -la --time-style=full-iso "$O/$s" 2>&1 | grep -E 'ckpt|complete|json' | head -12
  done
done
echo "=== DenseTNT runs under $D"; ls -la --time-style=full-iso "$D" 2>&1 | head -40
for f in "$D"/*/formal_supervisor.log "$D"/*/formal_*.complete.json; do test -e "$f" && { echo "--- $f"; tail -3 "$f" | cut -c1-400; }; done
for f in "$D"/*/formal_2026100*.log; do test -e "$f" && { echo "--- $f mtime $(stat -c %y "$f")"; tail -2 "$f" | cut -c1-300; }; done
echo "=== df"; df -B1 / /mnt/renegade
