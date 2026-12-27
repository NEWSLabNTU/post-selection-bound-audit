set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
date -Is
df -B1 --output=source,avail,iavail,target /var/tmp /home/thsxw /mnt/wd/thsxw
cut -d' ' -f1-3 /proc/loadavg
nproc
/usr/bin/python3 -IBS - <<'PY'
import subprocess,time
from pathlib import Path
def available30():
    value=int(next(row.split()[1] for row in Path('/proc/meminfo').read_text().splitlines() if row.startswith('MemAvailable:')))*1024
    base=Path('/sys/fs/cgroup')
    sub,=[row[4:] for row in Path('/proc/self/cgroup').read_text().splitlines() if row.startswith('0::/')]
    cur=base/sub
    if cur.resolve(strict=True)!=cur or not (cur==base or base in cur.parents):raise ValueError('cgroup')
    while True:
        for n in ('memory.max','memory.high'):
            if (cur/n).exists():
                x=(cur/n).read_text().strip()
                if x!='max':value=min(value,int(x)-int((cur/'memory.current').read_text()))
        if cur==base:return value
        cur=cur.parent


for i in range(2):
 if i:time.sleep(1)
 def query(option):
  return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0',option,'--format=csv,noheader,nounits'],text=True,timeout=15).strip()
 print('epoch_ns',time.time_ns(),'ram',available30(),'gpu',query('--query-gpu=index,uuid,driver_version,memory.free,utilization.gpu'),'apps',len(query('--query-compute-apps=pid').splitlines()))
PY
vmstat 1 2
date -Is
