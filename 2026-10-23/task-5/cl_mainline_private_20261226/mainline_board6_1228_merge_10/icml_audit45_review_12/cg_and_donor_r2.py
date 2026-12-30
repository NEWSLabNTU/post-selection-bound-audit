"""Source-level inspection, grid counts and wholly artificial mm examples. No project import."""
from pathlib import Path
import ast,math,hashlib,sys,re
from types import SimpleNamespace

def ck(n,v,expected):
    print(n,'observed',v,'expected',expected)
    assert v==expected
def source(p,h):
    b=Path(p).read_bytes()
    ck(p,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig')

src={k:source(*v) for k,v in {"4038":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_primary29h.json","e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"],"5800":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_primary_29n.json","4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"],"6148":["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_SIGN_AND_ENGINE_29N.md","201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"],"6178":["cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\PLAN_N.md","4bd5ad938714321462109496617dacf3fa3fc84e7696d56fcd5907b1d32bc63b"],"6180":["wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\code\\cl449\\fitcore.py","90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5"],"6184":["wayformer_posttraining_ports\\policy31\\cl1206_7b\\fit241\\plan.md","405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"],"6185":["cl1330_keyan10\\wf\\WF241_RECEIPT_r2.md","612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce"],"6218":["cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\n.tsv","3eef8ff785cb8fe24bd76031a8e7e22b562b95eaa9ec7154746c6e354798f563"],"6219":["cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\records\\n.txt","5e24fbb82bf7b482c9c6a4ddac404f40847c1434951d4cf8e5e0d9b30d6efcef"],"join_n.py":["cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\join_n.py","c48b290a19bc0e79c6868edbafa8e32a538d6ecdd9bc272e2debad6b2461a09b"],"core_n.py":["cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\core_n.py","539f32bcbbda92c96c60caa059e0db01c4206ca3a17b9e673c2d351d795469ba"]}.items()}
print('Python',sys.version)
fc=ast.parse(src['6180'])
grid={n.targets[0].id:ast.literal_eval(n.value) for n in fc.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('ALPHAS','LAM8','N_GRID','N_FOLDS','KAPPAS')}
a,l,t,k=len(grid['ALPHAS']),len(grid['LAM8']),grid['N_GRID'],grid['N_FOLDS']
ck('ridge/step/gates/folds',(a,l,t,k),(5,8,12,5))
ck('lambda positive in CG grid',all(q>0 for q in grid['LAM8']),True)
ck('legacy N6 kappa grid contains zero',0 in grid['KAPPAS'],False)
ck('candidate rows per seed incl repeated thresholds',a*l*t,480)
ck('upper ridge fits counting one full refit per seed',a*k+1,26)
n,days=map(int,(re.search(r'(2,915) 个 dev 锚点.*?(40) 个车日',src['6184']).group(1,2)[i].replace(',','') for i in (0,1)))
ck('original number of windows and days',(n,days),(2915,40))
ck('three independent passes one get per window per seed, projected not executed',3*n,8745)
ck('aggregate of original slot-bound elapsed times in seconds, not a new timing',sum(map(int,re.findall(r'\| (901) 秒 \|',src['6185']))),2703)

# Two folds of one-dimensional constant forecasts provide no empirical claim. Positive residual => subtract p.
def gain(r,p,tau):
    return abs(r)-abs(r-p) if abs(p)>tau else 0
ck('test row: residual 4, predicted residual 6, tau=1; lambda half, unit, two',
   [gain(4,6*lam,1) for lam in (0.5,1,2)],[3,2,-4])
ck('lambda mistakenly set to zero never reconstructs those cases',gain(4,0,1),0)

# Evaluate only the actual pure aggregation functions. No untrusted imports or I/O from the joined files.
s=src['core_n.py']
tree=ast.parse(s)
fns=[f for f in tree.body if isinstance(f,ast.FunctionDef) and f.name in ('support','level')]
ck('extracted pure aggregation functions',[f.name for f in fns],['level','support'])
from collections import defaultdict
def mean(x):return math.fsum(x)/len(x)
env={'j':SimpleNamespace(mean=mean),'defaultdict':defaultdict,'S':(6,7,8)}
exec(compile(ast.Module(fns,type_ignores=[]),'two_synthetic_functions','exec'),env)
wins=[dict(recording='A',vehicle_day='d1'),dict(recording='B',vehicle_day='d2')]
live=[True,True]
def aggregate(rows):return env['support'](wins,live,live,rows)
def row(h):
    q={k:h for k in ('H','H_nat','H_C','AM')}
    q.update({k+'_prime':h/2 for k in list(q)})
    q['draw']=(1,)*20
    return q
rows={s:[row(2),row(4)] for s in env['S']}
ck('full two-day H before donor-only fault',aggregate(rows)['full']['H']['average'],3.0)
rows[6][0]=None # emulate whole record lost on certificate, per join_n.py 27-28, 90-91 and 124-125
u=aggregate(rows)
ck('current full H after losing one entire certificate record',u['full']['H']['average'],None)
ck('current ratio when broken',u['ratios']['H']['average']['ratio'],None)
rows[6][0]=row(2)
rows[6][0]['H_prime']=None # isolate the undefined directional scalar without changing list membership
u=aggregate(rows)
ck('retain H and membership, withhold affected ratio',(u['full']['H']['average'],u['n_common'],u['ratios']['H']['average']['ratio']),(3.0,2,None))
# Norm zero for donor, nonzero recipient. With a one-sided menu, two possible directions give different maxima.
r=4; ds=(0,4)
v=[r-min(abs(t-d) for d in ds) for t in (r,-r)]
ck('two opposite limiting directions, same recipient radius',v,[4,0])
print('Only local source and synthetic fixtures, no site, no data, no realistic fit. RESULT: PASS')