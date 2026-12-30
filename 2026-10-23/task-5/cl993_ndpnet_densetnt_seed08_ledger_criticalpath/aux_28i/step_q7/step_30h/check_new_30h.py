"""30H. New pure controls only. Do not import the existing consumer, sign or run jobs."""
import ast,sys,hashlib,json
from pathlib import Path
from types import SimpleNamespace as N
D=Path(__file__).resolve().parent
T=D.parents[3]
def sha(b):return hashlib.sha256(b).hexdigest()
def same(label,actual,expected):
    print(label,'observed',actual,'expected',expected,flush=True)
    if actual!=expected:raise ValueError(label)
same('script',sha(Path(__file__).read_bytes()),sys.argv[1])
for leaf,h in {"BASIS_30H.tsv":"8b776a0832928709bb56dcc3aae9e507edee95fee77703e0a3c326f4a323be0b","route_30h.py":"c3adaaeaa7c1a372856a5e7f17a1388dec9cc4e18651fa1112f8366675f6e298","issue_t3_30h.py":"c1b567a020f6066d583ebca1804fd300171d5e2d4a75874a9ae3113f52a38d30","DRAFT_30H.txt":"4c618b78063e4e2497995754b2ba81b0546b47dc895610b7a73322bb6c483ca8","t3_once_30h.py":"ecac48e5e6addac96046e61c03a1b653cb9d0ec11bc21abf574db875c7f42ecc","SCOPE_30H.txt":"63aa9bc45716bd5ff0a648f9770160ad73ee4e8f5b6d55cb8b73d957744fa0ee"}.items():
    same(leaf,sha((D/leaf).read_bytes()),h)
pins={}; docs={}
for line in (D/'BASIS_30H.tsv').read_text('utf8').splitlines():
    tag,path,h,role=line.split('\t')
    raw=(T/path).read_bytes()
    same(tag+'.pin',sha(raw),h)
    pins[tag]=(path,h)
    if tag in ('C01','C02','C07','C08','C10','C12','C14','C27'):
        docs[tag]=raw.decode('utf-8-sig')
same('basis',len(pins),28)
for n in [1,6,9,11,13]:
    key='C%02d'%n
    rows=docs['C%02d'%(n+1)].splitlines()
    same(key+'.filled',rows[1],'draft sha256 after fill: '+pins[key][1])
    same(key+'.receipt',rows[-1],'RESULT: PASS')
