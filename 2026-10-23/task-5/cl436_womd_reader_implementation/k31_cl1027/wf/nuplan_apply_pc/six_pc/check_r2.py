"""CPU synthetic fixtures only. No external receiver or saved measurements."""
from pathlib import Path
import sys,hashlib
import numpy as np
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from six_r2 import Six, derive, SEEDS, ARMS
audit=here.parents[4]/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/audit22'
src=(audit/'integration.py').read_bytes()
assert hashlib.sha256(src).hexdigest()=='9cbc8c0b3317ff2ac05420e600ed7383618afd2a6b498b582482c7d176c05311'
for name,pin in [('fullpass','35461ddadad1ff9584cd2fac3a78b431abc15e6341e8965402d8a0577ea80b9b'),
                 ('join22','3e40f3ea5bba16c36e2b84372a09f62f7bd69947ccd4d07fe67fed5028379c78')]:
    assert hashlib.sha256((audit/(name+'.py')).read_bytes()).hexdigest()==pin
__file__=str(audit/'integration.py')
exec(compile(src.split(b'ok=create(metrics,raw)')[0],__file__,'exec'))
marks=set()
original={}
def check(s,i,key,m,rc,sse,arms,why):
    assert why is None and m is original.pop(s)
    assert arms.shape==(6,4) and not (m.flags.writeable or arms.flags.writeable or rc.flags.writeable)
    tr,p,k=pred[s]
    a=packages[s]['private']
    marks.add((bool(len(rc)),bool(a['S']['acted'][i])))
    nr=31*rows[i]['excess']
    assert len(rc)==nr
    j=int(a['S']['ungated_row'][i]) if a['S']['acted'][i] else 0
    rawxy=tr[np.arange(len(k)),k,:30,:2].astype(np.float64)
    np.testing.assert_allclose(sse,np.sum((rawxy[0]-y)**2)*1e6)
    vals=sink.losses[s][key]
    for idx,nm in enumerate(('C-med','N6','n6u',sink.rows[s][i]['arms']['S'],'M1','M2')):
        if nm in vals: assert arms[idx,0]==vals[nm]
    for t in range(32,len(k)):
        if 'b:'+str(t) in vals:assert vals['b:'+str(t)]==rc[t-32]
    for idx,(nm,b) in enumerate(zip(ARMS,[0,0,0,j,0,0])):
        path=(a['C_med'][i] if nm=='C-med' else a['C_med'][i]-a['N6']['ungated_step'][i]
              if nm=='n6u' else a[nm]['output'][i])
        raw6=tr[b,:,:30,:2].astype(np.float64)
        shifted=raw6+(path-rawxy[b])
        dist=np.sqrt(np.sum((shifted-y)**2,axis=-1))*1000.
        u=dist.mean(axis=1)
        np.testing.assert_allclose(arms[idx],[u[k[b]],np.average(u,weights=p[b].astype(float)),u.min(),dist[k[b],29]],
                                   atol=1e-9,rtol=1e-12)
def bound(s,i,key,fde,why):
    tr,p,k=pred[s]
    assert not fde.flags.writeable and len(fde)==1+31*rows[i]['excess']
    r=[0]+list(range(32,len(k)))
    np.testing.assert_allclose(fde,1000.*np.linalg.norm(tr[r,k[r],29,:2].astype(float)-y[-1],axis=1))
cached=[]
current=[]
def action(s,i,key,m,why):
    metrics(s,i,key,m,why)
    current.append((s,i,key,m,why))
def same(**kw):
    raw(**kw)
    cached.append((tuple(current),kw))
    current.clear()
sink=create(action,same)
for i,r in enumerate(rows):
    pred={s:l.read_predictions(l.windows[i]) for s,l in x.ls.items()}
    y=np.full((30,2),i/1000.)
    mask=np.ones(30,bool)
    sink.push(r['key'],pred,y,True,mask30=mask)
z=sink.finish()
assert z["coverage"]["bits_checked"]==30*101 and len(cached)==101
six=Six(packages,check,bound)
for inputs,kw in cached:
    pred=kw['predictions_by_seed']
    y=kw['target_xy']
    for s,i,key,m,why in inputs:
        original[s]=m
        six.actions(s,i,key,m,why)
    six.window(**kw)
coverage=six.finish()
assert len(calls)==101 and not original and marks=={(False,False),(True,True),(True,False)}
assert all(c['windows']==101 and c['actions']==10952 and c['missing']==c['nonfinite']==0 for c in coverage.values())
x.reject(six.finish)
print('PASS synthetic Registered same actions and s3, original m identity, six arms vs independent shift, all b rows, oracle, SSE, S acted/abstained/empty, spent',coverage,flush=True)
# Missing and wrong key use no prediction or target.
def absent(s,i,key,m,rc,sse,arms,why):
    assert why=='mask' and np.isnan(sse) and all(np.isnan(v).all() for v in (m,rc,arms))
def bad_oracle(s,i,key,fde,why):assert why=='mask' and np.isnan(fde).all()
badsix=Six(packages,absent,bad_oracle)
badsink=create(badsix.actions,badsix.window)
badsink.push(rows[0]['key'],None,None,False,mask30=np.zeros(30,bool))
x.reject(badsix.finish)
x.reject(lambda:badsix.actions(SEEDS[0],1,rows[0]['key'],None,None))
print('PASS retained missing/NA at original position, wrong key and incomplete rejected')
