set -eu -o pipefail
cd /home/thsxw/cl1254_mtr139
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=''
printf '%s' "\"\"\"CL1275. Read only the pinned 139 original predictions. Emit summaries and changed winner gaps.\"\"\"
import io,json,hashlib
from pathlib import Path
import numpy as np
def sha(data):return hashlib.sha256(data).hexdigest()
def get(path,h):
    data=path.read_bytes()
    assert sha(data)==h,path
    return data
draw=json.loads(get(Path('/home/thsxw/cl1266_mtr139_highest/draw.json'),'789cf0eb9344f0938755453c750270a37a392828fdf96b3caebbde473f397b44'))
pins=get(Path('/home/thsxw/cl1254_mtr139/inputs.sha256'),'5bfaa1894bf1618c5c356836cfdb2b2b08df5c944f2d5a814fd02cfed7901e15')
deps={Path(line[66:]):line[:64] for line in pins.decode().splitlines()}
for s,date in [('07','20261210'),('08','20261212')]:
    root=Path('/var/tmp/thsxw_mtr_womd'+s+'_139_'+date)/'production'
    phases=['formal','certificate']
    ledgers=[]
    for phase in phases:
        path=root/phase/'LEDGER.jsonl'
        ledgers.append(get(path,deps[path]).splitlines())
    for key,(count,hf,hc) in draw[s]['pins'].items():
        k=int(key);n=int(count);idx=np.arange(n)
        assert 0<=k<(5858 if s=='07' else 3645)
        pair=[];sides=[]
        for phase,rows,h in zip(phases,ledgers,[hf,hc]):
            r=json.loads(rows[k])
            assert r['sha256']==h and r['n_actions']==n
            assert r['file']=='w/'+sha(r['window_id'].encode())[:24]+'.npz'
            path=root/phase/r['file']
            assert root/phase in path.resolve().parents
            with np.load(io.BytesIO(get(path,h)),allow_pickle=False) as z:
                m=json.loads(z['side_json'].tobytes())
                assert m['seed']==20261000+int(s) and m['window_id']==r['window_id'] and m['packing']==phase
                a={f:z[f] for f in ('a_type','o_slot','i_index','traj','probs','kept_ids','top1','kept_traj')}
            assert a['traj'].shape==(n,64,30,2) and a['probs'].shape==(n,64) and a['kept_ids'].shape==(n,6)
            assert np.array_equal(a['top1'],a['probs'].argmax(1))
            assert np.isfinite(a['traj']).all() and np.isfinite(a['probs']).all()
            assert np.array_equal(a['traj'][idx[:,None],a['kept_ids']],a['kept_traj'])
            pair.append(a);sides.append(m)
        a,b=pair
        for col in ('window_id','target_id','slot_ids','cand_ids','seed','frame','checkpoint_sha256','input_sha256','fixed_window_fields_sha256','n_actions','post_ids','tensor_sha256'):
            assert sides[0][col]==sides[1][col],col
        for col in ('a_type','o_slot','i_index'):assert np.array_equal(a[col],b[col])
        def delta(x,y):return np.abs(x.astype(np.float64)-y.astype(np.float64)).max(axis=(-1,-2))
        full=delta(a['traj'],b['traj'])
        winner=delta(*[p['traj'][idx,p['top1']] for p in pair])
        same=a['top1']==b['top1']
        kept=delta(a['kept_traj'],b['kept_traj'])
        ka,kb=a['kept_ids'],b['kept_ids']
        stable=(ka==kb).all(1)
        shared=np.zeros_like(full,dtype=bool)
        for q in (ka,kb):
            mask=np.zeros_like(shared)
            mask[idx[:,None],q]=True
            if q is ka:shared=mask
            else:shared &= mask
        def stats(v):
            ii=np.flatnonzero(v>=0)
            if not len(ii):return [0,0,0,None,None]
            j=int(v.argmax())
            return [len(ii),int((v>1e-4).sum()),int((v>1e-3).sum()),float(v[j]),j]
        def detail(p,j):
            t=np.sort(p['probs'][j].astype(np.float64))
            return [int(p['top1'][j]),float(t[-1]-t[-2])]
        metrics=dict(all64=stats(full.max(1)),winner=stats(winner),stableWinner=stats(np.where(same,winner,-1)),changedWinner=stats(np.where(~same,winner,-1)),six=stats(kept.max(1)),stableSix=stats(np.where(stable,kept.max(1),-1)),changedSix=stats(np.where(~stable,kept.max(1),-1)),commonSix=stats(np.where(shared,full,-1).max(1)),samePosition=stats(np.where(ka==kb,kept,-1).max(1)))
        print(json.dumps(dict(seed=s,k=k,window=m['window_id'],group='random' if k in draw[s]['random'] else 'fixed',n=n,metrics=metrics,changed=int((~same).sum()),ordered=int((~stable).sum()),members=int((np.sort(ka,1)!=np.sort(kb,1)).any(1).sum()),shared=int(shared.sum()),aligned=int((ka==kb).sum()),flips=[[int(j),*detail(a,j),*detail(b,j)] for j in np.flatnonzero(~same)]),allow_nan=False),flush=True)
" | /usr/bin/nice -n 15 /usr/bin/python3 -IBu -
