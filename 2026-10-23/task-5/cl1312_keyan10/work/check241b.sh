set -eu
date -Is
nvidia-smi --query-gpu=index,uuid,name,memory.free,memory.used,utilization.gpu --format=csv
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv
free -b
df -B1 /home /mnt/evo
df -i /home /mnt/evo
command -v quota && timeout 5 quota -s || :
ulimit -n
cat /sys/fs/cgroup/memory.max 2>/dev/null || :
cd /home/thsxw/cl1286_mtr06_gpu0
grep -nE '^(FIRST_NEW |C_PROGRESS|C_END|C_VERIFIED|INTERRUPTED|STOP )' run.log |tail -5 |cut -c1-190
if test -f EXIT.txt; then cat EXIT.txt;fi
for d in commits certificate/w diagnostics; do echo "$d $(ls -1 "$d"|wc -l)"; done
if test -r /proc/1002362/io; then grep -E '^(read_bytes|write_bytes|rchar|wchar):' /proc/1002362/io;fi
python3 -B - <<'PY'
from pathlib import Path
import re
for i in range(2979,5858):
 p=Path('commits')/('%04d.json'%i)
 if not p.exists(): break
 a,=re.findall(rb'"n_actions"\s*:\s*([0-9]+)',p.read_bytes())
 print('MARK',i,p.stat().st_mtime_ns,int(a))
PY
date -Is
