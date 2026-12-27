nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# CL1017-06 step 0, read-only on 118: GPU1 state, DenseTNT 08 latest epoch (before reading), the venv, the DenseTNT
# sources of the 118 training (run03) and the 06 weight, native_v1 on renegade, free space. No write, no signal.
echo "NOW $(date -Is)"
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
D8=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0
echo "EPOCH08_BEFORE $(grep '"epoch"' "$D8/formal_20261008.log" | tail -1)"
stat -c 'EPOCH08_LOG_MTIME %y' "$D8/formal_20261008.log"
ps -o pid=,etime=,pcpu= -p 704273,704281
PY=/home/thsxw/cl820/cl823/venv/bin/python
"$PY" -B - <<'PYEOF'
import sys, importlib
print('PYTHON', sys.version.split()[0], sys.executable)
for m in ('numpy', 'torch', 'google.protobuf', 'yaml', 'Cython'):
    try:
        mod = importlib.import_module(m)
        print('PKG', m, getattr(mod, '__version__', '?'), getattr(mod, '__file__', ''))
    except Exception as e:
        print('PKG', m, 'MISSING', type(e).__name__, e)
import torch
print('TORCH_CUDA', torch.version.cuda, 'cudnn', torch.backends.cudnn.version())
PYEOF
R3=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03/densetnt/formal
echo "--- run03 densetnt/formal files"
(cd "$R3" && find . -type f ! -path '*/__pycache__/*' -print0 | sort -z | xargs -0 sha256sum)
S=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007
echo "--- 06 weight and receipt"
ls -l "$S/formal_20261006/"
sha256sum "$S/formal_20261006/last.pt"
cat "$S/formal_20261006.complete.json"; echo
N=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
echo "--- native_v1"
ls -la "$N" | head -20
sha256sum "$N/windows.jsonl"
echo "--- free space"
df -B1 /home /mnt/renegade
echo "--- S7 folder (kept)"
du -sb /home/thsxw/ndp_hours118_20261211
ls /home/thsxw | head -40
echo "END $(date -Is)"
