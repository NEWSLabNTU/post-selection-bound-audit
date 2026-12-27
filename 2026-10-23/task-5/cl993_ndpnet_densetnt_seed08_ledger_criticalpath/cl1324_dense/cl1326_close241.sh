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
assert s['outer']==531294 and d['pins']['spawn']=='da021fa24a96a22a82f6c0df0a460d0e6ea916b2234c187a4935f82c48c0337e'
assert d['pins']['issued']=='41d63ecaac2cdfbbc8dc6a51aa7c7e46f3fcc133bc2db8f548cd4d1f344b6310'
c=take('cache-time')
assert c["pid"]==pid and d['pins']['cache-time']=='174df0123bf3fd7e57b1f483c333f935c58e998f409b79364ee1b338ae06eb38'
d['cache']=c
o=take('outer')
if o is not None:
    assert all(o[k]==s[k] for k in ('pid','outer','event','argv'))
    assert o['maxrss_kib']>0 and o['elapsed_ns']>0 and min(o['user_s'],o['system_s'])>=0
    d['exit']={k:o[k] for k in ('rc','when','maxrss_kib','elapsed_ns','user_s','system_s')}
t=take('decision-time')
if t is not None:
    assert t['pid']==pid and t['choice'] in ('full107','stop')
    d['decision']={k:t[k] for k in ('at_ns','choice','receipt','init_seconds','group_seconds','first_seconds','estimate_seconds','peak_kib')}
    init=round(t['init_seconds']*10**9)
    group=round(t['group_seconds']*10**9)
    d['seconds_match']=init==round(c['init_seconds']*10**9) and init+group==round(t['first_seconds']*10**9)
    d['quote_match']=t['estimate_seconds']==(2*init+267*group+1999999999)//2000000000+7200
b=take('budget-close')
if b is not None:
    assert b['release'] is False
    d['budget']={k:b[k] for k in ('groups','choice','budget','release')}
    d['budget_match']=bool(t and b['budget']==t['receipt'] and b['choice']==t['choice'] and b['groups']==(1 if t['choice']=='stop' else 107))
r=take('returned')
if r is not None:
    assert r['stage']=='241' and r['parent']==pid and r['release'] is False
    d['returned_match']=bool(o and o['returned']==d['pins']['returned'])
f=take('terminal-fault-a02')
if f is not None:
    assert f['pid']==pid and f['event']==session and f['host']=='241' and f['outer']==s['outer']
    d['failure']={k:f[k] for k in ('kind','context','at_ns','rc','maxrss_kib','elapsed_ns','decision_committed','fault_sha')}
    d['failure_match']=bool(o and f['outer_sha']==d['pins']['outer'] and f['rc']==o['rc'])
d['status']='unconfirmed'
if o and o['rc']==0 and d.get('returned_match') and d.get('budget_match') and f is None and not d['pending']:
    d['status']='closed'
elif o and o['rc']!=0 and d.get('failure_match'):d['status']='failed'
d['issued_ns']=i['when']
if t:
    d['time_ok']=all(type(x) in (int,float) and 0<x<=172800 and round(x*10**9)/1e9==x for x in (t['first_seconds'],t['init_seconds'],t['group_seconds'])) and d['quote_match'] and d['seconds_match'] and type(t['estimate_seconds']) is int and (t['choice']=='stop' or t['estimate_seconds']<=172800)
    if not d['time_ok'] and d['status']=='closed':d['status']='inconsistent'
d['both_absent']=not os.path.lexists('/proc/531296') and not os.path.lexists('/proc/531294')
d['released']=bool(o and d['both_absent'])
if o is None:
    try:
        q=Path('/proc/531296')
        if q.exists() and q.stat().st_uid==os.getuid():
            v=(q/'stat').read_text().rsplit(')',1)[1].split()
            if int(v[1])==s['outer'] and int(v[19])==14688333 and os.sysconf('SC_CLK_TCK')==100:
                d['original_worker_state']=v[0]
                d['original_cpu_ticks']=int(v[11])+int(v[12])
                d['original_memory_kib']={k:int(y.split()[0]) for k,y in (l.split(':',1) for l in (q/'status').read_text().splitlines()) if k in ('VmRSS','VmHWM')}
    except (FileNotFoundError,ProcessLookupError):d['race']=True
d['host_memavailable_bytes']=next(int(l.split()[1])*1024 for l in Path('/proc/meminfo').read_text().splitlines() if l.startswith('MemAvailable:'))
d['at_ns']=time.time_ns()
print(json.dumps(d,sort_keys=True))
PY
