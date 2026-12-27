"""PC-only model of the ADMINISTRATIVE timers; no original worker, task, queue, input or output.
Test plan: a fresh snapshot with io false waits, with io true it grants the current step.
At 10 s inclusive the snapshot remains eligible for a wait. At 10 s plus 1 ns of simulated
synchronous persistence delay Admission.snapshot rejects at L63. If that 1 ns instead
elapses after verification and before room, expect parent.room L70. No wall-clock inference.
"""
import ast,dataclasses as dc,hashlib,io,json,sys,types,traceback
from pathlib import Path
from types import SimpleNamespace as NS
assert sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and __debug__
D=Path(__file__).resolve().parents[1]/'cl1330_keyan10/ndp/s5_staged/code'
H=lambda b:hashlib.sha256(b).hexdigest()
pins=(D/'FILES.json').read_bytes()
assert H(pins)=='b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604'
def take(file,names,ctx):
    data=(D/file).read_bytes()
    print(file,H(data),'expected',json.loads(pins)[file])
    assert H(data)==json.loads(pins)[file]
    tree=ast.parse(data)
    wanted=[]
    for name in names:
        scope=tree
        for token in name.split('.'):
            scope,=[v for v in scope.body if isinstance(v,(ast.ClassDef,ast.FunctionDef)) and v.name==token]
        wanted.append(scope)
    exec(compile(ast.Module(body=wanted,type_ignores=[]),file,'exec'),ctx)
G=2**30
base=10**12
common=dict(__name__=__name__,dataclass=dc.dataclass,SimpleNamespace=NS)
take('first_bucket.py',['need','Claim','headroom'],common)
res=dict(common)
take('site_custody.py',['need'],res)
take('site_resources.py',['anon_id','reserved','Resources'],res)
p=dict(common,P0_ESTIMATE=12*G,RECHECK_NS=30*10**9)
take('parent.py',['Snapshot','room','run.snapshot','run.check_phase'],p)
adm=types.ModuleType('admission')
sys.modules['admission']=adm
adm.__dict__.update(common,Snapshot=p['Snapshot'])
take('admission.py',['Reservation','growth','Admission'],adm.__dict__)
class Reader:
    def __init__(self,name):self.name=name
    def read_text(self):
        assert self.name in ('/proc/swaps','/proc/sys/vm/overcommit_memory')
        return 'header' if self.name=='/proc/swaps' else '0'
def trial(io_ok,delay,interposed,expected):
    t=NS(context='synthetic',cpu_set=(1,2,3),worker_bytes=20*G,end_ns=base+10**15,reserve_ns=10**10)
    quality=dict(boot='fixture',protected_cpus=[],protected_cores=0,idle_margin=0,priority_until_ns=t.end_ns,disk_bytes=G,inodes=100000)
    clock=[base]
    ack=[];captures=[]
    class Scratch(io.BytesIO):
        def fileno(self):return -1
        def flush(self):
            captures.append(json.loads(self.getvalue()))
    def persist(fd):
        assert fd==-1
        clock[0]+=delay
    def vmstat(*a,**k):
        v=[0]*16
        v[14]=72
        v[15]=0 if io_ok else 13
        return (' '.join(map(str,v))+'\n')*3
    def rows(*a):
        return [dict(role=s,status='released',cap=0,envelope=s) for s in ['K6','T1','a02','WF']]
    res.update(now=lambda:clock[0],boot=lambda:'fixture',subprocess=NS(check_output=vmstat),
      Path=Reader,current_claims=rows,status=lambda pid:(77,66,G,True),mem=lambda:(90*G,90*G,24),
      os=NS(getpid=lambda:66,statvfs=lambda d:NS(f_bavail=80*G,f_frsize=1,f_favail=1000000),
            sched_getaffinity=lambda pid:{1,2,3} if pid==0 else {pid-100},fsync=persist),
      exclusive=lambda ignored:Scratch(),pack=lambda x:json.dumps(x).encode())
    a=adm.Admission(None,res['Resources'](Path('synthetic'),t,quality),None)
    live={i:dict(p=NS(pid=100+i,is_alive=lambda:True),cpu=i,state='phase' if i==1 else 'running',
               pipe=NS(send=ack.append),serial=4) for i in [1,2,3]}
    p.update(live=live,t=t,site=a,estimate=12*G,time_ns=lambda:clock[0]+interposed,
             stop=NS(is_set=lambda:False))
    try:
        p['check_phase'](1)
        result='granted' if ack else 'wait'
        if result=='wait':
            assert live[1]['state']=='phase' and live[1]['retry_ns']==clock[0]+interposed+30*10**9
    except ValueError as err:
        stack=traceback.extract_tb(err.__traceback__)
        result='ValueError '+stack[-2].filename+' L'+str(stack[-2].lineno)
        assert not ack
    print('io',io_ok,'persistence ns',delay,'between-check ns',interposed,'observed',result,'expected',expected)
    assert len(captures)==1 and captures[0]['at_ns']==base and captures[0]['io_clear']==io_ok
    assert result==expected
trial(True,0,0,'granted')
trial(False,0,0,'wait')
trial(False,10**10,0,'wait')
trial(False,10**10+1,0,'ValueError admission.py L63')
trial(True,10**10+1,0,'ValueError admission.py L63')
trial(False,10**10,1,'ValueError parent.py L70')
print('PASS 6/6 administrative simulations. No historical time, first fault, or site read inferred.')
