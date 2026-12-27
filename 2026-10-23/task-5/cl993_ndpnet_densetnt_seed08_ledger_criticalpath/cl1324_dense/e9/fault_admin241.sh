set -eu
ulimit -c 0
/usr/bin/python3 -IB - <<'PY'
import json,os,socket,stat,time,re,hashlib
from pathlib import Path
p=Path('/home/thsxw/womd_recv_v1/DenseTNT_CL1324_E9')
tag='91d91742d40c6fa03ac46ff9847038689ddddbc8a21f5b0f418daa47573bd976'
assert socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090
def directory(f):
    s=f.lstat()
    assert f.resolve(strict=True)==f and stat.S_ISDIR(s.st_mode) and s.st_uid==os.getuid() and stat.S_IMODE(s.st_mode)==0o700
directory(p)
def get(n):
    assert n in ('fault','spawn','outer','decision-time')
    directory(p/(n+'.done'))
    with os.fdopen(os.open(p/n,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        s=os.fstat(f.fileno())
        assert stat.S_ISREG(s.st_mode) and s.st_uid==os.getuid() and s.st_nlink==1 and s.st_size<65536
        b=f.read()
    a=json.loads(b)
    assert b==json.dumps(a,sort_keys=True,allow_nan=False,ensure_ascii=False).encode()
    return a
s=get('spawn')
assert s['event']==tag and s['pid']==504880
d=dict(session=tag,pid=s['pid'],outer_pid=s['outer'],at_ns=time.time_ns())
def bound(f):
    return dict(present=os.path.lexists(p/f),done=os.path.lexists(p/(f+'.done')))
d['steps']={k:bound(k) for k in ('issued','handoff','leg-closed','cpu-independent','fault','decision-time','budget-close','returned','outer')}
if d['steps']['outer']['done']:
    v=get('outer')
    assert all(v[k]==s[k] for k in ('event','pid','outer','argv'))
    d['exit']=[v['rc'],v['when']]
if d['steps']['fault']['done']:
    v=get('fault')
    def label(x):
        return x if re.fullmatch(r'[a-zA-Z0-9_.<> -]{1,96}',x) else 'redacted'
    d['fault']=[label(v['kind']),v['at'],[[label(m),label(n),int(i)] for m,n,i in v['frames']]]
if d['steps']['decision-time']['done']:
    v=get('decision-time')
    assert v['pid']==s['pid'] and v['choice'] in ('full107','stop')
    d['decision']=[v['choice'],v['at_ns']]
for name,pattern in [('journal',r'hold|\d+-(open|full-scan|private-consumption|table-validated|table-consumption-close)'),('restricted',r'start|reserve-2026100[678]|group-\d{3}|budget|restricted|close-2026100[678]|returned')]:
    directory(p/name)
    names=os.listdir(p/name)
    d[name]=dict(count=len(names),steps=sorted(k for k in names if re.fullmatch(pattern,k)))
print(json.dumps(d,sort_keys=True))
PY
