"""Additional synthetic administrative timing test. First invocation of b02 without
site data. Expected: after the last room check the unchanged r3 check_start writes
one b02.used receipt and calls open even when mocked write completion is delayed.
An independent advisory rule would refuse transmission at >10s and require a
new snapshot within the same claim. It is not installed or part of r3.
"""
import sys,ast,hashlib,dataclasses as dc
from types import SimpleNamespace as NS
from pathlib import Path
assert __debug__ and sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode
D=Path(__file__).resolve().parents[1]/'cl1330_keyan10/ndp/s5_staged/code'
ctx=dict(__name__=__name__,P0_ESTIMATE=12*2**30,RECHECK_NS=30*10**9,dataclass=dc.dataclass)
for fn,expected,names in [
    ('first_bucket.py','883d81647a31617902ec5223dfb04b499f16968ce76dbde25602484b795b7ec9',
     ['need','Claim','headroom']),
    ('parent.py','1aaf2658de607c9d1972bac0ced74200218dd53be3a49f1ffa29a5f5e7e82be9',
     ['Snapshot','room','run.before_limit','run.defer','run.snapshot','run.check_start'])]:
    b=(D/fn).read_bytes()
    h=hashlib.sha256(b).hexdigest()
    print(fn,h,'expected',expected)
    assert h==expected
    tree=ast.parse(b)
    nodes=[]
    for item in names:
        current=tree
        for token in item.split('.'):
            current,=[n for n in current.body if isinstance(n,(ast.ClassDef,ast.FunctionDef)) and n.name==token]
        nodes.append(current)
    exec(compile(ast.Module(body=nodes,type_ignores=[]),fn,'exec'),ctx)
def trial(delay,io,expected):
    clock=[10**12]
    sent=[]
    records=[]
    t=NS(end_ns=10**14,reserve_ns=10**11,context='synthetic',worker_bytes=20*2**30,cpu_set=(1,2,4))
    v=ctx['Snapshot'](90*2**30,(),{},t.cpu_set,True,io,True,True,clock[0])
    def record(name,**kw):
        assert name=='b02.used' and kw['sample']==v.sampled_ns and kw['bucket']==2
        records.append(name)
        clock[0]+=delay
    def send(m):
        assert m==('open',t.context,2,82,60000000000)
        sent.append(clock[0]-v.sampled_ns)
    live={j:dict(cpu=j,state='waiting' if j==2 else 'running',p=NS(pid=80+j,is_alive=lambda:True),
            pipe=NS(send=send)) for j in (1,2)}
    ctx.update(site=NS(snapshot=lambda _:v,resources=NS(only_first=False)),qualified=True,live=live,
               estimate=12*2**30,t=t,time_ns=lambda:clock[0],record=record,step_ns=60000000000,
               stop=NS(is_set=lambda:False))
    ctx['check_start'](2)
    at=sent[0] if sent else None
    print('io_clear',io,'record delay ns',delay,'r3 opened at sample age',at,'expected',expected,'record(s)',len(records))
    assert at==expected and len(sent)==len(records)==int(io)
    if not io:assert live[2]['state']=='waiting' and live[2]['retry_ns']==clock[0]+30*10**9
trial(0,False,None)
trial(0,True,0)
trial(10**10,True,10**10)
trial(10**10+1,True,10**10+1)
print('PASS 4/4. Post-check delay is an independent potential risk in r3. No claim of this delay on site.')
