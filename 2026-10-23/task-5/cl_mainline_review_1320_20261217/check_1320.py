"""CL1320 independent local review. Only listed documents, code and administrative receipts.
Never run a reader. Math check uses only fabricated values and selected arithmetic definitions.
"""
import ast, csv, hashlib, re, zipfile
from pathlib import Path
from collections import Counter
from datetime import datetime,timedelta
from types import SimpleNamespace
from itertools import product
from math import isclose
T=Path(__file__).resolve().parents[1] if '__file__' in globals() and __file__!='<stdin>' else Path.cwd()
J=T/'cl1320_keyan10'
S=J/'supplement'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def lines(p): return p.read_text(encoding='utf-8-sig').splitlines()
idx=J/'INDEX_CL1320.tsv'
rows=list(csv.DictReader(lines(idx),delimiter='\t'))
assert len(rows)==len(set(x['relative_to_T5'] for x in rows))==243
pkg={'INDEX_CL1320.tsv':idx}
scan=[]
for x in rows:
    p=T/x['relative_to_T5']
    assert p.resolve().is_relative_to(T.resolve()) and p.suffix.lower() in {'.md','.txt','.tsv','.diff','.sha256','.out','.log','.sh','.json','.py','.csv','.status',''},p
    assert (int(x['bytes']),x['sha256'])==(p.stat().st_size,sha(p)),p
    if x['status']=='package':pkg[p.relative_to(J).as_posix()]=p
    if p.suffix in ('.py','.diff') and x['status']!='rejected_preserved_only':scan.append(p)
print('indexed local files',len(rows),'digests and sizes OK including preserved rejects',sum(r['status']=='rejected_preserved_only' for r in rows))
z=J/'CL1320_20261217.zip'
with zipfile.ZipFile(z) as f:
    assert sorted(f.namelist())==sorted(pkg)
    for name,p in pkg.items():assert f.read(name)==p.read_bytes()
print('ZIP entries',len(pkg),'match',sha(z))
print('summary',sha(J/'SUMMARY_CL1320_r2.md'))
assert (J/'OWNER_SECTION2.txt').read_bytes()==b''.join((T/'cl_mainline_next_after1319_20261217/NEXT_KEYAN10_AFTER_CL1319.md').read_bytes().splitlines(True)[31:51])
print('owner section exact 32-51')
ab=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1318_dense/AB.sha256'
for p,root in ((ab,ab.parent/'AB'),(T/'cl1319_keyan10/K6_r3.sha256',T),(S/'SUPPLEMENT.sha256',S),(S/'WF_LAYOUT.tsv',T)):
    for r in lines(p):
        h,*_,path=r.split()
        assert sha(root/path)==h,path
    print('manifest',p.name,len(lines(p)))
for name in ['wf','heldout','t1','report','aggregate','confirm_signed_budget','accept_restricted_summary']:
    pattern=r'\b(?:gain20|arm20)\.'+name+r'\s*\(|\bfrom\s+(?:[.\w]*gain20|[.\w]*arm20)\s+import\s+.*\b'+name+r'\b'
    if name in ['confirm_signed_budget','accept_restricted_summary']:pattern=r'def\s+'+name+r'\s*\('
    print('direct syntax',name,[p.name+':'+str(n) for p in scan for n,line in enumerate(lines(p),1) if re.search(pattern,line)])
print('active .py or .diff scanned',len(scan),'not a runtime trace')
p=S/'gain20.py'
assert sha(p)=='2b84beab945280e86ba43eeab7e0c051d056b3ce8ff756f727d259a810d5950a'
code=ast.parse(p.read_bytes())
assert all(isinstance(x,(ast.Expr,ast.ImportFrom,ast.Assign,ast.ClassDef,ast.FunctionDef)) for x in code.body)
m={}
exec(compile(code,'arithmetic','exec'),m)
w=m['plan_weights'](SimpleNamespace(keys=[1,2,3,4],vday=['A','A','A','B'],recording=['x','x','y','x'],n=4))
assert w==[.125,.125,.25,.5]
for x,y in product(range(-3,4),repeat=2):
    t=(x,y,x-y)
    base=m['single']([t],[1.],t,1e-10)
    v=m['derive'](x-y,base)
    assert v['R']==min(10,10-y)-(10-x)
    assert v['net_improve']==max(0,x)-max(0,y) and v['net_avoid']==max(0,-y)-max(0,-x)
    assert base['p']+base['q']==max(0,x-y)
