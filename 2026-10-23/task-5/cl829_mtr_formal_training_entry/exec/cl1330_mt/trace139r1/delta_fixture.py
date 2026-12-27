"""Offline only. Administrative handback and scheduling delta, no host, job or study payload."""
import sys,os,types,ast,json,time,copy,shlex,hashlib
from pathlib import Path
from unittest.mock import patch
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W))
if os.name=='nt':
    for n in ('resource','pwd'):sys.modules[n]=types.ModuleType(n)
import wire139 as w,dispatch30 as d,sharing139 as s,outer30 as o
from bound import enc,sha
def reject(f):
    try:f()
    except ValueError:return
    raise AssertionError('unexpected accept')
cmd=w.command()
assert cmd.encode()==(W/'admit.cmd').read_bytes()
body=cmd.split("<<'ADMIN'\n")[1].split('\nADMIN\n')[0]
assert 'TARGETS' not in body and 'torch' not in body and 'ssh' not in body
compile(body,'admin','exec')
ns={}
with patch.dict(sys.modules):
    exec(body.split('\ntry:\n    result=observe()')[0],ns)
assert ns['START']==s.START and ns['ISSUE']==s.ISSUE
def arm(r):
    pins={n:'f'*64 for n in ('HEADER.json','LEDGER.jsonl','RUN_IDENTITY.json','READBACK.json')}
    return dict(counts=[5858,3150786],runtime_end='b'*64,pins=pins,stages=[
      dict(pid=i+11,stage=r+'_'+name,rc=0,begin=10,end=12,log='7'*64,runtime_end='b'*64,
           pins={n:h for n,h in pins.items() if i or n!='READBACK.json'})
      for i,name in enumerate(('produce','original_readback'))])
z=dict(start=s.START,status='ADMIN_CLOSED',scientific_release=False,
       exception=dict(production_only=True,science07='NOT_ACCEPTED',common='UNRESOLVED',
                      closed=s.ORIG['07'][-1],C_exit=1,C_end='UNKNOWN'),
       arms={r:arm(r) for r in ('formal','certificate')})
# Only substitution for the original 08 F arm digest in a synthetic handback.
def synthetic_sha(data):
    if data==enc(z['arms']['formal']):return '0689f095f00dae8e26cccc1d725d282bb67158d1ec4a6bc6e29ea8621d16c439'
    return sha(data)
ns['sha']=synthetic_sha
for k,v in [('start','0'*64),('scientific_release',True),('status','NOT_ADMIN_CLOSED')]:
    reject(lambda:ns['validate_close'](dict(z,**{k:v})))
bad=copy.deepcopy(z);bad['arms']['certificate']['stages'][1]['rc']=1
reject(lambda:ns['validate_close'](bad))
files={'CLOSED.json':enc(z),'EXIT':b'0\n'}
for r,a in z['arms'].items():
    files[r+'.json']=enc(a)
    for e in a['stages']:files[e['stage']+'.exit']=enc({k:e[k] for k in ('stage','pid','rc','begin','end','log')})
def read(p):return files[p.name]
ns.update(read=read,old_locks=lambda:None)
with patch('os.path.lexists',return_value=False):assert ns['returned']() is None
with patch('os.path.lexists',return_value=True):
    h=ns['returned']();assert h==sha(enc(z))
    files['EXIT']=b'1\n';reject(ns['returned'])
print('08 pending, exit, start, admin state, science lock, original readback, arm linkage OK')
now=time.time_ns()
def query(cmd,**kw):
    if cmd[0]=='/usr/bin/vmstat':
        return '... \nid wa si so bi bo\n0 0 1 1 0 0\n'+'88 1 0 0 1 2\n'*3
    assert cmd[0]=='/usr/bin/nvidia-smi' and not any('pid' in x or 'utilization' in x for x in cmd)
    return '0,'+s.CARD+','+s.DRIVER+',12288\n'
