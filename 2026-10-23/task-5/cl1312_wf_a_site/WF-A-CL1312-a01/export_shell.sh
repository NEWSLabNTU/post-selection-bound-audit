set -eu
umask 077
test "$(id -un)" = thsxw
test "$(hostname)" = arm-a100
exec /usr/bin/env -i PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES='' /usr/bin/python3 -ISB - <<'PY'
import os,sys,time,json,base64,stat,hashlib,subprocess
from pathlib import Path
D=Path('/tmp3/thsxw_wf/womd_v1')/'wft_handoff_cl1312_code_a01'
def need(v):
    if not v:raise ValueError('HOLD')
def sync(p):
    fd=os.open(p,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
def sha(b):return hashlib.sha256(b).hexdigest()
def fetch(p):
    t=p.lstat()
    need(t.st_uid==os.geteuid() and stat.S_ISREG(t.st_mode) and stat.S_IMODE(t.st_mode)==0o600 and t.st_nlink==1)
    need(p.resolve(strict=True)==p and t.st_size<1024*1024)
    return p.read_bytes()
def store(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    sync(p.parent)
    need(fetch(p)==b)
need(D.parent.resolve(strict=True)==D.parent and os.getuid()==os.geteuid()==1000090)
cmd=['/usr/bin/python3','-ISB',str(D/'run.py'),'inspect','export','08d08cc5660b8d3f717e1a75e50c99d8e88acf7870d916b4e71fe2227d02c765','3649bf33763a96cebcb51e371034a4abd17e448bd7cbbcdafc249da01ef342b6']

end=time.monotonic()+520
target=D/'shell.ready'
while not os.path.lexists(target):
    if target.name!='shell.ready' and os.path.lexists(D/'shell.ready'):
        need(os.path.lexists(target))
        break
    need(time.monotonic()<end)
    time.sleep(0.2)
marker=json.loads(fetch(target))
data=fetch(D/'shell')
need(sha(data)==marker)
result={'shell':json.loads(data)}
for k in ['start', 'connected', 'reserved', 'isolation', 'process', 'transport', 'receipt', 'shell']:
    if k!='shell' and os.path.lexists(D/k):result[k]=json.loads(fetch(D/k))
print(json.dumps(result))

PY
