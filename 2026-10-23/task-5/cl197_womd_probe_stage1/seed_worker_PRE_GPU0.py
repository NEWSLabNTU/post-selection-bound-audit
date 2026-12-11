"""One seed per process: all-window gates, bound ledger, order control, scoring, statistics."""
import argparse,gc,io,json,os,pickle,sys,time,traceback
from pathlib import Path
from cl197_runtime import *
import numpy as np
from cl131 import cache_build as CB, ledger as L, semantics as S
from cl131.common import AGENT_FIELDS,tools_sha256,canonical_json
from cl131.model_adapter import load_checkpoint_model,top1

def cache_rows():
    return [json.loads(s) for s in (OUT/'cache/WINDOWS.jsonl').read_text().splitlines()]

def npz_new(p,arrays,side):
    p=Path(p);tmp=Path(str(p)+'.part.%d'%os.getpid())
    if p.exists() or tmp.exists():raise RuntimeError('STOP: existing ledger output '+str(p))
    with tmp.open('xb') as f:
        np.savez(f,side_json=np.frombuffer(canonical_json(side).encode(),dtype=np.uint8),**arrays)
        f.flush();os.fsync(f.fileno())
    tmp.rename(p)

def order_inputs(s0,cand,nocc):
    if nocc==0:return {f:np.empty((0,)+s0[f].shape,dtype=s0[f].dtype) for f in AGENT_FIELDS}
    # Reuse the registered compact deletion, then restore the removed row at last occupied slot.
    built=S.build_actions(s0,cand,[(1,o,-1) for o in range(1,nocc+1)])
    for j,o in enumerate(range(1,nocc+1)):
        for f in AGENT_FIELDS:built[f][j,nocc]=s0[f][o]
    return built

def forward_input(adapter,built,arrays,n):
    mp=arrays['w_map_polylines'];mm=arrays['w_map_polylines_mask']
    return adapter.forward(built['obj_trajs'],built['obj_trajs_mask'],np.broadcast_to(mp,(n,)+mp.shape),
        np.broadcast_to(mm,(n,)+mm.shape),np.zeros(n,dtype=np.int64))

def gate(adapter,seed,rows):
    t=time.monotonic();summary=dict(windows=0,max_trajectory_difference_m=0.,max_score_difference=0.,top1_mismatches=0)
    for r in rows:
        stop_check();meta,a=CB.load_window(str(OUT/'cache'),r)
        b={f:a['s0_'+f][None] for f in AGENT_FIELDS}
        t1,p1=forward_input(adapter,b,a,1);t2,p2=forward_input(adapter,b,a,1)
        assert np.isfinite(t1).all() and np.isfinite(p1).all(),'STOP: nonfinite gate output'
        dt=float(np.abs(t1[...,:2]-t2[...,:2]).max());dp=float(np.abs(p1-p2).max())
        eq=np.array_equal(top1(p1),top1(p2))
        assert dt<=1e-5 and dp<=1e-6 and eq,'STOP: repeated forward gate failed window %d'%meta['window_index']
        summary['max_trajectory_difference_m']=max(summary['max_trajectory_difference_m'],dt)
        summary['max_score_difference']=max(summary['max_score_difference'],dp)
        summary['windows']+=1
        if summary['windows']%250==0:print('GATE',summary['windows'],flush=True)
    summary['model']=adapter.identity;summary['batch_size_max']=128
    p=OUT/('gate_%d.json'%seed);save(p,summary);done('gate',seed,[p],time.monotonic()-t)

