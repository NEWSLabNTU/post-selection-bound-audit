B=/mnt/disk1/thsxw/unitraj_av2_v1
# CL441 pass 1 (read-only). Expects B (project root) set above this body.
# Writes nothing on the server. Names matching X are filtered from every listing and pruned from every find.
export PYTHONDONTWRITEBYTECODE=1
X='confirm|seal|truth|womd|waymo'
echo "=== 0 host"
date -Iseconds; hostname; uptime
echo "=== 1 nvidia-smi"
nvidia-smi
nvidia-smi --query-gpu=index,name,uuid,memory.total,memory.used,memory.free,utilization.gpu,compute_mode --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv
echo "--- owners of GPU compute pids (ps; pids from other namespaces may be invisible)"
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid=,user=,lstart=,etime=,args= -p "$p" | cut -c1-260; done
echo "=== 2 cpu / mem / disks"
nproc
lscpu | grep -E '^(Model name|CPU\(s\)|Thread\(s\) per core|Core\(s\) per socket|Socket\(s\)|NUMA node\(s\))'
free -b
lsblk -d -o NAME,ROTA,TYPE,SIZE,TRAN,MODEL
lsblk -o NAME,ROTA,TYPE,SIZE,FSTYPE,MOUNTPOINT
df -B1 -T -x tmpfs -x devtmpfs -x overlay -x squashfs
echo "--- /home"
df -B1 -T /home /home/thsxw
cat /proc/pressure/io 2>/dev/null
echo "=== 3 layout (filtered by X)"
echo "B=$B"
ls -la "$B" | grep -v -i -E "$X"
ls -la "$B/data" | grep -v -i -E "$X"
for d in "$B"/data/*/; do n=$(basename "$d"); echo "$n" | grep -q -i -E "$X" && continue; echo "--- data/$n"; ls -la "$d" | grep -v -i -E "$X" | head -40; echo "entries: $(ls "$d" | wc -l)"; done
echo "--- nuplan-named paths under /mnt and /home/thsxw (maxdepth 4, pruned)"
for r in /mnt /home/thsxw; do find "$r" -maxdepth 4 \( -iname '*confirm*' -o -iname '*seal*' -o -iname '*truth*' -o -iname '*womd*' -o -iname '*waymo*' -o -name '.*' \) -prune -o -iname '*nuplan*' -print 2>/dev/null | head -40; done
echo "--- scenarionet-named / h5-named dirs under /mnt (maxdepth 5, pruned)"
find /mnt -maxdepth 5 \( -iname '*confirm*' -o -iname '*seal*' -o -iname '*truth*' -o -iname '*womd*' -o -iname '*waymo*' -o -name '.*' \) -prune -o -type d \( -iname '*scenarionet*' -o -iname '*h5*' -o -iname '*wayformer*' \) -print 2>/dev/null | head -60
echo "=== 4 env"
ls "$B/env/miniforge3/envs" 2>&1
E="$B/env/miniforge3/envs/unitraj_cu128"
PY="$E/bin/python"
"$PY" -B -c "import sys, torch, numpy, h5py; print(sys.version); print('torch', torch.__version__, 'cuda', torch.version.cuda, 'numpy', numpy.__version__, 'h5py', h5py.__version__)" 2>&1 | tail -3
"$PY" -B -c "import einops; print('einops', einops.__version__)" 2>&1 | tail -1
echo "--- pip list"
"$PY" -B -I -m pip list --format=freeze --disable-pip-version-check --no-cache-dir 2>&1
echo "--- conda-meta"
ls "$E/conda-meta" 2>&1
echo "--- repos"
ls -la "$B/repos" 2>&1 | grep -v -i -E "$X"
U="$B/repos/UniTraj"
git -C "$U" --no-optional-locks rev-parse HEAD 2>&1
ls "$U/unitraj/models/wayformer" 2>&1
( cd "$U/unitraj" 2>/dev/null && sha256sum models/wayformer/*.py datasets/wayformer_dataset.py configs/method/wayformer.yaml models/autobot/autobot.py datasets/base_dataset.py 2>&1 )
echo "--- isolation training copies (names only)"
find "$B" -maxdepth 4 \( -iname '*confirm*' -o -iname '*seal*' -o -iname '*truth*' -o -iname '*womd*' -o -iname '*waymo*' \) -prune -o -type d -name 'UniTraj_*' -print 2>/dev/null | head
echo "=== 5 GPU usage history readable without privileges"
nvidia-smi --query-accounted-apps=gpu_uuid,pid,time,max_memory_usage --format=csv 2>&1 | head -40
echo "--- long-running python processes of all users (start time, elapsed)"
ps -eo user:20,pid,lstart,etime,pcpu,rss,args --sort=start_time | grep -E '[p]ython' | cut -c1-260 | head -60
echo "=== end"; date -Iseconds