with patch.dict(ns,dict(returned=lambda:h,no=lambda p:None,boot=lambda:'synthetic',
                       available30=lambda:16*s.G,effective_cpu=lambda:32)), \
     patch('socket.gethostname',return_value='newslab-server139'),patch('os.getuid',return_value=1000090,create=True), \
     patch('os.geteuid',return_value=1000090,create=True),patch('os.access',return_value=True), \
     patch('os.statvfs',return_value=types.SimpleNamespace(f_bavail=2*s.G,f_frsize=1,f_favail=1000),create=True), \
     patch('resource.getrlimit',return_value=(1024,1024),create=True),patch('resource.RLIMIT_NOFILE',1,create=True), \
     patch('os.getloadavg',return_value=[300],create=True),patch('subprocess.check_output',query):
    a=ns['observe']()
assert a['state']=='READY'
for k,v in [('ram',16*s.G-1),('free_mib',12287),('si',[1]*3),('id',[0]*3)]:
    assert not s.fits(dict(a,**{k:v}))
print('exact budgets with high load, no PID/utilization gate, RAM/GPU/CPU/swap refusals OK')
pkg=sha((W/'FILES').read_bytes())
docs={k:(w.MT/n).read_bytes() for k,n in [('request','DECISION_07B.md'),('owner','OWNER08P_r2.txt'),('handoff','DIAG07_HANDOFF.md')]}
docs['review']=b'fixture only'
e=a['epoch_ns']
slot=dict(run=s.old.RUN,seed='07',start08=s.START,closed08=h,issue08=s.ISSUE,boot=a['boot'],epoch_ns=e,
 resource_sha=sha(enc(a)),package=pkg,budget_sha=sha(docs['review']),sample_sha=s.SAMPLE,sample_mib=6718,
 margin_mib=5570,trace_mib=12288,trace_bytes=16*s.G,upper_bound=False,other_unfunded_bytes=0,
 other_unfunded_mib=0,continuous_window=True,cpu_io_ok=True,throughput_ok=True,priority_clear=True,
 from_ns=e,until_ns=e+2400*10**9,reserve_ns=600*10**9)
def package(x):return d.make(docs,pkg,sha(enc(x)),enc(x),enc(a))
for k,v in [('resource_sha','b'*64),('upper_bound',True),('priority_clear',False),('other_unfunded_bytes',1),
            ('other_unfunded_mib',1),('reserve_ns',1),('issue08','0'*64)]:
    reject(lambda:package(dict(slot,**{k:v})))
shell,data=package(slot)
assert b'\r' not in shell and data['FILES']==(W/'FILES').read_bytes()
assert ast.literal_eval(ast.parse(shell.split(b"<<'INSTALL'\n")[1].split(b'\nINSTALL\n')[0]).body[2].iter.func.value)==data
assert d.job('07','a'*64).encode().replace(b'a'*64,sha(data['order']).encode())==data['job.sh']
assert sha(data['order']) in w.collect_cmd(sha(data['order']))
print('canonical evidence, approvals, timing, concurrent commitments, original installation and receipt pins OK')
events=[]
def publish(n,v):
    assert n not in data
    data[n]=enc(v);events.append(n)
    return sha(data[n])
def raw(p,pin=None):
    b=data[p.name];assert pin is None or pin==sha(b)
    return b
def execute(seed,token,check):
    assert seed=='07' and events==['START'] and token==sha(data['START'])
    events.append('execute');check()
    return [dict(role=i) for i in range(3)]
mock=types.SimpleNamespace(verify_previous=lambda k:None,execute=execute)
with patch.dict(sys.modules,{'session30':mock}),patch.object(o,'D',W), \
    patch.object(Path,'glob',lambda self,pat:[Path(n) for n in json.loads(data['FILES'])]), \
    patch.object(o,'read',raw),patch.object(o,'publish',publish),patch.object(o,'identity',lambda k:None), \
    patch.object(o,'locks',lambda k:None),patch('os.umask'),patch.object(s,'sample',lambda h:a), \
    patch.object(s,'returned',lambda:h),patch.object(s,'boot',lambda:'synthetic'),patch.object(s,'query',lambda:1):
    assert o.main('07',sha(data['order']))==0 and events==['START','execute','CLOSED']
    with patch.object(s,'returned',lambda:None):reject(lambda:s.live(slot,False))
    with patch('time.time_ns',return_value=slot['until_ns']):reject(lambda:s.live(slot,False))
print('outer order -> START -> stub session -> midflight -> CLOSED, missing handback and expired slot stop OK')
