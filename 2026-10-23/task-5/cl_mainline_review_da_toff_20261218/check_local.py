"""From T5: python -I -B cl_mainline_review_da_toff_20261218/check_local.py
Only public code, supplied synthetic fixtures, previously approved summaries and administrative receipts.
In-memory MTR bridge, no production files/inputs, no grading or prediction on research data.
"""
import ast,csv,io,json,math,sys,types,re,__future__,importlib,hashlib
from pathlib import Path
from types import SimpleNamespace as NS
from fractions import Fraction as F
import numpy as np
here=Path(__file__).resolve().parent
root=here.parent
key=root/'cl1329_keyan11'
r=key/'REPORT_DA_TOFF_KEYAN11_20261218_r2.md'
cr=r.with_name('CLAIMS_'+r.stem+'.txt')
d=key/'da29/r2'
f=d/'e2e_03/fit29'
def read(x):return x.read_text('utf-8-sig')
def h(x):return hashlib.sha256(x.read_bytes()).hexdigest()
def eq(a,b,eps=1.e-9):assert math.isclose(float(a),float(b),rel_tol=0,abs_tol=eps),(a,b)
def table(x):return list(csv.DictReader(io.StringIO(x),delimiter='\t'))
claims=[s.split(' | ') for s in read(r).splitlines() if ' | sha | ' in s]
assert h(r) in read(cr) and read(cr).strip().endswith('RESULT: PASS')
for label,op,loc,pin in claims:
    assert loc.startswith('T5\\') and pin==h(root/loc[3:]),label
print('Python',sys.version.split()[0],'NumPy',np.__version__,'synthetic only, PCG64(20261115), 20000 draws x 10 toy rows')
print('report sha256',h(r),'receipt sha256',h(cr),'matched claims',len(claims))
for x in (d/'e2e_03/E2E_CHECKS.txt',d/'parent_02/PARENT_CHECKS.txt'):
    lines=read(x).splitlines()
    assert all(l.startswith('ok ') for l in lines[:-1]) and lines[-1]==f'checks={len(lines)-1} failed=0'
    print('reported checks (not independent runs):',x.name,lines[-1])
overlay=read(d/'cand/mtr/OVERLAY.tsv').splitlines()
for line in overlay:
    pin,name=line.split()
    assert h(f/name)==pin
    if name in ('main.py','three.py'):assert pin==h(d/'cand/mtr'/name)
assert h(d/'executed29.py')==h(f/'executed29.py')
print('MTR copied module hashes matched manifest',len(overlay))
# Exact arithmetic from literals. No delivered calculation function used here.
data={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(read(d/'run_e2e_r3.py')).body if isinstance(n,ast.Assign) and n.targets[0].id in ['DATA','TOY_A','TOY_X','TOY_Y']}
D=data['DATA'];seeds=tuple(D)
def average(v):return sum(v,F(0))/len(v)
def direct(rows):
    v=[]
    for k,x,y in rows:
        x,y=map(lambda t:F(str(t)),(x,y));a=int(k in 'XZ');delta=x-y
        plus=lambda q:max(0,q)
        v.append((delta,a*delta,(1-a)*abs(delta),(1-a)*delta,a*y,(1-a)*plus(y),(1-a)*plus(-y),a*(plus(x)-plus(y)),a*(plus(-y)-plus(-x)),a*(x-plus(y)),a*abs(delta),a*abs(y)))
    return dict(zip('W2_mm D_A_mm T_off_mm D_off_mm N_A_vs_C_mm u_off_mm v_off_mm a_A_mm b_A_mm R_A_mm absD_A_mm absY_A_mm'.split(),map(average,zip(*v))))
def wanted(sdata):
    out={str(s):direct(rows) for s,rows in sdata.items()}
    out['mean']={k:average([v[k] for v in out.values()]) for k in next(iter(out.values()))}
    return out
def compare(txt,expected):
    truth=table(txt);assert [r['member'] for r in truth]==list(expected)
    for row in truth:
        for k,v in expected[row['member']].items():eq(v,row[k])
    return sum(map(len,expected.values()))
w=wanted(D)
for name in ('E2E_T1.tsv','E2E_MTR.tsv','E2E_TOY.tsv'):
    q=w
    if name=='E2E_TOY.tsv':
        q=wanted({s:[('X' if a else 'M',x,y) for a,x,y in zip(data['TOY_A'],data['TOY_X'],data['TOY_Y'][j%2])] for j,s in enumerate(seeds)})
    print('independent exact arithmetic',name,compare(read(d/'e2e_03'/name),q),'cells. DA T_off b_A per seed, mean:',[(str(z['D_A_mm']),str(z['T_off_mm']),str(z['b_A_mm'])) for z in q.values()])
# Import only pinned in-memory numerical modules. No study reader, launcher, credential or private receipt.
for p in (root/'cl1323_keyan10',root/'cl1324_keyan10',root/'cl1324_keyan10/dense',root/'cl1321_keyan10/candidate/t1',root/'cl1320_keyan10/supplement',d,d/'e2e_03'):
    sys.path.insert(0,str(p))
