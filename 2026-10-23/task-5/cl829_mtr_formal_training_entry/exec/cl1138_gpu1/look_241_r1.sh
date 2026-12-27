set -u
# Read-only on 241 (READ entry of CL1138: /home/thsxw/mtr_formal_241): where seed 06's environment, checkpoint, inputs and code lie, free space, both cards,
# this account's processes. Names, sizes, link targets and the paths written in the run configuration; no shard and no label opened, nothing written.
M=/home/thsxw/mtr_formal_241; R=$M/throughput06_20261206
echo "LOOK_START $(date -Iseconds) $(hostname)"; [ -e $M/cl1138_gpu1 ] && echo "EXISTS $M/cl1138_gpu1"
df -B1 --output=source,avail,size,target $M | tail -n 1; grep -E ' (/home|/mnt/evo|/home/thsxw/labdrive_home) ' /proc/mounts | cut -d' ' -f1-4 | cut -c1-200
echo "== top"; ls -la $M | awk '{print $1,$5,$9,$10,$11}' | head -60; echo "== throughput06"; ls -la $R | awk '{print $1,$5,$9,$10,$11}'
echo "== recovery16"; ls -la $M/evo_nas_cuda_recovery16/ | awk '{print $1,$5,$9,$10,$11}' | head -40
echo "== code"; find $R/code -maxdepth 2 | head -40; du -sb $R/code 2>/dev/null; du -sb $R/inputs_full_s06_20261209 2>/dev/null
echo "== config paths"; nice -n 19 /usr/bin/python3 -I -S -B - <<'PYEOF'
import hashlib, json
from pathlib import Path
p = Path('/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/MTR_WOMD_S20261006_NAS.json'); raw = p.read_bytes()
print('CONFIG', hashlib.sha256(raw).hexdigest())
def walk(x, at=''):
    if isinstance(x, dict):
        for k, v in x.items(): walk(v, at + '.' + k)
    elif isinstance(x, list):
        for k, v in enumerate(x[:6]): walk(v, at + '[%d]' % k)
    elif isinstance(x, str) and x.startswith('/'): print('PATH', at, x)
walk(json.loads(raw))
PYEOF
echo "== checkpoint"; ls -la $M/runs/cl829-mtr-womd-s20261006-a0016/checkpoints | awk '{print $5,$9,$10,$11}' | tail -5; readlink -f $M/runs/cl829-mtr-womd-s20261006-a0016
echo "== python environments in the tree"; find $M -maxdepth 5 -name 'python*' -path '*bin*' 2>/dev/null | head; 
echo "== cards"; nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu,driver_version --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader | while IFS=, read -r g p m; do echo "APP $g $p $m $(ps -o user= -p ${p// /})"; done
ps -u thsxw -o pid,lstart,args --sort=start_time | grep -E 'wf_p7_cl1020|mtr_formal_241' | grep -v grep | cut -c1-230
echo "CPU $(nproc) load $(cut -d' ' -f1-3 /proc/loadavg) mem_avail_kb $(awk '/MemAvailable/{print $2}' /proc/meminfo)"; tmux ls 2>/dev/null | cut -c1-80
echo "LOOK_END $(date -Iseconds)"
