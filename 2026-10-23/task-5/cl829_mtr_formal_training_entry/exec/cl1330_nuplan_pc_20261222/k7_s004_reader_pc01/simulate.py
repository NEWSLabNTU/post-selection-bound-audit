"""PC only. Private synthetic examples in RAM, no station entry, no real datasets."""
import io,sys,hashlib
from pathlib import Path
import numpy as np
def check(label,want,got):
    print(label,'expected',want,'observed',got,flush=True)
    if want!=got:raise AssertionError(label)
raw=Path(__file__).with_name('request.sh').read_bytes()
check('request','908379f7b10d3f1a3df2287e56283f7632aef4cff019d301f6553c62c35e2450',hashlib.sha256(raw).hexdigest())
source=raw.decode().split("<<'K7_CPU_ONLY' 2>/dev/null\n",1)[1].removesuffix("K7_CPU_ONLY\n")
m={'__name__':'synthetic'}
exec(compile(source,'candidate','exec'),m)
pack,H=m['packed'],m['digest']
tags=m['TAGS']
def expected(rotation):
    same=12 if rotation else 1
    peak=0. if rotation else float(np.float32(.005))
    return {'actions':12,'bitwise_equal_actions':same,
            'per_field_equal':dict(traj=same,kept_traj=12,top1=12,kept_ids=12,probs=12 if rotation else 10),
            'max_abs':dict(traj=peak,kept_traj=0.,probs=0. if rotation else 2.**-23),
            'max_xy_gap_m':peak,'top1_changes':0,'kept_set_changes':0,
            'above_0.1mm':0 if rotation else 11,'above_1mm':0 if rotation else 1}
def fixture(fault):
    blobs={}
    rows=[]
    ids=['PRIVATE_SYNTH_'+str(i) for i in range(12)]
    for j,w in enumerate(ids):
        p=np.zeros((3,64),np.float32);p[:,:2]=.5
        t=np.zeros((3,64,30,2),np.float32);t[:,8,:,0]=1.
        if j<11:t[1:,0 if j==0 else 7,:,0]=.005 if j==0 else .00025
        if j==0:p[1:,8]=2.**-23
        if j==1:p[1:,1]-=2.**-23;p[1:,8]=2.**-23
        kept=np.tile(np.arange(1,7),(3,1))
        if j==1:kept[:,0]=0
        a=dict(traj=t,probs=p,top1=p.argmax(axis=1).astype(np.int16),kept_ids=kept,kept_traj=t[np.arange(3)[:,None],kept])
        n=128 if j==0 else 2
        meta=dict(window_id=w,slot_ids=list(map(str,range(32))) if j==0 else ['a','b']+[None]*30,
                  cand_ids=['u','v','x','z'] if j==0 else [],tensor_sha256=['f'*64]*3,
                  seed=20261007,strict=False,packing='formal',n_actions=3,batch_size=128,
                  checkpoint_sha256=m['MODEL']['checkpoint_sha256'],packings=['alone',f'first of {n}',f'last of {n}'])
        if not j:
            if fault=='tensor':meta['tensor_sha256'][1]='e'*64
            if fault=='packing':meta['packings'][2]='last of 1'
            if fault=='rotation':t[2,7,1,0]=1.
            if fault=='fields':a['top1'][0]=1
            if not fault:
                q=m['examine'](a,m['GRID_API'])['queries']
                check('tied frames',(1,True,False,list(range(30))),(len(q),q[0]['winner'],q[0]['kept'],q[0]['frames_0based']))
        buf=io.BytesIO()
        np.savez(buf,side_json=np.frombuffer(pack(meta),dtype=np.uint8),**a)
        path='w/'+H(w.encode())[:24]+'.npz'
        blobs[path]=buf.getvalue()
        rows.append(dict(file=path,window_id=w,n_actions=3,sha256=H(blobs[path])))
    if fault=='shard':blobs[rows[0]['file']]+=b'!'
    if fault=='order':rows.reverse()
    listing=b''.join(pack(r)+b'\n' for r in rows)
    flags=dict(m['FLAGS'])
    if fault=='identity':flags['matmul_precision']='medium'
    header=dict(m['HEADER'],window_order=ids,flags=flags,version='mtr-query-ledger-1',code=m['CODE'],
                model=dict(m['MODEL'],intention_points_sha256='e'*64,required_process_env={},torch='sim'),
                ledger_jsonl_sha256=H(listing))
    blobs['HEADER.json']=pack(header)
    blobs['LEDGER.jsonl']=listing
    pins=dict(header=H(blobs['HEADER.json']),projection=H(pack(m['project'](header))),ledger=H(listing),
              windows=12,comparisons={k:expected(i==2) for i,k in enumerate(tags)})
    if fault=='aggregate':pins['comparisons'][tags[1]]['above_1mm']=2
    if fault=='header':blobs['HEADER.json']+=b' '
    if fault=='ledger':blobs['LEDGER.jsonl']+=b' '
    seen=[]
    def read(name):
        seen.append(name)
        return blobs[name]
    out=m['audit'](read,pins)
    if len(set(seen))!=len(seen):raise AssertionError('duplicate read')
    return out,seen
v,names=fixture(None)
check('match',True,v['match'])
check('header, ledger and 12 unique buffers',14,len(names))
check('output',sorted(['match','windows','comparisons','counts','upper']),sorted(v))
check('no private key',False,b'PRIVATE_SYNTH_' in pack(v))
c,u=v['counts'],v['upper']
for key,n in [('above_0.1mm',11),('above_1mm',1)]:
    check(key,dict(windows=n,queries=n,top_windows=1,kept_windows=0,kept_queries=0,top_outside_windows=1),c[key])
check('outside, unequal mass, B',(11,1,2.**-23),(c['top_outside'],c['unequal_mass'],u['B']))
check('bounds',True,u['all_mm']==u['top_mm']>4.99 and u['six_mm']==0 and 2.49<u['A_mm']<2.51)
for fault,want in [('header','header'),('identity','identity'),('ledger','ledger'),('order','order'),('shard','shard'),
                   ('packing','packing_or_tensor'),('tensor','packing_or_tensor'),('fields','five_fields'),
                   ('rotation','rotation_or_selection'),('aggregate','aggregate')]:
    refusal,_=fixture(fault)
    check(fault,dict(match=False,error=want),refusal)
print('CPU simulation only. No station entry.')
