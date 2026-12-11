nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# Read-only status of the NDPNet 20261008 waiter and run on 118 (for the readings after the deploy). Writes nothing.
R=/home/thsxw/ndpnet_womd_prep_20261202
L=$R/seed08_launcher
O=$R/formal_08
echo "=== compute apps"; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo "=== time $(date --iso-8601=seconds) boot $(cat /proc/sys/kernel/random/boot_id)"
echo "=== waiter.log"; cat "$L/state/waiter.log" 2>&1 | cut -c1-1500
echo "=== waiter.out"; tail -20 "$L/state/waiter.out" 2>&1
echo "=== ps"; ps -u thsxw -o pid,ppid,sess,lstart,etime,pcpu,rss,args | grep -E 'PID|ndp08_waiter|run_seed08|train_seed' | grep -v grep | cut -c1-300
echo "=== environment of the 20261008 training processes (exists only while they live)"
for p in $(pgrep -u thsxw -f 'train_seed.py .* 20261008 '); do
    echo "pid $p: $(tr '\0' '\n' < /proc/$p/environ 2>/dev/null | grep -E '^(CUDA_VISIBLE_DEVICES|TMPDIR|XDG_CACHE_HOME|TORCH_HOME|MPLCONFIGDIR|PYTHONPATH|OMP_NUM_THREADS)=' | tr '\n' ' ')"
done
echo "=== formal_08"; ls -la --time-style=full-iso "$O" "$O/20261008" 2>&1 | head -40
echo "=== supervisor.log"; tail -5 "$O/supervisor.log" 2>&1
echo "=== first and last ADAMW_UPDATED"; grep -m1 ADAMW_UPDATED "$O/20261008.log" 2>&1 | cut -c1-400; tail -c 65536 "$O/20261008.log" 2>/dev/null | grep ADAMW_UPDATED | tail -1 | cut -c1-400
echo "=== log tail"; tail -c 1500 "$O/20261008.log" 2>&1
echo "=== gpu_memory.jsonl"; cat "$O/20261008/gpu_memory.jsonl" 2>&1 | cut -c1-700
echo "=== df"; df -B1 / /mnt/renegade
echo "=== free"; free -b
