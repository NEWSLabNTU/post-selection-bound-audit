"""h_precount_v2 item 3: swap forward reproduction check. python swap_repro.py SF|WF
The ONLY step allowed to read outcome values / use the GPU: for 25 fixed swaps it reads J1[index]
(and minADE[index] for WF) from gains.npz. Inputs assembled exactly like data.py line 103."""
import os,sys
sys.dont_write_bytecode=True
os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8';os.environ['OMP_NUM_THREADS']='2';os.environ['MKL_NUM_THREADS']='2'
import io,json,hashlib,subprocess
from pathlib import Path
import numpy as np
BASE=Path('/root/autodl-tmp');OUT=BASE/'h_precount_v2';SRC=BASE/'data_size_learning_curve_v1';SEED=20261012
WINDOWS=['07fb53c4aac6568d__0','1b18a03f3d6b5161__0','e926cb17d6cb5162__0','0c5be0233a1152e7__0','5d74ba04ae695174__0']
READ={}
def check(c,m):
    if not c:raise RuntimeError('CHECK FAILED: '+m)
def rd(p):
    p=str(p);check('sealed' not in p.lower() and not p.lower().endswith('.db'),'forbidden '+p);b=Path(p).read_bytes();READ[p]=hashlib.sha256(b).hexdigest();return b
def J(p):return json.loads(rd(p).decode('utf-8'))
def main(name):
    used=int(subprocess.check_output(['nvidia-smi','--query-gpu=memory.used','--format=csv,noheader,nounits']).decode().split()[0])
    apps=subprocess.check_output(['nvidia-smi','--query-compute-apps=pid','--format=csv,noheader']).decode().split();check(used<200 and not apps,'GPU not idle')
    plan=J(SRC/'plan.json');tm=J(SRC/'teacher_manifest.json');spec=tm['specs'][name];k=plan['K'][name];qg={x['scene_id']:x['group'] for x in plan['queue']}
    sealed=set(J(BASE/'data_expansion_audit_v1/NEW_DATA_PARTITION.json')['sealed_confirmation_groups']);check(all(qg[s] in set(plan['groups'])-sealed for s in WINDOWS),'windows not development')
    sys.path.insert(0,str(SRC));import common,data
    common.verify_registration();common.vendors()
    import torch
    torch.set_num_threads(2);torch.use_deterministic_algorithms(True);torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
    from cross_backbone.adapters import SkillFormerAdapter,WayformerAdapter
    ad=(SkillFormerAdapter if name=='SF' else WayformerAdapter)(spec,'cuda:0',20261006);torch.set_num_threads(2)
    rng=np.random.default_rng(SEED);rows=[];subset=lambda o,i,n:tuple(sorted(set(range(k))-{o}|{k+i}))
    for sid in WINDOWS:
        folder=SRC/'data'/name/sid
        with np.load(io.BytesIO(rd(folder/'native.npz')),allow_pickle=False) as f:a={kk:f[kk] for kk in f.files}
        n=len(a['pool']);count=k*(n-k);idxs=sorted(rng.choice(count,size=5,replace=False).tolist())
        with np.load(io.BytesIO(rd(folder/'gains.npz')),allow_pickle=False) as f:
            check(f['J1'].shape==(count,),'gains shape');j1={i:float(f['J1'][i]) for i in idxs};mA={i:float(f['minADE'][i]) for i in idxs}   # only these 5 entries are taken
        for index in idxs:
            o,i=divmod(index,n-k);r=subset(o,i,n);check(len(set(r))==len(r)==k,'same-K')
            y=data.modes_batch(ad,name,a,[r],sid);j=float(data.gains_J(ad,name,y,a['labels'])[0]);m=data.metrics(y[0],a['labels'])['minADE']
            row=dict(model=name,scene_id=sid,N=n,index=index,out_rank=o+1,in_rank=k+i+1,batch1_abs_err_J1=abs(j-j1[index]),batch1_abs_err_minADE=abs(m-mA[index]))
            # original batch composition: gain_batch consecutive indices starting at a multiple of gain_batch
            off=(index//plan['gain_batch'])*plan['gain_batch'];rr=[subset(*divmod(ix,n-k),n) for ix in range(off,min(off+plan['gain_batch'],count))]
            row['needs_batch_replay']=bool(max(row['batch1_abs_err_J1'],row['batch1_abs_err_minADE'] if name=='WF' else 0.)>1e-9)
            if row['needs_batch_replay']:
                yy=data.modes_batch(ad,name,a,rr,sid);pos=index-off;jb=float(data.gains_J(ad,name,yy,a['labels'])[pos]);mb=data.metrics(yy[pos],a['labels'])['minADE']
                row.update(batch_size_replayed=len(rr),position_in_batch=pos,batch8_abs_err_J1=abs(jb-j1[index]),batch8_abs_err_minADE=abs(mb-mA[index]),batch1_vs_batch8_traj_max_abs_diff_m=float(np.max(np.abs(yy[pos]-y[0]))))
            rows.append(row);print(row,flush=True)
    mx=lambda key:max((r[key] for r in rows if key in r),default=None)
    res=dict(model=name,seed=SEED,swaps=len(rows),max_batch1_abs_err_J1=mx('batch1_abs_err_J1'),max_batch1_abs_err_minADE=mx('batch1_abs_err_minADE'),swaps_needing_batch_replay=sum(r['needs_batch_replay'] for r in rows),
             max_batch8_abs_err_J1=mx('batch8_abs_err_J1'),max_batch8_abs_err_minADE=mx('batch8_abs_err_minADE'),max_batch1_vs_batch8_traj_diff_m=mx('batch1_vs_batch8_traj_max_abs_diff_m'),
             original_settings=dict(gain_batch=plan['gain_batch'],batch_singleton_tolerance_m=plan['batch_singleton_tolerance_m'],repeat_tolerance=plan['repeat_tolerance']),rows=rows,peak_gpu_MiB=torch.cuda.max_memory_allocated()/2**20)
    (OUT/f'swap_repro_{name}.json').write_text(json.dumps(res,ensure_ascii=False,indent=1),encoding='utf-8')
    with (OUT/f'files_read_swap_repro_{name}.csv').open('w',encoding='utf-8') as fh:
        fh.write('path,sha256\n');[fh.write(f'{p},{h}\n') for p,h in sorted(READ.items())]
    print('SUMMARY',json.dumps({kk:vv for kk,vv in res.items() if kk!='rows'}))
if __name__=='__main__':main(sys.argv[1])
