import sys,json,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[7]
sys.path.insert(0,str(D))
import observer as a
p=T/'cl1329_keyan11/primary_29a/p12_29h'
for file in [D.parent/'preflight/issuer_candidate.py',D.parent/'keeper_n.py',D.parent.parent/'engine.py',
             p/'meter_h.py',p/'link_h/29i/29k/29n/link_n.py',p/'link_h/29i/29k/29n/next_n/step_o/CALLS_29O.txt',
             T/'cl_mainline_coord_resume_20261226/takeover/p12_f029_29m/r2/job29r2.py']:
    b=file.read_bytes()
    print('source',file.name,hashlib.sha256(b).hexdigest())
    for i,s in enumerate(b.decode('utf8').splitlines(),1):
        if any(x in s for x in ('def snapshot','observer','def audit','def sample','def measure','def owner(','with acquire','def supervise','stage(\'read\'','usage_delta','def execute(')):
            print(i,s.strip())
g=dict(files=dict.fromkeys('abcdefghi'),epoch='fixture',request_sha='synthetic',admitted_ns=0,valid_until_ns=100)
initial=dict(epoch='fixture',request_sha='synthetic',pid=1,current=True,includes_children=True,sequence=0,at_ns=1,
             expires_ns=80,members={},closed={},unlisted=0,label_calls=0,reservations=0,usage_delta=0)
def eq(k,x,y):
    print(k,'observed',x,'expected',y)
    if x!=y:raise AssertionError(k)
out=[]
pr=a.Projection(g,1,lambda r:r,lambda b:out.append(json.loads(b)) is None)
def bad(d,reason,final=False):
    try:pr.push(d,5,final)
    except ValueError as e:eq('negative',str(e),reason)
    else:raise AssertionError('unexpected pass')
bad(None,'source')
for k,v,why in [('epoch','other','scope'),('includes_children',False,'scope'),('expires_ns',3,'fresh'),
               ('usage_delta',1,'usage_delta'),('members',{'a':2},'count'),('members',{'other':1},'coverage')]:
    bad(dict(initial,**{k:v}),why)
bad({k:v for k,v in initial.items() if k!='reservations'},'reservations')
pr.push(initial,5)
bad(initial,'fresh')
one=dict(initial,sequence=1,members={'a':1},closed={'a':1})
pr.push(one,5)
bad(dict(one,sequence=2,closed={}),'coverage')
bad(dict(one,sequence=2),'incomplete',True)
final=dict(initial,sequence=2,members=dict.fromkeys(g['files'],1),closed=dict.fromkeys(g['files'],1))
pr.push(final,5,True)
eq('three projections',out==[initial,one,final],True)
print('RESULT: PASS')
