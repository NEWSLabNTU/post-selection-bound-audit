"""Synthetic empty-pool, coordinate and mode-order checks. Uses no dataset."""
from pathlib import Path
import hashlib,zipfile,sys,types,json
import numpy as np
T=Path(__file__).resolve().parents[1]
base=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split/pc22/sources/site241/first22_r2'
z=base/'COLD.zip'
assert hashlib.sha256(z.read_bytes()).hexdigest()=='7bb54e976aeafb17fc8869d349c752fefcd537884431463710f959287e3b02bb'
pins={p:h for h,p in (line.split('\t') for line in (base/'COLD.tsv').read_text().splitlines())}
with zipfile.ZipFile(z) as stream:
    for path,intervals in [('writer/base_dataset_provenance_cl133.py',[(550,555),(591,604),(698,705)]),('code/wfledger/adapter.py',[(109,122)])]:
        b=stream.read(path)
        assert hashlib.sha256(b).hexdigest()==pins[path]
        print(path,pins[path])
        for a,d in intervals:
            for n,line in enumerate(b.decode().splitlines()[a-1:d],a):print(n,line)
def load(key,path,h):
    b=(T/path).read_bytes()
    assert hashlib.sha256(b).hexdigest()==h
    m=types.ModuleType(key)
    sys.modules[key]=m
    exec(compile(b,path,'exec'),m.__dict__)
    return m
C=load('cl240_core','cl240_placebo_truth_and_round2/code/cl240_core.py','00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40')
R=load('cl474_core','cl474_projection_sign_deletion_minade6/code/cl474_core.py','5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945')
K=load('cl485_core','cl488_projection_sign_core/cl485_core.py','67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685')
A=load('wf_s3','cl1328_wf_origin/nuplan_s3_pc22/same_pass.py','15b3be6965d37044cacea57678629b0e29e21780dede164a5c1739034f91261e')
S=A.SEEDS
nos=dict(zip(S,[1,2,3]))
# Identical geometry per window, relative headings differ by pi.
d=np.tile([1.,0.],(1,30,1)); direction=-d[0]
own=R.project(d,direction)
rot_own=R.project(-d,-direction)
donor=R.project(d,direction)
rot_donor=R.project(d,-direction)
assert own[0]==rot_own[0]==donor[0]==-rot_donor[0]
print('Illustration: same-window projection, both local/different headings',own,rot_own,'donor',donor,rot_donor)
assert R.best_mode(np.ones((2,6)),np.array([4,1])).tolist()==[4,1]
names=['z','b','a','y']
rows=[dict(key='k'+w,window_id=w,L=0,vehicle_day='d'+w) for w in names]
led=[dict(window_id=w,candidate_ids=[],actions=[dict(kind=k) for k in ['S0']+['D']*31]) for w in names]
def go(v):
    h=A.Hook(K,dict.fromkeys(S,rows),dict.fromkeys(S,led),v,nos)
    for i,w in enumerate(names):
        y=np.zeros((30,2))
        tr=np.zeros((32,6,30,5)); tr[:,:,:,0]=2.
        tr[0,0,:,0]=1+i*.02
        tr[1,1,:,0]=1.5
        tr[2,0,:,0]=.5
        p=np.zeros((32,6));p[:,0]=1
        h(key='k'+w,predictions_by_seed={s:(tr,p,np.zeros(32,int)) for s in S},target_xy=y,
             mask30=[1]*30,mask_accepted=True,reason=None,system_reasons={s:None for s in S})
    a=h.finish()
    assert a['status']=='S3_PRIVATE_ONLY' and not h.data
    return a
a=go([1.,1.,1.,9.]); b=go([1.]*4)
for s in S:
    x=a['seeds'][s]['point']; y=b['seeds'][s]['point']
    assert x['empty_pool_windows']==1 and y['empty_pool_windows']==0 and x['primary']==y['primary']
    for mode in ('top1','min6','fixed6'):
        assert a['seeds'][s]['tables'][mode]['delete']['windows']==4
    def total(p,k):return sum(p['donor'][k]['gain_sign_counts'])
    assert total(x,'own')==3 and total(x,'donor')==60 and total(y,'own')==4 and total(y,'donor')==80
    print('seed',s,'primary unchanged, all 4 windows retained, eligible own/donor gains 3/60 vs 4/80')
print('SYNTHETIC PASS. Local coordinates inspected from source, actual site transform and delivery untested.')