same('owner dispatch','subset_k.Receiver' in docs['C01'].splitlines()[4],True)
same('only W10 queue',docs['C08'].splitlines()[10].split('\t')[:2],['W10','DenseTNT'])
# No original program body executed, no site, no process, no command or journal write.
sys.path.insert(0,str(D))
import route_30h as r
import issue_t3_30h as t
same('module location',t.REPO==T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath',True)
same('WR registered',t.WR,pins['C22'][1])
same('module set',set(t.MODULES)=={'shared_j','ports_j','w11_j','members_k','subset_k'},True)
for i in range(23,28):
    name,h=pins['C%d'%i]; path=Path(name)
    same(path.stem+'.pin',t.MODULES[path.stem],(path.parent.name,h))
api=next(v for v in ast.parse(docs['C27']).body if isinstance(v,ast.ClassDef) and v.name=='Receiver')
methods={v.name:[a.arg for a in v.args.args] for v in api.body if isinstance(v,ast.FunctionDef)}
same('four injected roles',methods['__init__'],['self','source','wr','commit','beside'])
same('call',methods['__call__'],['self','request','route','emit'])
src=ast.parse((D/'issue_t3_30h.py').read_bytes())
calls=[v for v in ast.walk(src) if isinstance(v,ast.Call) and isinstance(v.func,ast.Name) and v.func.id in ('Receiver','receiver')]
same('actual wiring',{v.func.id:[a.id for a in v.args] for v in calls},
     {'Receiver':['fetch','wr','save','adjacent'],'receiver':['q','routed','emit']})

def rejected(label,expected,fn):
    try:fn()
    except r.Stop as e:observed=str(e)
    else:observed='accepted'
    same(label,observed,expected)

def tag(n):return sha(('metadata-example-%d'%n).encode())
gates=tuple(r.Gate('DenseTNT',s,('example',str(s)),tag(i),True) for i,s in enumerate(r.SEEDS))
arms=(('N1','0'),('N1b','0'),('N2','0'),('N2','1'))
products=tuple(r.Product('DenseTNT',g.seed,k,j,tag(10+4*n+i),('one','two'),g.source,tag(90+i))
               for n,g in enumerate(gates) for i,(k,j) in enumerate(arms))
main=r.Main(r.SEEDS[1],gates[1].source,True,True,tag(60),tag(61))
p=r.Permit(main.seed,'symbol-release','symbol-entry',gates,products[::-1],main,100,tag(70))
named=r.admission(p)
same('original method and slot order',named==products[4:8],True)
rejected('one other gate','gate',lambda:r.admission(p._replace(gates=(gates[0]._replace(passed=False),)+gates[1:])))
rejected('missing other product','inventory',lambda:r.admission(p._replace(products=products[:-1])))
rejected('empty member','product',lambda:r.admission(p._replace(products=(products[0]._replace(members=()),)+products[1:])))
rejected('one changed target','target-T1',lambda:r.admission(p._replace(main=main._replace(usable=False))))
rejected('duplicate role','duplicate',lambda:r.admission(p._replace(products=products[:-1]+products[:1])))
rejected('string slot','seed',lambda:r.admission(p._replace(seed=str(main.seed))))

# Integer-only, fictional metadata. No scored contents. Only two rows have support.
slots=tuple(range(1,32)); outside=tuple(range(101,134))
ids=N(window='slot1',row='U',interval='I')
o=N(locator=ids,row=('origin',),interval='I')
def symbol(i):
    n=31 if i<3247 else 19 if i<4060 else 18
    L=33 if i<1121 else 29 if i<1260 else 28 if i<3247 else 0
    a,b=slots[:n],outside[:L]
    keys=(('S0',),)+tuple(('D',s) for s in a)+tuple(('R',s,k) for s in a for k in b) if i in (1,4000) else ()
    return N(name='slot'+str(i),slots=a,outside=b,final=i in (1,4000),L=L,
             common=keys,original=ids if i==1 else None)
windows=tuple(symbol(i) for i in range(5858))
rows=tuple(N(scenario=w.name,roster=(w.slots,w.outside),actions=w.common,u32=o.row,interval='I')
           for w in windows if w.final)
held=N(**main._asdict(),rows=rows)
arr=r.route(p,windows,held,(o,))
same('stable positions',[v[0] for v in arr.full],[1,4000])
same('one original',len(arr.heads)==1 and arr.heads[0][1] is o,True)
match,_,a,b=arr.heads[0]
same('matched counts',(len(a),len(b)),(992,992))
same('per-slot head',a[32][2],('N1',2,0))
same('pooled head',b[-1][2],('N1b',991))
same('slot order',b[0][3],slots)
same('first replacement',arr.full[0][2][2][1][32][2],('R',1,101))
same('second epsilon',arr.full[0][2][3][1][32][3],slots+outside)
rejected('missing original','U32-missing',lambda:r.route(p,windows,held,()))
rejected('wrong interval','U32',lambda:r.route(p,windows,held,(N(locator=ids,row=o.row,interval='J'),)))
rejected('wrong support order','stable',lambda:r.route(p,windows,N(**main._asdict(),rows=rows[::-1]),(o,)))
bad=N(**vars(windows[1]));bad.common=bad.common[:-1]+(('O',1),)
rejected('order action','physical',lambda:r._row(1,bad,named,rows[0],o,0))

# Only in-memory administrative frames. No holder, real releases, files or child.
intent=t._intent(p,[7,11],tag(71),10,9)
q=t._request(intent,18)
frames=tuple(t.arm(q,n,v,tag(n+100)) for n,v in enumerate(named))
last=t.total(q,frames,tag(90))
def expected(s,c,gs,z):
    return (s,c,gs,z)==(p,q,frames,last)
ok=t._finish(p,q,named,frames,last,100,0,expected)
same('timely receipt',ok['worker']==18 and ok['exit']==0,True)
rejected('late zero','worker-exit',lambda:t._finish(p,q,named,frames,last,101,0,expected))
rejected('nonzero','worker-exit',lambda:t._finish(p,q,named,frames,last,100,1,expected))
rejected('missing group','incomplete',lambda:t._check(q,named,frames[:3],last))
rejected('wrong worker','arm-binding',lambda:t._check(t._request(intent,19),named,frames,last))
rejected('wrong release','arm-binding',lambda:t._check(t._request(dict(intent,release='different'),18),named,frames,last))
rejected('different return','return-binding',lambda:t._check(q,named,frames,dict(last,groups=last['groups'][::-1])))
rejected('private confirmation','custody',lambda:t._finish(p,q,named,frames,last,100,0,lambda *a:False))
same('old modules loaded',any(n in sys.modules for n in t.MODULES),False)
print('30H administrative and symbolic boundary only. No consume, reserve, host access, old trial or score.')
