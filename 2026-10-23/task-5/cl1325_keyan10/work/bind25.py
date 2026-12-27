from base25 import *
import datetime
from decimal import Decimal as Z
C=Y/'dense'
cf=C/'k6r3/capture19.py'
a=D/'oracle_a02'
q=json.loads(t(U/'FILES.json'))
assert len(q)==65 and all(h(U/p)==v for p,v in q.items())
assert q['k6r3/capture19.py']==h(g(11))
q['k6r3/capture19.py']=h(cf)
assert all(h(C/p if p=='k6r3/capture19.py' else U/p)==v for p,v in q.items())
def output(p,x):put(p,json.dumps(x,sort_keys=True,allow_nan=False))
assert t(a/'coverage24.py').count(h(g(11)))==1
put(C/'oracle/coverage24.py',t(a/'coverage24.py').replace(h(g(11)),h(cf)))
output(C/'oracle/FILES.json',{'coverage24.py':h(C/'oracle/coverage24.py')})
output(C/'NUMERIC_OVERLAY.json',q)
print('Offline only. One capture substitution over',h(U/'FILES.json'),'requires fresh authority; prior grant and worker unusable.')
print('Oracle capture binding',h(C/'oracle/coverage24.py'),'overlay',h(C/'NUMERIC_OVERLAY.json'))
for i in range(9731,9736):
 m=json.loads(t(log(i,'meta.json')))
 assert m['rc']==0 and h(log(i))==m['stdout_sha256']
 assert m['request_sha256']==hashlib.sha256(t(log(i,'request.txt')).encode()).hexdigest()
 print(i,m['end'],h(log(i)))
for i,script in ((9733,Y/'coord/wf25.sh'),(9734,Y/'coord_r2/install25.sh')):
 assert t(script)==t(log(i,'request.txt'))
 raw=next(k for k in ast.parse(t(script).split("'COORD_ONLY'\n")[1].split('\nCOORD_ONLY')[0]).body if isinstance(k,ast.Assign) and getattr(k.targets[0],'id','')=='RAW')
 assert set(x[0] for x in ast.literal_eval(raw.value).values())==set(k.split()[-1] for k in t(log(i)).splitlines()[1:])
 print('passive install matched',h(script))
m=json.loads(t(log(9731)))
dt=Z(m['at_ns']-m['cache']['at_ns'])/Z(10**9)
I=Z(str(m['cache']['init_seconds']))
limit=(Z(165600)-I)/Z('133.5')
print('elapsed since cache, NOT G',dt,'I',I,'G ceiling',limit,'scenario speed factor',dt/limit,'reduction',1-limit/dt)
print('225 omitted fits per full group; 107 total',225*107,'updates per group at smallest/largest refit',*[180*10000+45*v for v in (1000,10000)])
print('available deficit bytes',107045211160-73880838144,'GiB',(107045211160-73880838144)/2**30)
print('PASS',datetime.datetime.now().astimezone().isoformat())