def ledger(adapter,seed,rows):
    require('gate',seed);require('all_gate','shared');start=time.monotonic()
    store=load(OUT/'STORAGE_POLICY.json')['store'];assert store in ['full','xy30']
    directory=OUT/('ledger_%d'%seed);directory.mkdir(exist_ok=True);(directory/'w').mkdir(exist_ok=True)
    header=dict(model=adapter.identity,batch_size=128,store=store,tools_sha256=tools_sha256(),
        cache_index_sha256=sha(OUT/'cache/WINDOWS.jsonl'),order_separate_from_registered_actions=True)
    if (directory/'HEADER.json').exists():assert load(directory/'HEADER.json')==header
    else:save(directory/'HEADER.json',header)
    records=[];skipped=0;forward_seconds=0
    for r in rows:
        stop_check();meta,a=CB.load_window(str(OUT/'cache'),r);k=meta['window_index']
        p=directory/'w'/('%06d.npz'%k)
        if p.exists():
            with np.load(p,allow_pickle=False) as z:
                side=json.loads(bytes(z['side_json']).decode());assert side['cache_npz_sha256']==r['npz_sha256']
                assert side['checkpoint_sha256']==CK[seed][1]
                assert z['traj'].shape[0]==1+meta['n_occ']+14*meta['L_w']
                assert z['order_traj'].shape[0]==meta['n_occ']
            skipped+=1
        else:
            ts=time.monotonic()
            arr,side=L.run_window(adapter,meta,a,128,store)
            s0,cand=L.window_batches(meta,a);n=meta['n_occ']
            if n:
                order=order_inputs(s0,cand,n);tr,pr=forward_input(adapter,order,a,n)
            else:tr=np.zeros((0,6,60,5),np.float32);pr=np.zeros((0,6),np.float32)
            assert all(np.isfinite(x).all() for x in [arr['traj'],arr['probs'],tr,pr]),'STOP: nonfinite ledger output'
            forward_seconds+=time.monotonic()-ts
            arr.update(order_traj=tr if store=='full' else np.ascontiguousarray(tr[:,:,:30,:2]),order_probs=pr,order_top1=top1(pr))
            side.update(cache_npz_sha256=r['npz_sha256'],checkpoint_sha256=CK[seed][1],window_index=k,
                order_o_slots=list(range(1,n+1)))
            npz_new(p,arr,side)
        records.append(dict(window_index=k,file=str(p.relative_to(directory)),sha256=sha(p),
            registered_actions=1+meta['n_occ']+14*meta['L_w'],order_actions=meta['n_occ']))
        if (k+1)%100==0:print('LEDGER',k+1,'skipped',skipped,flush=True)
    save(directory/'INDEX.json',records)
    summary=dict(windows=len(records),registered_actions=sum(r['registered_actions'] for r in records),
        order_actions=sum(r['order_actions'] for r in records),skipped_completed_chunks=skipped,
        forward_and_identity_seconds=forward_seconds,elapsed_s=time.monotonic()-start)
    save(directory/'SUMMARY.json',summary)
    done('ledger',seed,[directory/'INDEX.json',directory/'HEADER.json',directory/'SUMMARY.json'],summary['elapsed_s'])

def main(seed):
    stop_check();verify_runtime();rows=cache_rows()
    input_summary=load(OUT/'INPUT_SUMMARY.json')
    assert len(rows)==input_summary['final_windows']==5954-input_summary['excluded_windows']
    assert 0<=input_summary['excluded_windows']<=59
    assert [r['window_index'] for r in rows]==load(OUT/'INCLUDED_WINDOW_INDICES.json')
    assert tools_sha256()=='914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'
    ckname,cksha=CK[seed]
    adapter=load_checkpoint_model(str(UR),load(CODE/'bound_seed2.json'),
        str(Path('/home/thsxw/cl131')/('formal_s%d'%seed)/'ckpt'/ckname),cksha,'cuda:0','highest')
    import torch
    torch.set_num_threads(1)
    if (OUT/('DONE_gate_%d'%seed)).exists():require('gate',seed)
    else:gate(adapter,seed,rows)
    wait_for(OUT/'DONE_all_gate_shared')
    if (OUT/('DONE_ledger_%d'%seed)).exists():require('ledger',seed)
    else:ledger(adapter,seed,rows)
    del adapter;gc.collect();torch.cuda.empty_cache()
    wait_for(OUT/'DONE_all_ledger_shared')
    from score_and_analyze import score,analyze
    if (OUT/('DONE_score_%d'%seed)).exists():require('score',seed)
    else:score(seed,rows)
    if (OUT/('DONE_stats_%d'%seed)).exists():require('stats',seed)
    else:analyze(seed)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--seed',type=int,choices=SEEDS,required=True);a=ap.parse_args()
    try:main(a.seed)
    except BaseException as exc:
        traceback.print_exc()
        p=OUT/('STOP_worker_%d'%a.seed)
        if not p.exists():save(p,dict(reason=str(exc),time=now()))
        sys.exit(1)
