"""Only synthetic binding delta. No access to site inputs or host execution."""
import sys,types,hashlib,json
from pathlib import Path
import numpy as np
T=Path(__file__).resolve().parents[3]
def need(x):
    if not x:raise AssertionError()
def raw(p,h):
    b=(T/p).read_bytes()
    need(hashlib.sha256(b).hexdigest()==h)
    return b
def load(name,p,h):
    m=types.ModuleType(name);sys.modules[name]=m
    exec(compile(raw(p,h),p,'exec'),m.__dict__)
    return m
D='cl474_projection_sign_deletion_minade6/code/'
q=json.loads(raw(D+'config.json','f585e67c7761aa97db8d217e343125d50e7076d3bf4781ad07eac43052cbab93'))
need(q['real_config_sha256']=='bdbf3f86ae9f74e472d03f67c4c3295a1a7cf517d2b1639f977fd58e192c73a5')
seeds=json.loads(raw('cl240_placebo_truth_and_round2/code/config_real.json',q['real_config_sha256']))['seeds']
C=load('cl240_core','cl240_placebo_truth_and_round2/code/cl240_core.py','00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40')
R=load('cl474_core',D+'cl474_core.py','5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945')
K=load('cl485_core','cl488_projection_sign_core/cl485_core.py','67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685')
G=load('report474',D+'report.py','34279ffde13ccb558a286e07bd0abf2dcc77f72b272b8d301ac02c42fadee844')
I=load('iso','cl1330_keyan10/wf/approval22/addenda/s3_isolation22.py','6ab6288562b078ed1c7fecfa9259d3c095db7c0c1333878dbd7a6389ee8ace7f')
A=load('s3','cl1328_wf_origin/nuplan_s3_pc22/r3/same_pass.py','0ad630ae77707e0c5f335529980bc46bd7364c89400c7f46062609b863aecb7c')
need([(r['system'],r['no']) for r in seeds]==list(zip(A.SEEDS,(1,2,3))))
def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
rows=[]; windows=[]
for i in range(4):
    rec='syn'+str(i);day='day'+str(i)
    k=dict(recording_id=rec,anchor_us=i,center_id='ego')
    rows.append(dict(recording=rec,key=wire([rec,i,'ego']).decode(),day=day,excess=1))
    actions=[('S0',-1,-1)]+[('D',j,-1) for j in range(1,32)]+[('R',j,0) for j in range(1,32)]
    windows.append(dict(key=k,window_id=hashlib.sha256(wire(k)).hexdigest(),vehicle_day=day,
        slot_ids=['ego']+list(range(1,32)),candidate_ids=[33],
        actions=[dict(kind=k,slot=a,candidate=b) for k,a,b in actions]))
pk={s:dict(system=s,metadata=dict(schema='wf-apply-metadata-proposal-2',rows=rows),windows=windows,
           private=dict(v0=np.array([1.,1.,1.,9.]),window_id=tuple(w['window_id'] for w in windows))) for s in A.SEEDS}
def make():return A.make(I,K,G,pk)
def invoke(sink,i,reason=None):
    tr=np.zeros((63,6,60,5),np.float32);tr[:,:,:,0]=4
    tr[0,0,:,0]=1+i/100.
    tr[1:,1,:,0]=np.r_[np.linspace(.4,.8,15),np.linspace(1.2,2.,47)][:,None]
    p=np.zeros((63,6),np.float32);p[:,0]=1.
    y=np.zeros((30,2))
    sink(key=rows[i]['key'],predictions_by_seed={s:(tr,p,np.zeros(63,np.int16)) for s in A.SEEDS},
        target_xy=y,mask30=np.ones(30,bool),mask_accepted=True,reason=reason,system_reasons=dict.fromkeys(A.SEEDS))
    y[:]=40;tr[:]=99
x=make()
for i in range(4):invoke(x,i)
out=x.finish()
need(out['status']=='S3_PRIVATE_ONLY' and out['site']['windows_aligned'])
for r in out['seeds'].values():
    z=r['point']
    need(z['empty_pool_windows']==1 and z['windows']==4 and z['primary']['actions']==124)
    need(z['variants']['switch']['actions']==124)
    for name,scale in [('own',1),('donor',20)]:
        a=z['donor'][name]
        need(sum(a['gain_sign_counts'])+sum(a['loss_sign_counts'])==93*scale)
need(out['companion_mean']==G.average([x['tables'] for x in out['seeds'].values()]))
json.dumps(out,allow_nan=False,default=lambda x:x.item())
x=make()
for i in range(4):invoke(x,i,'mask' if i==1 else None)
need(x.finish()==dict(status='S3_HOLD',stage='callback',completed_callbacks=1))
try:x.finish()
except RuntimeError:pass
else:raise AssertionError()
pk[A.SEEDS[-1]]['private']['v0'][0]=2.
try:make()
except ValueError:pass
else:raise AssertionError()
print('PASS synthetic delta: 3x4, one empty pool, switch=124, own=93/donor=1860, report.average, isolated fault, no refinish, v0 mismatch stopped')
