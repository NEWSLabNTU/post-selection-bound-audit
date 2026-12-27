set -eu
date -Is
test "$(hostname)" = newslab-server139
test "$(id -u)" = 1000090
cd /home/thsxw/MT_CL1330_DIAG_07
test "$(pwd -P)" = /home/thsxw/MT_CL1330_DIAG_07
/usr/bin/python3 -IBS - <<'ADMIN'
import json,os,hashlib,stat
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
v={}
for n in ('START','EXIT','HOLD','CLOSED'):
 p=Path.cwd()/n
 if not os.path.lexists(p):print(n,'absent');continue
 assert p.resolve(strict=True)==p and p.is_file() and p.stat().st_uid==os.getuid() and p.stat().st_size<16384
 raw=p.read_bytes();v[n]=raw
 print(n,sha(raw),len(raw))
if 'START' in v:
 s=json.loads(v['START'])
 assert s['seed']=='07' and s['code']=='57698a38a8444cd221d1e520360b512821681ed3880b997952e046d38d57906a'
 assert s['review']=='522187984fee33d96127869a1435d38592e4582ae2cf5f3e47a17ac3f7622688'
 assert s['owner']=='aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2'
 assert s['previous']=='654a5d13c017fb32d12a0d526986242200c3f680ff3a9c4a6f9adc31db67cc46'
 print('start_ns',s['time'])
if 'EXIT' in v:print('rc',int(v['EXIT']))
if 'HOLD' in v:
 e=json.loads(v['HOLD']);print('hold',e['category'],e['ordinal'])
if 'CLOSED' in v:
 o=json.loads(v['CLOSED'])
 assert set(o)=={'seed','previous','start','private_sha','counts','windows','scientific_release'}
 assert o['seed']=='07' and o['previous']==s['previous'] and o['start']==sha(v['START']) and o['windows']==5858 and o['scientific_release'] is False
 c=o['counts']
 assert set(c)==set('actions over peak_frame peak_mode touches_top touches_six touches_both groups targets'.split())
 assert c['actions']==3150786 and c['over']==sum(c['peak_frame'])==sum(c['peak_mode'])==1442
 assert len(c['peak_frame'])==30 and len(c['peak_mode'])==64
 print('closed_aggregate',json.dumps(o,sort_keys=True))
ADMIN
date -Is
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
