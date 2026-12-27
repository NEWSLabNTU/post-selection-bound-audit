"""PC synthetic only. Exercise actual five-bin x three-menu and true margins.
30 observations per cell over five days with unequal recording and window weights.
"""
import sys,math,hashlib,types,importlib.util
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np

D=Path(__file__).resolve().parent
T=D.parents[3]
sys.path.insert(0,str(D))
import predictions22 as p
assert not sys.flags.optimize
Z=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
assert sha(D/'predictions22.py')=='cc9e3df254954e8965db1dffaa185e50ed16758c6ae0dd29e16066ea84be4e00'
assert sha(Z/'BINDINGS.tsv')=='7a46237f55d9a969d131169a591144d35e0598312ead7d03bf2229b006f6f408'
mods={Path(v[2]).stem:(T/v[2],v[1]) for v in [line.split('\t') for line in
            (Z/'BINDINGS.tsv').read_text().splitlines()[1:]] if v[0]=='wfday'}
root=types.ModuleType('positive')
root.__path__=[]
sys.modules['positive']=root
for name in ('day_bands','stat_inference','postlabel_analysis','adapter','join_stats','strata'):
    f,h=mods[name]
    assert sha(f)==h
    spec=importlib.util.spec_from_file_location('positive.'+name,f)
    obj=importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=obj
    setattr(root,name,obj)
    spec.loader.exec_module(obj)
u=root.strata
rows=[]; dif=[]; j=[]; high=[]
for q in range(5):
    for b,L in enumerate((19,44,45)):
        for day in range(5):
            for t in range(6):
                # one observation in the first recording, five in the second.
                rows.append(dict(vehicle_day=str(day),recording=(day*2+int(t!=0)),L=L,L_band=b))
                dif.append(q*90+b*30+day*6+t)
                j.append(10. if t==0 else 2.)
                high.append(float(b+1) if t==0 else 0.)
a=np.array
n=len(rows)
v=NS(n=n,rows=dict.fromkeys(p.SEEDS,rows),v0=np.ones(n))
support=u.Support(v)
quint,status=u.quant(a(dif),support.r)
assert status['status']=='defined'
seen={'acted':np.ones(n,dtype=bool)}
z={'strata':{'P_diff':{}},'bands':{'tables':{}}}
for tag,val in (('S-C-med',4.),('S-N6',0.5),('N6-W-N6-recording',3.),('S-W-S-recording',2.)):
    z['bands']['tables'][tag]={k:dict(status='defined',point=val,integrity_error=None)
                               for k in [*map(str,p.SEEDS),'average']}
def fill(h):
    vals={name:np.zeros(n) for name in ['C-med-S0','N6-C-med','S-N6']}
    vals.update(H=a(h),J=a(j))
    return u.grouped(support,dict(N6=seen,S=seen),vals,u.grid(support,quint))
for seed in p.SEEDS:
    g=fill(high)
    z['strata']['P_diff'][seed]=g
    for i in range(1,6):
        for name,ratio in [('1-19',1/12),('20-44',2/12),('45+',3/12),('all',2/12)]:
            value,why=p.ratio(g['cells']['Q%d|%s'%(i,name)])
            assert not why and math.isclose(float(value),ratio)
result=p.check(z)
assert result['high_L']=={'wins':15,'comparable':15,'planned':15,'hit':True}
assert result['within_25']['hit'] and not result['missing_cells']
print('5x3 x 3 seeds: 45/45 exact-cell and 15/15 margin hand checks; 30 windows, 10 recordings, 5 days per cell; H/J=1/12,2/12,3/12; margin 2/12')
h=a(high)
h[0]=np.nan
z['strata']['P_diff'][p.SEEDS[0]]=fill(h)
out=p.check(z)
assert out['high_L']['comparable']==14 and out['high_L']['hit'] is None
assert out['within_25']['hit'] is None and len(out['missing_cells'])==2
assert {r[2] for r in out['missing_cells']}=={'not displayed','different support'}
print('one nonfinite H -> low cell 29, margin H=89 J=90, neither event inferred; no pooled replacement')
print('SYNTHETIC ONLY PASS',sys.version.split()[0],np.__version__)
