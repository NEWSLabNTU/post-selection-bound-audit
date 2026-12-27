"""Only ref22 synthetic_r3 PC fixture. No real input or publication."""
import sys,json,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[5]
U=T/'cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/ref22'
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
assert sha(U/'synthetic_r3.py')=='f037bf1f90193a43c253f1778ec7050f76084543b32a3f511422e85b35019c22'
sys.path.insert(0,str(U))
import synthetic_r3 as x
import numpy as np
wf=sys.modules['wfday']
def load(name,path,pin):
    m=x.load('wfday.'+name,path,pin)
    setattr(wf,name,m)
    return m
load('inpass',D.parent/'r2/inpass.py','86ddd6213c4f736973a382b36d06c724a4a2f6d6fc6ed5af70d99a2425de9106')
load('join_stats',T/'cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_stats.py','fce6020c672465f8592692543daaf175ab4d70bf2c1931b377fd9a768845f8f1')
for name in ('fullpass','strata','points','wording','join22'):
    path=D/(name+'.py')
    load(name,path,sha(path))
exp=load('exp',T/'cl1330_keyan10/wf/approval22/addenda/exposure_r2.py','585f2397b415137682ef28c75fd2198ab0a430b273a5cd76ccfed3bbd64e7302')
packages={}
seal={}
def write(binding,pair,package):
    packages[pair[0]]=package
    return x.write(binding,pair,package)
def commit(binding,pins,data,pin):
    seal.update(blob=data,pin=pin)
    return x.commit(binding,pins,data,pin)
locked=x.own.lock(x.metadata,x.ls,(x.load_window(x.H/'cache',r) for r in x.cache['windows']),x.models,x.C,x.fv)
store=x.Pairs(x.metadata,x.ls,x.ctx.permit['output_binding'],locked,x.own.DELTA_WF,x.adapter,write,commit)
def opened(t,b):
    assert t==x.token and b==store.binding
    return store
x.app.application(x.ctx,dict(project=x.p),x.NS(verified_first_success=x.mock_archive,open_private_staging=opened),x.token)
assert store.closed and len(packages)==3
rows=x.rows
flags={(r['city'],r['day']):dict.fromkeys(exp.FLAGS,(True,False,None)[i%3]) for i,r in enumerate(rows)}
hits={r['key']:dict(tight=i<1,wide=i<5) for i,r in enumerate(rows)}
E=exp.stage(x.metadata,flags,hits,source_sha=x.ident('src'),comparison_sha=x.ident('comparison'))
pin=exp.digest(E)
actual=[dict(key=r['key'],bits=[1]*30,scene_bits=[1]*30,eligible=True,N=31+r['excess']) for r in rows[::-1]]
cities={}
for c in set(r['city'] for r in rows):
    grp=[r for r in rows if r['city']==c]
    n=len(grp)
    cities[c]=dict(requested=n,built=n,failed=0,reasons={},candidate=n,partial=0,qualified=n,
                   replaceable=sum(r['excess']>0 for r in grp),active_days=n,no_eval_days=0)
comparison={'checks':{'pass':True,'bits_checked':30*len(rows)},'cities':cities}
calls=[]
count={s:0 for s in packages}
def raw(**kw):
    assert kw['key']==rows[len(calls)]['key'] and kw['predictions_by_seed'] is pred
    assert kw['target_xy'] is y and kw['mask30'] is mask and kw['mask_accepted']==bool(mask.all())
    calls.append(kw['key'])
def metrics(s,i,k,m,why):
    assert m.shape==(len(packages[s]['windows'][i]['actions']),3)
    assert not m.flags.writeable and why is None
    count[s]+=len(m)
def create(f,g):
    return wf.join22.Registered(seal['blob'],seal['pin'],packages,comparison=comparison,actual=actual,full_actions=f,s3=g)
ok=create(metrics,raw)
fault=create(lambda *args:None,lambda **kw:None)
for i,r in enumerate(rows):
    pred={s:l.read_predictions(l.windows[i]) for s,l in x.ls.items()}
    y=np.full((30,2),i/1000.)
    mask=np.ones(30,bool)
    ok.push(r['key'],pred,y,True,mask30=mask)
    if i==0:mask[14]=False
    fault.push(r['key'],pred,y,True,mask30=mask)
z=ok.finish()
bad=fault.finish()
f=ok.projection()
o=exp.summarize(E,pin,f)
assert len(o['joint'])==81 and o['exclusions']['wide']['hit']['windows']==5
assert len(calls)==101 and set(count.values())=={10952}
assert bad['postjoin_faults']=={'mask':1}
assert bad['points']['support']['windows']==101 and bad['points']['average']['N6-C-med'] is None
assert z['points']['O3_pairs']==[[11,None],[12,None],[1,1]]
assert z['points']['systems'][x.SEEDS[-1]]['O3']['tau'][1]=='+inf'
assert len(z['strata']['B1'])==3
for key in ('P_diff','actual_J'):
    assert len(z['strata'][key]['average'])==23
    for name,item in z['strata'][key]['average'].items():
        for field,val in item.items():
            if val is not None:
                assert all(z['strata'][key][s]['cells'][name]['metrics'][field]['status']=='shown' for s in x.SEEDS)
assert len(z['bands']['tables'])==16
assert 'AutoBot' in z['bands']['tables']['N6-M1']['average']['note']
assert len(z['strata']['speed']['average'])==3
x.reject(ok.finish)
p=wf.strata.Support(ok)
for n,unique,passed in [(29,5,False),(30,4,False),(30,5,True)]:
    p.day=np.arange(p.n)%unique
    m=np.arange(p.n)<n
    assert (p.stat(np.ones(p.n),m,True,True,True)['value'] is not None)==passed
assert wf.strata.quant(np.ones(100),np.ones(100,bool))[1]['status']=='degenerate'
print('SYNTHETIC_ONLY ref22->Registered PASS 3x101x10952 physical rows, S3 same object=101, metrics=3, cells=64 O3 undef/undef/inf, full mask loss=101 kept NA, O4/5/13=2x(15+8), O8=3, O10/O16/O19/B1-3, exposure_r2=4+81+2, 29x5/30x4 suppressed 30x5 shown')
print('private_mock_aggregate_sha256',hashlib.sha256(json.dumps(z,ensure_ascii=True,allow_nan=False).encode()).hexdigest())