triples=[(2.,-3.,5.),(-2.,2.,-4.),(0.,0.,0.),(1.,1.,0.)]
pt=[sum(a*b for a,b in zip(w,u)) for u in zip(*triples)]
b=m['single'](triples,w,pt,1e-12)
report=m['report']
for k in (1,2,3):
    ss=m['SEEDS'][:k]
    c=report(ss,{str(s):b for s in ss},{s:pt[2] for s in ss})['combined']
    assert (c is not None)==(k>=2)
    if c:assert c['R']==sum(a*min(x,d) for a,(x,y,d) in zip(w,triples))
assert report(ss,{str(s):b if s!=ss[-1] else None for s in ss},{s:pt[2] for s in ss})['combined'] is None
print('49 synthetic pairs, nonuniform hierarchy',w,'pooling 1/2/3, missing OK. Generic report pools two supplied systems. nuPlan caller must require all three.')
d=float(lines(T/'cl1303_keyan10_mainlines/paper/BANDS.tsv')[25].split('\t')[3])
floors=[float(x.split()[7]) for x in lines(T/'cl_mainline_fable_followup_20261217/VERIFY_GAIN.txt')[10:13]]
print('published D',d,'rounded nine-cell floors',floors,'approx R ceiling',d-sum(floors)/3)
rc=lines(T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/n0_entry/records/cl1320_post01')
a=[list(map(int,re.findall(r'=(\d+)',x))) for x in rc[10:14]]
print('B1 07 windows/actions',sum(x[0] for x in a[2:]),sum(x[1] for x in a[2:]))
for n,plan in enumerate([57357765632,46555235840]):
    print('disk',n,'remaining after plan B',int(rc[19+n].split()[1])+sum(x[n+2] for x in a)-plan)
for av,total in [(sum(x[1] for x in a[2:]),3299254),(min(x[1] for x in a[2:]),1649627)]:
    done=datetime.fromisoformat(rc[9])+timedelta(seconds=(2*total-av)*7387/av+2*54.06)
    print('B1, then B3 if immediate',done.isoformat(timespec='seconds'),(done+timedelta(seconds=14291)).isoformat(timespec='seconds'))
# Pure math adapters only. No I/O, reader, official controls or model. Synthetic triples.
ss=m['SEEDS']
def verify(base,who):
    assert list(base)==list(map(str,who))
    for o in base.values():
        assert all(isclose(o[k],v,abs_tol=1.e-10) for k,v in zip(m['BASE'],(0,3,2,3)))
    if who: assert isclose(m['report'](who,base,{s:5. for s in who})['per'][str(who[0])]['R'],2.)
def fake_points(v):return {k:{'point':v} for k in ['average',*map(str,ss)]}
pop=SimpleNamespace(n=4817,keys=range(4817),vday=[1]*4817,recording=['r']*4817)
loss={s:{a:[v]*pop.n for a,v in [('C-med',10.),('N6',13.),('S',8.)]} for s in ss}
verify(m['heldout'](pop,loss,{'S-N6':fake_points(5.),'N6-C-med':fake_points(-3.)}),ss)
class Mock(list):
    shape=(5858,8)
    def __getitem__(self,key):
        if isinstance(key,tuple):return [r[key[1]] for r in self]
        return super().__getitem__(key)
mat=Mock([[1.,1.,-3.,-2.,5.,2.,3.,0.]]*5858)
tr={'W1':2.,'W4':-3.,'W2':5.}
keys=[{'id':i,'index':i,'fold':i%5,'F0-29':tr} for i in range(7)]
for bits in product((0,1),repeat=3):
    ok=tuple(s for s,b in zip(ss,bits) if b)
    gate={s:{'pass':s in ok} for s in ss}
    parts=[(s,SimpleNamespace(gate=gate[s],duals=(mat,mat,1e-9),**{k:[v]*5858 for k,v in tr.items()})) for s in ss]
    verify(m['wf'](parts,gate),ok)
    for name in ['DenseTNT','NDPNet']:
        fake=[dict(scope='T1',model=name,seed=s,gate=gate[s],scenes=keys,census=[(i,True) for i in range(len(keys))]) for s in ss]
        view={'F0-29':{k:dict(point=v) for k,v in tr.items()}}
        combined=dict(model=name,passing=ok,per_seed={str(s):dict(views=view) for s in ok})
        verify(m['t1'](fake,combined,1e-9),ok)
print('fabricated scalar adapters only: heldout 3, wf and T1 8 gate masks OK. No reader, control or data.')
