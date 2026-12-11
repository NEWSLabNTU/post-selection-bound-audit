"""h_precount_v2 items 2, 4, 5 (CPU, read-only, non-outcome).
Reads plan.json, sealed-ID list, feature_index/*.json, native.npz (pool only) and the `tokens` list of
data/*/complete.json (no other field of that file is used). Never opens gains.npz."""
import os,sys
sys.dont_write_bytecode=True
os.environ['CUDA_VISIBLE_DEVICES']=''
import io,json,hashlib,csv
from pathlib import Path
from collections import defaultdict
import numpy as np

BASE=Path('/root/autodl-tmp');OUT=BASE/'h_precount_v2';SRC=BASE/'data_size_learning_curve_v1'
READ={}
def check(c,m):
    if not c:raise RuntimeError('CHECK FAILED: '+m)
def rd(p):
    p=str(p);check('sealed' not in p.lower() and not p.lower().endswith('.db') and not p.endswith('gains.npz'),'forbidden '+p)
    b=Path(p).read_bytes();READ[p]=hashlib.sha256(b).hexdigest();return b
def J(p):return json.loads(rd(p).decode('utf-8'))
QS=[('P10',.1),('P25',.25),('median',.5),('P75',.75),('P90',.9),('P99',.99)]
SP=[('<0.5',0,.5),('0.5-3',.5,3),('3-10',3,10),('>=10',10,np.inf)]
def main():
    check(not OUT.exists(),'output dir exists');OUT.mkdir()
    plan=J(SRC/'plan.json');sealed=set(J(BASE/'data_expansion_audit_v1/NEW_DATA_PARTITION.json')['sealed_confirmation_groups']);groups=set(plan['groups'])
    check(len(sealed)==20 and len(groups)==80 and not groups&sealed and {x['group'] for x in plan['queue']}==groups and len(plan['queue'])==994,'development/sealed')
    R={};resid_rows=[];rank_rows=[]
    for name in plan['models']:
        k=plan['K'][name];A=defaultdict(list);swapwin=[];dec=np.zeros(10,np.int64);decw=np.zeros(10,int);decg=[set() for _ in range(10)]
        for wi,x in enumerate(plan['queue']):
            sid=x['scene_id'];n=J(SRC/'feature_index'/name/(sid+'.json'))['N']
            if n==0:continue
            with np.load(io.BytesIO(rd(SRC/'data'/name/sid/'native.npz')),allow_pickle=False) as f:pool=f['pool'].astype(np.float64)
            tokens=J(SRC/'data'/name/sid/'complete.json')['tokens'];check(len(tokens)==n==len(pool),'tokens '+sid)
            t=pool[:,:,8];c=pool[:,:,5:8];check(((c==0)|(c==1)).all() and (c.sum(2)==1).all() and (np.diff(t,axis=1)>0).all(),'history validity '+sid)
            tc=t-t.mean(1,keepdims=True);V=np.stack([np.ones_like(tc),tc,tc**2],2)                       # (n,20,3) per-agent design
            res=[]
            for ax in (0,1):
                y=pool[:,:,ax];coef=np.linalg.solve(np.einsum('nti,ntj->nij',V,V),np.einsum('nti,nt->ni',V,y)[...,None])[...,0]
                res.append(y-np.einsum('nti,ni->nt',V,coef))
            rx=np.sqrt((res[0]**2).mean(1));ry=np.sqrt((res[1]**2).mean(1));rp=np.sqrt((res[0]**2+res[1]**2).mean(1))
            dur=t[:,-1]-t[:,0];net=np.linalg.norm(pool[:,-1,:2]-pool[:,0,:2],axis=1)/dur
            for key,val in [('rp',rp),('rx',rx),('ry',ry),('speed',pool[:,:,3].mean(1)),('netspeed',net),('cls',c[:,-1].argmax(1)),('win',np.full(n,wi)),('tok',np.array(tokens)),('grp',np.full(n,x['group']))]:A[key].append(val)
            if n>k:
                m=n-k;b=np.bincount((10*np.arange(m))//m,minlength=10);dec+=b;decw+=(b>0);swapwin.append(k*m)
                for d in range(10):
                    if b[d]:decg[d].add(x['group'])
        A={key:np.concatenate(v) for key,v in A.items()}
        def stat(mask,lab):
            v=A['rp'][mask];row=dict(model=name,stratum=lab,window_agents=int(mask.sum()),unique_tokens=len(set(A['tok'][mask])),windows=len(set(A['win'][mask])),recordings=len(set(A['grp'][mask])))
            for nm,arr in [('planar',A['rp']),('x',A['rx']),('y',A['ry'])]:
                for q,p in QS:row[f'{nm}_RMS_{q}_m']=float(np.quantile(arr[mask],p)) if mask.any() else None
            return row
        CL=[('行人',0),('车辆',1),('自行车',2)]
        for sk,(spname,arr) in {'annot':('标注速度均值',A['speed']),'net':('净位移速度',A['netspeed'])}.items():
            for cn,ci in CL:
                for lab,lo,hi in SP:resid_rows.append(dict(speed_def=spname,**stat((A['cls']==ci)&(arr>=lo)&(arr<hi),f'{cn}|{lab}')))
                resid_rows.append(dict(speed_def=spname,**stat(A['cls']==ci,f'{cn}|全部')))
            for lab,lo,hi in SP:resid_rows.append(dict(speed_def=spname,**stat((arr>=lo)&(arr<hi),f'全类别|{lab}')))
            resid_rows.append(dict(speed_def=spname,**stat(np.ones(len(arr),bool),'全类别|全部')))
        # item 4: out rank (1..K) x in-candidate decile; every swap window has each out rank exactly once
        for o in range(1,k+1):
            for d in range(10):rank_rows.append(dict(model=name,out_rank=o,in_decile=d+1,swaps=int(dec[d]),windows=int(decw[d]),recordings=len(decg[d])))
        sw=np.array(swapwin);M=np.minimum(64,sw)
        R[name]=dict(K=k,windows_with_agents=len(set(A['win'])),swap_windows=len(sw),total_swaps=int(sw.sum()),decile_swaps_per_out_rank=dec.tolist(),decile_windows=decw.tolist(),decile_recordings=[len(g) for g in decg],
                     M_sum=int(M.sum()),windows_M_lt_64=int((sw<64).sum()),min_swaps_in_window=int(sw.min()),
                     forwards=dict(reference=len(sw),shuffle=len(sw),perturb_per_delta=int(M.sum()),perturb_5_deltas=int(5*M.sum()),total=int(2*len(sw)+5*M.sum())))
    f=list(resid_rows[0]);
    with (OUT/'residual_rms_strata.csv').open('w',newline='',encoding='utf-8') as fh:w=csv.DictWriter(fh,fieldnames=f);w.writeheader();w.writerows(resid_rows)
    with (OUT/'rank_matrix.csv').open('w',newline='',encoding='utf-8') as fh:w=csv.DictWriter(fh,fieldnames=list(rank_rows[0]));w.writeheader();w.writerows(rank_rows)
    (OUT/'counts.json').write_text(json.dumps(R,ensure_ascii=False,indent=1),encoding='utf-8')
    with (OUT/'files_read_precount2.csv').open('w',encoding='utf-8') as fh:
        fh.write('path,sha256\n');[fh.write(f'{p},{h}\n') for p,h in sorted(READ.items())]
    print(json.dumps(R,ensure_ascii=False));print('files',len(READ))
    for r in resid_rows:
        if r['speed_def']=='标注速度均值':print(r['model'],r['stratum'],r['window_agents'],r['unique_tokens'],r['windows'],r['recordings'],*[f"{1000*r[f'planar_RMS_{q}_m']:.2f}" if r['window_agents'] else 'NA' for q,_ in QS])
if __name__=='__main__':main()
