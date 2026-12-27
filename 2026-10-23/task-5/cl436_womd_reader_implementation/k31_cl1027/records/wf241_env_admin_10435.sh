set -euo pipefail
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
date -Ins
cd /
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
printf '%s  %s\n' 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8 "$PY" | sha256sum -c -
env -i PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c3 "$PY" -IBS - <<'PC_ADMIN'
from pathlib import Path as P
import importlib.metadata as md,hashlib,json,os,sys,socket,time,subprocess
def emit(k,**data):print(k,json.dumps(data,sort_keys=True),flush=True)
def sha(b):return hashlib.sha256(b).hexdigest()
def cpu():return list(map(int,P('/proc/stat').read_text().splitlines()[0].split()[1:9]))
emit('identity',host=socket.gethostname(),uid=os.getuid(),boot=P('/proc/sys/kernel/random/boot_id').read_text().strip(),machine=os.uname().machine,kernel=os.uname().release,exe=sys.executable,resolved=str(P(sys.executable).resolve()),python=sys.version,sha=sha(P(sys.executable).read_bytes()))
begin=cpu()
at=time.monotonic()
time.sleep(3)
delta=[b-a for a,b in zip(begin,cpu())]
mem={r.split(':')[0]:int(r.split()[1])*1024 for r in P('/proc/meminfo').read_text().splitlines() if r.split(':')[0] in ('MemTotal','MemAvailable','SwapTotal','SwapFree')}
room=mem['MemAvailable']
aff=sorted(os.sched_getaffinity(0))
limit=len(aff)
cg=P('/sys/fs/cgroup')
p=cg/next(x[4:] for x in P('/proc/self/cgroup').read_text().splitlines() if x.startswith('0::/'))
assert p.resolve(strict=True)==p and (cg==p or cg in p.parents)
while True:
    for f in ('memory.max','memory.high','cpu.max'):
        if (p/f).is_file():
            v=(p/f).read_text().split()
            if v[0]!='max':
                if f=='cpu.max':limit=min(limit,int(v[0])/int(v[1]))
                else:room=min(room,int(v[0])-int((p/'memory.current').read_text()))
    if p==cg:break
    p=p.parent
emit('host',elapsed=time.monotonic()-at,logical=os.cpu_count(),allowed=aff,ceiling=limit,load=os.getloadavg(),idle_pct=100*delta[3]/sum(delta),iowait_pct=100*delta[4]/sum(delta),effective_bytes=room,swap_devices=len(P('/proc/swaps').read_text().splitlines())-1,**mem)
for path in ('/home','/mnt/evo'):
    v=os.statvfs(path)
    emit('disk',path=path,dev=os.stat(path).st_dev,readonly=bool(v.f_flag&os.ST_RDONLY),size_bytes=v.f_blocks*v.f_frsize,available_bytes=v.f_bavail*v.f_frsize,inodes=v.f_favail)
try:
    cards=subprocess.check_output(['/usr/bin/nvidia-smi','--query-gpu=index,name,memory.total,memory.used,memory.free,utilization.gpu','--format=csv,noheader,nounits'],text=True,stderr=subprocess.DEVNULL,timeout=10).splitlines()
    emit('gpu_241_only',inventory=cards)
except (OSError,subprocess.SubprocessError):print('gpu unavailable')
lib=P(sys.executable).parent.parent/'lib/python3.10/site-packages'
packages=[]
for dist in sorted(md.distributions(path=[str(lib)]),key=lambda x:str(x._path)):
    assert dist._path.resolve().is_relative_to(P(sys.executable).parent.parent)
    r=dist._path/'RECORD'
    assert r.resolve().is_relative_to(P(sys.executable).parent.parent)
    packages.append([dist.metadata['Name'],dist.version,sha(r.read_bytes()) if r.is_file() else None])
emit('env',count=len(packages),recordset=sha(json.dumps(packages,sort_keys=True,separators=(',',':')).encode()),selected={n:v for n,v,_ in packages if n.lower() in ('torch','numpy','pandas','h5py','scipy','pyarrow','shapely','geopandas','nuplan-devkit','hydra-core','scikit-learn','protobuf','pyproj','fiona','timm','pytorch-lightning')})
PC_ADMIN
date -Ins
