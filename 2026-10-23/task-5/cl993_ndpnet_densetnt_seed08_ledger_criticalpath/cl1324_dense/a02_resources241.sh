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
q=Path('/proc')/str(pid)
parent=Path('/proc')/str(s['outer'])
hz=os.sysconf('SC_CLK_TCK')
def mem():
    host=next(int(l.split()[1])*1024 for l in Path('/proc/meminfo').read_text().splitlines() if l.startswith('MemAvailable:'))
    base=Path('/sys/fs/cgroup')
    rel,=[l[3:] for l in (q/'cgroup').read_text().splitlines() if l.startswith('0::')]
    f=base/rel.lstrip('/')
    assert f.resolve(strict=True)==f and (base in f.parents or f==base)
    usable=host
    while f!=base:
        for name in ('memory.high','memory.max'):
            cap=(f/name).read_text().strip()
            if cap!='max':usable=min(usable,int(cap)-int((f/'memory.current').read_text()))
        f=f.parent
    return dict(host_available_B=host,effective_available_B=usable,after_WF_reserve_B=usable-24*2**30)
def sample():
    if os.path.lexists(p/'outer.done'):return None
    if not q.exists():return None
    assert q.stat().st_uid==os.getuid()
    v=(q/'stat').read_text().rsplit(')',1)[1].split()
    tick=time.monotonic_ns()
    if v[0] in ('Z','X'):return None
    assert int(v[1])==s['outer'] and parent.stat().st_uid==os.getuid()
    def args(path):return (path/'cmdline').read_bytes().decode().rstrip('\0').split('\0')
    assert args(parent)==['/usr/bin/python3','-IB',str(p/'code/admin24.py'),'outer','241',session]
    assert sha(wire(args(q)))==s['argv']
    status={k:int(y.split()[0]) for k,y in (l.split(':',1) for l in (q/'status').read_text().splitlines()) if k in ('VmRSS','VmHWM')}
    wchan=(q/'wchan').read_text().strip()
    ut,st,start=int(v[11]),int(v[12]),int(v[19])
    return dict(at_ns=time.time_ns(),tick_ns=tick,start_ticks=start,elapsed_s=time.clock_gettime(time.CLOCK_BOOTTIME)-start/hz,
                utime_ticks=ut,stime_ticks=st,total_cpu_s=(ut+st)/hz,state=v[0],wchan=wchan,kib=status,**mem())
try:
    a=sample()
    if a is not None:
        time.sleep(7)
        b=sample()
    else:b=None
except FileNotFoundError:
    if q.exists() and not (p/'outer.done').is_dir():raise
    b=None
except ProcessLookupError:b=None
if b is not None:
    assert a['start_ticks']==b['start_ticks']
    d.update(status='observed',clock_hz=hz,samples=[a,b],interval_s=(b['tick_ns']-a['tick_ns'])/1e9,
             delta_ticks=b['utime_ticks']+b['stime_ticks']-a['utime_ticks']-a['stime_ticks'])
else:
    d['status']='no_live_sample'
    o=take('outer')
    if o:
        assert all(o[k]==s[k] for k in ('pid','outer','event','argv'))
        d['exit']={k:o[k] for k in ('rc','when','maxrss_kib','elapsed_ns','user_s','system_s')}
        t=take('decision-time')
        if t:
            assert t['pid']==pid and t['choice'] in ('full107','stop')
            d['decision']={k:t[k] for k in ('init_seconds','group_seconds','estimate_seconds','peak_kib','choice','at_ns','receipt')}
        bc=take('budget-close')
        if bc:
            assert bc['release'] is False and t and t['receipt']==bc['budget'] and t['choice']==bc['choice']
            d['budget']=bc
        if o['rc']==0:
            ret=take('returned')
            assert ret['parent']==pid and ret['release'] is False and d['pins']['returned']==o['returned']
            d['returned_match']=True
        else:
            err=take('terminal-fault-a02')
            if err:
                assert err['event']==session and err['pid']==pid and err['outer_sha']==d['pins']['outer']
                d['failure']={k:err[k] for k in ('kind','context','at_ns','rc','decision_committed')}
print(json.dumps(d,sort_keys=True))
PY
