set -euo pipefail
umask 077
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
date -Is
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
D=/home/thsxw/mtr_formal_241/mt_cl1308_a01
test "$(readlink -f "$D")" = "$D"
"$PY" -IB - <<'PYEND'
import json, os, hashlib, datetime, stat
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241/mt_cl1308_a01')
pkg='42ccf8464d5034fa63345190b0ac8f70ec2aece92037a4811c252fafe28deaff'
rel='b7fe921cf1f2e2e0c84a9930dc9c36563f4a087f92523b2580434a5c2f0ed2c5'
assert (root.stat().st_dev,root.stat().st_ino)==(2065,45501566)
def stamp(t):return datetime.datetime.fromtimestamp(t/1e9).astimezone().isoformat()
def read(k):
    p=root/(k+'.json')
    st=p.lstat()
    assert stat.S_ISREG(st.st_mode) and st.st_uid==1000090 and st.st_size<8192
    b=p.read_bytes()
    return json.loads(b),hashlib.sha256(b).hexdigest()
assert read('release')[1]==rel
def present(k):return (root/(k+'.json')).exists()
print('status',*[k for k in ('START','EXIT','HOLD','CLOSED','PARENT') if present(k)])
if present('START'):
    a,x=read('START')
    assert (a['package'],a['release'],a['role'],a['run'],a['host'],a['scope'])==(pkg,rel,'origin','MT-CL1308-a01','newslab-server-241','25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05')
    print('start',stamp(a['time_ns']),x)
if present('EXIT'):
    e,y=read('EXIT')
    assert e['start']==x
    print('worker',e['exit'],stamp(e['time_ns']),y)
if present('HOLD'):print('hold',read('HOLD')[1])
if present('PARENT'):
    p,t=read('PARENT')
    assert (p['pid'],p['package'],p['release'])==(3352100,pkg,rel)
    print('parent',p['exit'],stamp(p['begin']),stamp(p['end']),t)
    if p['exit']==0:
        c,z=read('CLOSED')
        assert not present('HOLD') and c['exit_sha256']==y and e['exit']==c['exit']==0
        assert c['package']==pkg and c['run']=='MT-CL1308-a01'
        assert [c[k] for k in ('inputs','roots','converted','members','excluded')]==[407,100,48379,486484,507]
        assert 0<c['ego']<=48379 and p['begin']<=a['time_ns']<=e['time_ns']<=p['end']
        print('closed',z,'inputs',407,'roots',100,'converted',48379,'members',486484,'excluded',507,'ego',c['ego'])
else:
    def observe(pid,depth=0):
        d=Path('/proc')/str(pid)
        if not d.exists() or depth>6:return
        assert d.stat().st_uid==1000090
        if not depth:assert b'b7fe921cf1f2e2e0c84a9930dc9c36563f4a087f92523b2580434a5c2f0ed2c5' in (d/'cmdline').read_bytes().split(b'\0')
        io=dict(line.split(': ') for line in (d/'io').read_text().splitlines())
        print('active',pid,'rchar',int(io['rchar']),'read_bytes',int(io['read_bytes']))
        for child in (d/'task'/str(pid)/'children').read_text().split():observe(int(child),depth+1)
    observe(3352100)
PYEND