pkg=importlib.import_module('fit29')
if sys.version_info<(3,10):
    path=f/'analysis_core.py'
    mod=types.ModuleType('fit29.analysis_core')
    mod.__file__,mod.__package__=str(path),'fit29'
    sys.modules[mod.__name__]=mod
    exec(compile(path.read_bytes(),str(path),'exec',flags=__future__.annotations.compiler_flag,dont_inherit=True),vars(mod))
    pkg.analysis_core=mod
from fit29 import main as core,three,dual,executed29 as e
import mtr_parent29 as parent,paper29
print('Imports verified for main, three, dual, independent and parent',*[h(Path(x.__file__))[:10] for x in (core,three,dual,core.independent,parent)])
# Supply only the interfaces that would need decoding or fits, matching the original dimensions.
n=10
ids=tuple(f'mock-{i}' for i in range(n))
def reduced(lib,model,m,raw,y,cv,o,cuts,i):
    L=int(m.kind!='E')
    k=1+31*L
    loss=NS(J=np.zeros(k),last=np.zeros(k))
    return NS(L=L,key=m.sid,kind=np.array([0]+[2]*(k-1)),X=np.zeros(36),loss=loss,y=y)
def fitted(lib,rows,train,shared,seed):
    x,y=np.array([(x,y) for kind,x,y in D[seed]],float).T
    acted=np.array([k in 'XZ' for k,x0,y0 in D[seed]])
    base=np.arange(n)*.125-1
    z=NS(gate={'pass':True},stats={},W1=x,W4=y,W2=x-y,W3=base+.375)
    z.fit=NS(acted={'S|F0':acted},s_choice=np.where(acted,3,-1),baseline=base,external=z.W3,totals={'S|F0':base+x,'N6|F0':base+y})
    z.placebo=({(m,k):np.zeros(n) for m in ('swap','native') for k in ('true','donor','sign','rot')},)
    return z
def review(rows,source,z,seed,*args):
    return {k:v.copy() for k,v in dict(W1=z.W1,W2=z.W2,W4=z.W4,W3=z.W3,C=z.fit.baseline).items()}
core.native.reduce_window=reduced;core.native.fit_seed=fitted;core.independent.review=review
def view(seed):
    stream=[]
    for i,(kind,x,y) in enumerate(D[seed]):
        m=NS(sid=ids[i],superset_index=i,ego='ego',slots=['ego'],outs=[],selected_ids=(),kind=kind)
        stream.append((m,dict(traj=np.full((1,1,30,2),0.1),top1=[0]),np.zeros((30,2)),None,None))
    return NS(model='MTR',seed=seed,stream=iter(stream),table=(None,None),tolerance=(1e-9,1e-9),cuts=None,independent=())
class Sink:
    def __init__(self): self.out={}
    def receive_primary_once(self,text):
        assert not self.out;self.out['main']=text;return True
    def receive_supplement_once(self,text):
        assert list(self.out)==['main'];self.out['supp']=text;return True
draws=np.random.Generator(np.random.PCG64(20261115)).integers(0,n,size=(20000,n))
views={s:view(s) for s in seeds}
result=three.collect(core,'MTR',ids,tuple(range(n)),views,draws)
sink=Sink()
code,message=parent.close(result,dual.COLUMNS,paper29,sink)
assert code==0 and list(sink.out)==['main','supp']
assert compare(sink.out['supp'],w)==48
print('Real candidate call chain: three.collect > one > summarize_one > executed_share > compact > joint > dual > attach_executed > parent.close; sink',list(sink.out),code)
print('Replaced only reduce_window, fit_seed, independent.review with synthetic fixtures. No certificate, deployment, production grading or transport.')
for row,extra in zip(table(sink.out['main']),table(sink.out['supp'])):
    for k in ('W1','W2','W4','B','W3','N6_S0','S_S0','B_minus_W3'):
        assert all(row[k+suffix] for suffix in ('_mm','_lower_mm','_upper_mm'))
    eq(row['W2_mm'],extra['W2_mm'])
    print('MTR bridge',row['member'],'W2 DA T_off b_A',*[round(float(extra[k]),8) for k in ['W2_mm','D_A_mm','T_off_mm','b_A_mm']])
# Counterexamples from the handoff. These are tests of checks, not evidence on the actual predictions.
x=[0.,0.,1.];y=[2.,-2.,0.];dd=[-2.,2.,1.];a=[True,False,True];bad=[False,True,True]
for value in (a,bad,[None,False,True],[1,0,1]):
    try:
        got=e.one(x,y,dd,value,a,[1./3]*3,1e-9,count=2)
        print('mask',value,'absent' if got is None else str(got['D_A']))
        if value is a:eq(got['D_A'],F(-1,3))
        else:assert got is None
    except e.Mismatch as err:print('mask',value,'refused',str(err));assert value is not a
eq(e.one(x,y,dd,bad,bad,[1./3]*3,1e-9,count=2)['D_A'],1)
print('The same co-corruption of flag AND action still passes. No such production event established.')
