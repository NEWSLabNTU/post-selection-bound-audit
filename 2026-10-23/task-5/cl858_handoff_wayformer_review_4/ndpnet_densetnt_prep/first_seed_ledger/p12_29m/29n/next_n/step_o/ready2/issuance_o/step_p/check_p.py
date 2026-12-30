from pathlib import Path
from types import SimpleNamespace as NS
from hashlib import sha256
import ast
D=Path(__file__).resolve().parent
T=D.parents[9]
def eq(k,x,y):
    print(k,'observed',x,'expected',y)
    if x!=y:raise AssertionError(k)
def fail(k,f,e):
    try:f()
    except ValueError as err:eq(k,str(err),e)
    else:raise AssertionError(k)
def get(p,h):
    b=p.read_bytes()
    eq(p.name,sha256(b).hexdigest(),h)
    return b
def load(b):
    z={'__name__':'pure'}
    exec(compile(b,'ordinary','exec'),z)
    return NS(**z)
def src(i):
    line,=[l for l in (D/'records/zero_p.txt').read_text(encoding='utf-8-sig').splitlines() if l.startswith('C%d | sha | '%i)]
    return get(T/line.split(' | ')[2][3:],line.split(' | ')[3])
get(D/'PLAN_P.txt','31e157d2c8c69d4dbb3920872ed2bf0656ca51fa699e60730963f05726644c28')
pin='09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a'
b=get(D/'owner_p.py',pin)
P=load(b)
K=load(src(1575))
bill=src(1211)
L=load(src(4620))
A=load(src(4599))
names=K.slots(bill)
keys=[names[x] for x in P.PAIR+P.BUILT]
expected={k:(sha256(bytes([i])).hexdigest(),1) for i,k in enumerate(keys)}
q=expected.copy()
caps=dict.fromkeys(keys,4096)
def run(proposed=q,limits=caps):
    return P.approve_fields(names,expected,proposed,limits)
eq('approval',len(run()),5)
fail('source',lambda:run({**q,keys[0]:q[keys[1]]}),'version')
fail('derived',lambda:run({**q,keys[-1]:q[keys[3]]}),'version')
fail('extra',lambda:run(dict(q,other=None)),'inventory')
fail('size',lambda:run({**q,keys[0]:(q[keys[0]][0],2)}),'version')
fail('cap',lambda:run(limits={**caps,keys[1]:0}),'cap')
def bound(**kw):
    opts=dict(unit=4096,caps=caps,grant_cap=4096,control_extra=(0,0),private_extra=(0,0),
              control_reflected=(0,0),private_reflected=(0,0))
    return P.bounds(K,bill,**dict(opts,**kw))
r=bound()
eq('control',r['other_control'],(200704,0,4,0))
eq('private',r['other_private'],(20480,0,5,0))
eq('gross',P.quoted_growth(r),(221184,9))
def cost(v):
    # Capture storage fields only. No real offer, frame, launch or allocation.
    return L.offer(NS(p=NS(Offer=dict)),A,dict(cell='NDPNet'),unit=4096,
                   directory_and_metadata_bytes=0,max_decimal_digits=4300,**v)
eq('floor',cost(r),dict(cell='NDPNet',scratch=67129344,inodes=69))
eq('reflected',cost(bound(private_reflected=(4096,2)))['inodes'],67)
eq('growth',cost(bound(control_extra=(67108864,0),private_reflected=(4096,2))),
   dict(cell='NDPNet',scratch=67108864+589824+200704+16384,inodes=67))
fail('credit',lambda:bound(control_reflected=(200705,0)),'credit')
fail('omitted',lambda:bound(private_extra=None),'evidence')
fail('unit',lambda:bound(unit=0),'unit')
calls=[n.func.attr for n in ast.walk(ast.parse(b)) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute)]
eq('no run calls',sorted(set(calls)&{'install_once','enter','complete_tree','supervise','open'}),[])
eq('verify site',calls.count('verify'),1)
get(D/'owner_p.py',pin)
print('RESULT: PASS')
