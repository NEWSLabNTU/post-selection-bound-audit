set -eu
/usr/bin/python3 -IB - <<'PY'
import hashlib,json,os,pwd,socket,stat,time
from pathlib import Path
p=Path('/home/thsxw/womd_recv_v1/DenseTNT_CL1324_E9_a02')
pid=531296
session='3179f85de55911eca0c918e4aecf09a6d24ab2024ce86118bd485ad31d1949b6'
go='cf802ff663bbbeae09f341d2dcf84fcbf18fd62740afabc99cc97adc27823980'
assert __debug__ and os.getuid()==os.geteuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
assert socket.gethostname()=='newslab-server-241'
def directory(f):
    s=f.lstat()
    assert f.resolve(strict=True)==f and stat.S_ISDIR(s.st_mode) and s.st_uid==os.getuid() and stat.S_IMODE(s.st_mode)==0o700
directory(p)
d=dict(host=socket.gethostname(),pid=pid,at_ns=time.time_ns(),pins={},pending=[],absent=[])
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
def take(k):
    if k!='session':
        done=p/(k+'.done')
        if not os.path.lexists(done):
            d['pending' if os.path.lexists(p/k) else 'absent'].append(k)
            return None
        directory(done)
    with os.fdopen(os.open(p/k,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        st=os.fstat(f.fileno())
        assert stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.getuid() and st.st_size<65536 and stat.S_IMODE(st.st_mode)==0o600
        b=f.read()
    v=json.loads(b)
    assert wire(v)==b
    d['pins'][k]=sha(b)
    return v
u=take('session')
assert d['pins']['session']==session and u['attempt']=='DenseTNT-CL1324-E9-a02' and u['host']=='241'
s=take('spawn')
assert s['pid']==pid and s['event']==session
d['outer_pid']=s['outer']
g=take('go')
assert d['pins']['go']==go and g['grant']=='bcab549e2c1bd982922a8c476040ed7cdcccee91bf0f02262203b42cdd84c69c'
i=take('issued')
assert i['approval']==go and i['pid']==pid
d['issued_ns']=i['when']
c=take('cpu-independent')
assert c['pid']==pid and d['pins']['cpu-independent']=='37c254237dad510e5efab5c1a8953e07863f51793644196f9bceadb6cfedcec6'
d['independent_ns']=c['at']
c=take('cache-time')
assert c['pid']==pid and sha(wire(dict(event=session,cache=c,status='cached')))=='1d16680cbefe5a6d73eda86aa720a2d498b77cc6af71e484cd633a68601da00c'
d['cache']=c
o=take('outer')
if o is not None:
    assert all(o[k]==s[k] for k in ('pid','outer','event','argv'))
    d['exit']={k:o[k] for k in ('rc','when','maxrss_kib','elapsed_ns','user_s','system_s')}
else:
    q=Path('/proc')/str(pid)
    try:
        assert q.stat().st_uid==os.getuid()
        v=(q/'stat').read_text().rsplit(')',1)[1].split()
        assert int(v[1])==s['outer']
        cmd=(q/'cmdline').read_bytes()
        if cmd and sha(wire(cmd.decode().rstrip('\0').split('\0')))==s['argv']:
            rss={k:int(y.split()[0]) for k,y in (l.split(':',1) for l in (q/'status').read_text().splitlines()) if k in ('VmRSS','VmHWM')}
            d['live']=dict(state=v[0],elapsed_s=time.clock_gettime(time.CLOCK_BOOTTIME)-int(v[19])/os.sysconf('SC_CLK_TCK'),kib=rss)
        else:d['live']='unconfirmed'
    except (FileNotFoundError,ProcessLookupError):
        d['live']='not present at sample'
t=take('decision-time')
if t is not None:
    assert t['pid']==pid and t['choice'] in ('full107','stop')
    d['decision']={k:t[k] for k in ('at_ns','choice','receipt','init_seconds','group_seconds','first_seconds','estimate_seconds','peak_kib')}
b=take('budget-close')
if b is not None:
    assert b['release'] is False
    d['budget']={k:b[k] for k in ('groups','choice','budget','release')}
    d['budget_match']=bool(t and b['budget']==t['receipt'] and b['choice']==t['choice'])
r=take('returned')
if r is not None:
    assert r['stage']=='241' and r['parent']==pid and r['release'] is False
    d['returned_match']=bool(o and o['returned']==d['pins']['returned'])
f=take('terminal-fault-a02')
if f is not None:
    assert f['pid']==pid and f['event']==session
    d['failure']={k:f[k] for k in ('kind','context','at_ns','rc','maxrss_kib','elapsed_ns','decision_committed')}
    d['failure_match']=bool(o and f['outer_sha']==d['pins']['outer'] and f['rc']==o['rc'])
d['fault_marker']=os.path.lexists(p/'fault.done')
print(json.dumps(d,sort_keys=True))
PY
