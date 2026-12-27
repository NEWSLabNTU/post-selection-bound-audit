nvidia-smi --query-gpu=index,name,uuid,memory.used,memory.total,utilization.gpu,driver_version --format=csv,noheader
# S7 pre-check 03 on 118 (12-11): CPU allowance, NDPNet source digests (to compare with the 133 preparation manifest),
# deps versions. Read-only: writes nothing, sends no signal; the python below imports packages and makes no CUDA call.
R=/home/thsxw/ndpnet_womd_prep_20261202
V=/home/thsxw/cl820/cl823/venv
echo "=== cpu"; echo "processors $(grep -c ^processor /proc/cpuinfo) nproc $(nproc)"
lscpu | grep -E '^(CPU\(s\)|Model name|Thread\(s\) per core|Core\(s\) per socket|Socket\(s\)|NUMA node\(s\)):'
echo "self $(grep Cpus_allowed_list /proc/self/status)"
for p in 3603293 704281; do echo "pid $p $(grep Cpus_allowed_list /proc/$p/status 2>&1)"; done
cat /proc/self/cgroup
cg=$(awk -F: '$1=="0"{print $3}' /proc/self/cgroup)
d="$cg"; for i in 1 2 3 4; do echo "cg $d cpu.max=$(cat /sys/fs/cgroup$d/cpu.max 2>&1) cpuset=$(cat /sys/fs/cgroup$d/cpuset.cpus.effective 2>&1)"; d=$(dirname "$d"); done
echo "load $(cat /proc/loadavg)"
echo "=== R tree"; ls -la --time-style=+%m-%d_%H:%M "$R/ndpnet" "$R/shared"
echo "--- formal"; ls -la --time-style=+%m-%d_%H:%M "$R/ndpnet/formal"
echo "--- executor count $(find "$R/ndpnet/executor" -type f | wc -l)"
echo "=== sha (same suffix set as the 133 manifest)"
cd "$R" && find ndpnet shared -type f \( -name '*.py' -o -name '*.pyx' -o -name '*.yaml' -o -name '*.so' -o -name '*.pb' -o -name '*.sh' \) -not -path '*/__pycache__/*' -print0 | sort -z | xargs -0 sha256sum
echo "=== deps"; ls "$R/deps"; du -sb "$R/deps"
echo "=== versions with PYTHONPATH=$R/deps"
cd /tmp && PYTHONPATH="$R/deps" PYTHONDONTWRITEBYTECODE=1 "$V/bin/python" -B - <<'PY'
import importlib.metadata as md
import torch, torch_geometric, torch_scatter, torch_cluster
for n in ['torch', 'torch-geometric', 'torch-cluster', 'torch-scatter', 'pytorch-lightning', 'numpy', 'protobuf', 'shapely']:
    try:
        print('VERSION', n, md.version(n))
    except Exception as e:
        print('VERSION_FAIL', n, type(e).__name__, e)
print('FILES', torch_geometric.__file__, torch_scatter.__file__, torch_cluster.__file__)
print('CUDA_BUILD', torch.version.cuda)
PY
echo "=== /home/thsxw/ndpnet_densetnt_evalprep_20261203"; ls -la --time-style=+%m-%d_%H:%M /home/thsxw/ndpnet_densetnt_evalprep_20261203
echo "=== end $(date --iso-8601=seconds)"
