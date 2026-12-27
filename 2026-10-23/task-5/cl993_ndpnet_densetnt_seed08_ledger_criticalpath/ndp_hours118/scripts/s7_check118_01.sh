nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# S7 pre-check on 118 (12-11, coordinator task 3: check disk and environment before any write).
# Read-only: writes nothing, sends no signal, starts nothing on a GPU (python imports below make no CUDA call).
echo "=== compute apps"; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
echo "=== time $(date --iso-8601=seconds) nproc $(nproc) load $(cat /proc/loadavg)"
free -b | head -2
echo "=== df"; df -B1 / /home /mnt/renegade
R=/home/thsxw/ndpnet_womd_prep_20261202
echo "=== NDPNet 08 supervisor.log"; tail -3 "$R/formal_08/supervisor.log"
echo "=== NDPNet 08 last update"; tail -c 65536 "$R/formal_08/20261008.log" | grep ADAMW_UPDATED | tail -1 | cut -c1-200
stat -c '%y %n' "$R/formal_08/20261008.log"
echo "=== NDPNet 06 checkpoint folder"; ls -la --time-style=full-iso "$R/formal_06_07/20261006/"
echo "--- training_config.json"; cat "$R/formal_06_07/20261006/training_config.json"; echo
N=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
echo "=== native inputs $N"; ls -la --time-style=full-iso "$N" | head -8
sha256sum "$N/windows.jsonl"
echo "payload files $(find "$N/payloads" -maxdepth 1 -name '*.pb.gz' | wc -l)"
du -sb "$N"
L=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203
echo "=== NAS project folder"; ls -la --time-style=full-iso "$L" 2>&1 | head -12
V=/home/thsxw/cl820/cl823/venv
echo "=== venv $V"; ls -la "$V/bin/" | grep -E ' python' | head -4
"$V/bin/python" -B - <<'PY'
import importlib, sys
print('PY', sys.version.split()[0], sys.executable)
for m in ['numpy', 'torch', 'torch_geometric', 'pytorch_lightning', 'torchmetrics', 'torch_cluster', 'torch_scatter',
          'shapely', 'google.protobuf', 'waymo_open_dataset', 'tqdm', 'torchvision']:
    try:
        mod = importlib.import_module(m)
        print('IMPORT', m, getattr(mod, '__version__', '?'), getattr(mod, '__file__', '?'))
    except Exception as e:
        print('IMPORT_FAIL', m, type(e).__name__, str(e)[:200])
PY
echo "=== /home/thsxw"; ls -la --time-style=+%m-%d_%H:%M /home/thsxw | head -40
echo "=== /mnt/renegade/thsxw"; ls -la --time-style=+%m-%d_%H:%M /mnt/renegade/thsxw | head -30
echo "=== python processes of thsxw"; ps -u thsxw -o pid,etime,pcpu,rss,args | grep -E 'python' | grep -v grep | cut -c1-250
echo "=== end $(date --iso-8601=seconds)"
