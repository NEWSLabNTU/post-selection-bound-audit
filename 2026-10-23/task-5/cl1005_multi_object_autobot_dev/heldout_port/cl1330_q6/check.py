"""PC synthetic gate test. Extract named pure functions only."""
import ast,copy,hashlib,json,math,sys
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import supply as q
V=D.parent
T=V.parents[1]
def extract(f,n,**kw):
    src=f.read_bytes()
    print(f.relative_to(T),hashlib.sha256(src).hexdigest(),n)
    node,=[x for x in ast.parse(src).body if getattr(x,'name',None)==n]
    g=dict(np=np,json=json,math=math,**kw)
    exec(compile(ast.Module([node],[]),str(f),'exec'),g)
    return g[n]
U=NS(plain=extract(V/'code/v2/ho_common.py','plain'))
W=NS(registered_part=extract(V/'code/v1/ho_core.py','registered_part'))
diff=extract(T/'cl1312_keyan10/q6/ho_label.py','differing_fields',U=U)
gate=extract(T/'cl1330_hp_origin/supplement30.py','gate',g=NS(require=q.need,SEEDS=q.SEEDS))
def reject(fn,*args):
    try:fn(*args)
    except (ValueError,KeyError):return
    raise AssertionError('unexpected acceptance')
want={c:{s:{k:float(i) for i,k in enumerate(q.FIELDS)} for s in q.ROWS} for c in q.ARMS}
reg=copy.deepcopy(want)
for table in reg.values():
    for row in table.values():row['positions']=None
assert q.verify24(W,reg,want,diff)==24
gate(W,reg,want,diff)
for c in q.ARMS:
    for s in q.ROWS:
        for k in q.FIELDS:
            bad=copy.deepcopy(want)
            bad[c][s][k]=np.nextafter(bad[c][s][k],math.inf)
            assert len(diff(W,reg,bad))==1
            for fn in (q.verify24,gate):reject(fn,W,reg,bad,diff)
bad=copy.deepcopy(want)
bad[c][s]['other']=bad[c][s].pop('day')
for fn in (q.verify24,gate):reject(fn,W,reg,bad,diff)
print('two gate implementations: matching PASS, 24/24 one-ULP mismatches and wrong schema rejected')
keys=['invented-%04d'%i for i in range(4817)]
order=hashlib.sha256('\n'.join(keys).encode()).hexdigest()
r=[i%243 for i in range(len(keys))]
pop=NS(n=len(keys),keys=keys,recording=r,vday=r,alpha=np.array([1/(243*r.count(i)) for i in r]))
v=np.zeros((4817,30,2));flags=np.zeros(4817,bool)
sealed={s:dict(actions=dict(S0=v,C_med=v,N6=dict(output=v),S=dict(output=v,acted=flags))) for s in q.SEEDS}
pre={s:dict(acted_1=flags,**{f'output_{k}':v for k in (1,2,3,5)}) for s in q.SEEDS}
q.support(pop,sealed,pre,order)
reject(q.support,pop,sealed,pre,q.ORDER)
pop.alpha[0]+=1e-9
reject(q.support,pop,sealed,pre,order)
pop.alpha[0]=pop.alpha[243]
pre[q.SEEDS[0]]['output_1']=v.copy()
pre[q.SEEDS[0]]['output_1'][0,0,0]=-0.
reject(q.support,pop,sealed,pre,order)
print('4817 synthetic rows, 243 groups PASS; foreign order digest, weight drift, signed zero rejected')

