"""All native WF swaps: read-only raw-mode inference; retain original exact D."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import numpy as np

sys.path.insert(0,'/root/autodl-tmp/cross_backbone_validation_v2')
from cross_backbone.common import config,read,write,save_npz,sha,load_npz
from cross_backbone.panel import panel,scene
from cross_backbone.adapters import create
from cross_backbone.gains import verified_gain
from cross_backbone.features import axes

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--out',required=True);args=parser.parse_args()
    root=Path(args.out);c=config('/root/autodl-tmp/cross_backbone_validation_v2/config.server.json');p=panel(c)
    os.environ.setdefault('CUBLAS_WORKSPACE_CONFIG',':4096:8')
    a=create(c,'WF');torch=a.torch
    assert a.device.type=='cuda' and next(a.model.parameters()).device.type=='cuda'
    start=time.time();records=[]
    runtime=dict(pid=os.getpid(),device=str(a.device),parameter_device=str(next(a.model.parameters()).device),
        torch=torch.__version__,gpu=torch.cuda.get_device_name(a.device),frozen=True,
        original_formal_contract=p['contract'],checkpoint_sha256=c['models']['WF']['checkpoint_sha256'])
    write(root/'GPU_execution.json',runtime)
    print('GPU_ACTUAL_DEVICE',runtime,flush=True)

    def infer(s,subsets):
        maps=[a.mapping(s,selected) for selected in subsets]
        e0=torch.cuda.Event(enable_timing=True);e1=torch.cuda.Event(enable_timing=True)
        with torch.inference_mode():
            e0.record()
            memory,mask=a.model.model.encoder([m['agents'] for m in maps],[m['matrix'] for m in maps],a.device)
            h=torch.as_tensor(np.stack([m['agents'][0,:,:8] for m in maps]),device=a.device,dtype=torch.float32)
            scores,trajs=a.model.model.decoder(memory,mask,histories=h)
            assert scores.device.type==trajs.device.type=='cuda'
            top=torch.topk(scores,k=1,dim=1).indices[:,0]
            top2=torch.topk(scores,k=2,dim=1).values
            top6=torch.topk(scores,k=min(6,scores.shape[1]),dim=1).indices
            probs=torch.softmax(scores,dim=1)
            e1.record()
        e1.synchronize()
        logits=scores.cpu().numpy();pred=trajs.cpu().numpy()[...,:2].astype(np.float64)
        ad=np.linalg.norm(pred-s['arrays']['labels'][None,None,:,:2].astype(np.float64),axis=-1).mean(-1)
        ids=top.cpu().numpy();ii=np.arange(len(subsets));six=top6.cpu().numpy()
        return dict(logits=logits,probabilities=probs.cpu().numpy(),mode_ADE=ad,
            top_mode=ids,top1_ADE=ad[ii,ids],minADE_all=ad.min(-1),
            minADE_top6=np.take_along_axis(ad,six,axis=1).min(-1),
            top1_top2_logit_margin=(top2[:,0]-top2[:,1]).cpu().numpy(),
            top1_probability=probs[ii,top].cpu().numpy(),cuda_elapsed_ms=float(e0.elapsed_time(e1)))

    for number,entry in enumerate(p['entries'],1):
        sid=entry['scene_id'];path=root/'modes'/(sid+'.npz');done=path.with_suffix('.json')
        if done.exists():
            old=read(done);assert old['contract']==p['contract'] and sha(path)==old['sha256'];records.append(old);continue
        s=scene(c,entry,'WF');tokens=a.get_candidate_pool(s);base=a.get_native_topk(s)
        g=verified_gain(c,'WF',sid);out,inc=axes(len(tokens),19);d=g['D'].ravel()
        b=infer(s,[base]);repeat=infer(s,[base])
        assert np.array_equal(b['logits'],repeat['logits']) and np.array_equal(b['mode_ADE'],repeat['mode_ADE'])
        assert abs(b['top1_ADE'][0]-float(g['J0']))<=1e-5
        selections=[tuple(tokens[r] for r in sorted(set(range(19))-{int(o)}|{int(i)})) for o,i in zip(out,inc)]
        probe_ids=np.linspace(0,len(selections)-1,min(8,len(selections)),dtype=int)
        if len(selections):
            grouped=infer(s,[selections[i] for i in probe_ids]);single=[infer(s,[selections[i]]) for i in probe_ids]
            probe_error=max(abs(grouped['top1_ADE'][j]-x['top1_ADE'][0]) for j,x in enumerate(single))
            batch_size=8 if probe_error<=1e-5 and all(grouped['top_mode'][j]==x['top_mode'][0] for j,x in enumerate(single)) else 1
        else:probe_error=0.;batch_size=1
        def evaluate_all(bs):
            parts=[];elapsed=0.
            for j in range(0,len(selections),bs):
                r=infer(s,selections[j:j+bs]);elapsed+=r.pop('cuda_elapsed_ms');parts.append(r)
            return ({k:np.concatenate([r[k] for r in parts]) for k in parts[0]} if parts else {k:v[:0] for k,v in b.items() if k!='cuda_elapsed_ms'}),elapsed
        values,elapsed=evaluate_all(batch_size)
        error=float(np.abs(values['top1_ADE']-g['Jswap'].ravel()).max()) if len(selections) else 0.
        if error>1e-5 and batch_size>1:
            print('FALLBACK_NATIVE_SINGLETON',sid,'error',error,flush=True)
            values,elapsed=evaluate_all(1);batch_size=1;error=float(np.abs(values['top1_ADE']-g['Jswap'].ravel()).max())
        assert error<=1e-5,(sid,error)
        fields={**values,'D':d,'out_rank':out,'in_rank':inc,
            'mode_switched':values['top_mode']!=b['top_mode'][0],
            'delta_margin':values['top1_top2_logit_margin']-b['top1_top2_logit_margin'][0],
            'D_minADE_all':b['minADE_all'][0]-values['minADE_all'],
            'D_minADE_top6':b['minADE_top6'][0]-values['minADE_top6'],
            'fixed_baseline_query_ADE':values['mode_ADE'][:,b['top_mode'][0]],
            'out_tokens':np.asarray(tokens[:19]),'in_tokens':np.asarray(tokens[19:])}
        fields['D_fixed_baseline_query']=b['top1_ADE'][0]-fields['fixed_baseline_query_ADE']
        fields['D_rerank_component']=fields['fixed_baseline_query_ADE']-values['top1_ADE']
        for key,value in b.items():
            if key!='cuda_elapsed_ms':fields['baseline_'+key]=value[0]
        save_npz(path,**fields)
        record=dict(scene_id=sid,contract=p['contract'],sha256=sha(path),swaps=len(d),modes=int(values['logits'].shape[1]),
            actual_batch_size=batch_size,top1_cached_ADE_max_error_m=error,probe_batch_singleton_error_m=float(probe_error),
            repeat_baseline_exact=True,parameter_device=runtime['parameter_device'],output_device='cuda:0',
            cuda_elapsed_ms=elapsed,peak_gpu_allocated_bytes=int(torch.cuda.max_memory_allocated()),
            baseline_margin=float(b['top1_top2_logit_margin'][0]))
        write(done,record);records.append(record)
        write(root/'mode_progress.json',dict(status='running',completed_scenes=len(records),swaps=sum(r['swaps'] for r in records),last_scene=sid))
        print('MODES',number,'/100',sid,'swaps',len(d),'GPU_ms',round(elapsed),'parity',error,flush=True)
    assert len(records)==100 and sum(r['swaps'] for r in records)==33497
    runtime.update(completed=True,scenes=100,swaps=33497,wall_seconds=time.time()-start,
        total_cuda_elapsed_ms=sum(r['cuda_elapsed_ms'] for r in records),
        max_top1_cached_ADE_error_m=max(r['top1_cached_ADE_max_error_m'] for r in records),
        peak_gpu_allocated_bytes=int(torch.cuda.max_memory_allocated()),records=records)
    write(root/'GPU_execution.json',runtime)
    write(root/'mode_progress.json',dict(status='complete',completed_scenes=100,swaps=33497))
    print('MODES_GPU_COMPLETE',flush=True)

if __name__=='__main__':main()
