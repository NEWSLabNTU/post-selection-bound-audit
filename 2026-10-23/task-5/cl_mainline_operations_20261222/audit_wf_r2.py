"""Read-only local review of the original INDEX22 day adapter, generated inputs only."""
from pathlib import Path
import sys, csv, json, hashlib
from types import SimpleNamespace
import numpy as np
t=Path(__file__).resolve().parents[1]
w=t/'wayformer_posttraining_ports/policy31/cl1206_7b'
r=w/'cl1330/wf_k31_day_mt/r2'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def need(v):
    if not v: raise AssertionError
need(sha(t/'cl1330_keyan10/wf/approval22/INDEX22.json')=='55fd2b090abc193a38a0383bf633f30549bb33cde4b535dd4451e1211012d21a')
need(sha(r/'BINDINGS.tsv')=='6714c6566573d34ac24f1493daab512d903bb3fd09721080aa880cca16858fc0')
rows=list(csv.DictReader((r/'BINDINGS.tsv').read_text(encoding='utf-8').splitlines(),delimiter='\t'))
need(all(sha(t/u['t5_relative_path'])==u['sha256'] for u in rows))
need(sha(w/'apply/actions.py')=='6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68')
sys.path[:0]=[str(w/'cl1330'), str(w/'apply')]
from wf_k31_day_mt.r2 import adapter as a,inpass
import actions
print('ORIGINAL_22',len(rows),'SYNTHETIC ONLY')
for name,hh in [('cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md','3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b'),('cl488_projection_sign_core/IMPLEMENTATION_SPEC_v1.md','fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c'),('cl488_projection_sign_core/cl485_core.py','67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685')]:
    need(sha(t/name)==hh)
    print('amendment01_verified', name.split('/')[-1],hh[:12])
def sample(L):
    k=['fake',2,'ego']
    slots=['ego']+list(range(1,32))
    act=[dict(kind='S0',slot=-1,candidate=-1)]
    act.extend(dict(kind='D',slot=o,candidate=-1) for o in slots[1:])
    act.extend(dict(kind='R',slot=o,candidate=c) for o in slots[1:] for c in range(L))
    m=[dict(key=json.dumps(k),recording='fake',day='toy',excess=L,city='toy',vehicle='x',date='d')]
    v=[dict(key=dict(recording_id=k[0],anchor_us=k[1],center_id=k[2]),actions=act,vehicle_day='toy',slot_ids=slots,candidate_ids=list(range(L)),window_id='test')]
    z=np.array([False])
    scores=np.array([1.])
    match=actions.matching(SimpleNamespace(keys=[m[0]['key']],recording=['fake']),scores,~z,z)
    pt=np.zeros((1,30,2));pt[:,:,0]=.010
    p=dict(S0=pt,C_med=pt,N6=dict(acted=z,output=pt),S=dict(acted=z,ungated_row=[32],output=pt),
        M1=dict(output=pt),M2=dict(output=pt),W_S=match,W_N6=match,
        cells=actions.quintiles(scores,np.array([L])),A_S=dict(acted=z,menus=[[]]))
    return m,v,p
for l in (1,19,20,26,27,44,45,52,53):
    m,v,p=sample(l)
    val=a.member(m,v,p,{})['windows'][0]['L_band']
    alt=int(l>26)+int(l>52)
    need(val==int(l>19)+int(l>44))
    p['cells']['L_band'][0]=alt
    try:a.member(m,v,p,{})
    except a.day.IntegrityError:need(val!=alt)
    else:need(val==alt)
    print('L',l,'band',val,'legacy_diff_rejected',val!=alt)
m,v,p=sample(1)
ref={k:dict(acted=[False],slot=[-1]) for k in ('P_del','G_direct')}
one=a.member(m,v,p,ref)['windows'][0]
try:a.member(m,v,p,dict(ref,H_cv=ref['P_del']))
except a.day.IntegrityError: print('H_cv not accepted as r2 day-adapter reference')
else:raise AssertionError
out=[]
for x in (.010,.002):
    n=len(v[0]['actions']); tr=np.zeros((n,6,60,5)); tr[:,:,:,0]=.010
    tr[-1,0,:,0]=x
    pr=np.tile([.5,.1,.1,.1,.1,.1],(n,1)); top=np.argmax(pr,axis=1)
    y=np.zeros((30,2))
    d=inpass.loss_map(one,0,p,v[0],(tr,pr,top),y,True)
    losses=1000*np.linalg.norm(tr[np.arange(n),top,:30,:2]-y,axis=-1).mean(axis=1)
    h=losses[0]-min(losses[0],min(losses[32:]))
    out.append((d,h))
    print('one_window',len(losses),'loss_map_size',len(d),'H_mm',round(float(h),5))
need(out[0][0]==out[1][0] and abs(out[1][1]-out[0][1]-8)<1e-8)
print('IDENTICAL_DAY_LOSSES_DIFFERENT_NATIVE_H. This tests the r2 day interface alone, not the full host.')
