"""CPU-only fixed-budget cross-backbone objective ablation; native assets immutable."""
import os
os.environ['CUDA_VISIBLE_DEVICES']=''
import argparse
import sys
import time
from pathlib import Path
from local_support import config,panel,require_alignment,feature,feature_path,verified_gain
import numpy as np
import torch
sys.path.insert(0,'/root/autodl-tmp/cross_backbone_validation_v2')
from cross_backbone.common import read,write,sha,digest,save_npz,commit,verify_commit
from cross_backbone.train import ranker
from cross_backbone.features import select
from losses import objective,tail_recall

def raw_scores(model,x):
    with torch.inference_mode():return model(torch.from_numpy(x)).numpy()

def training_tail(model,tensors):
    result={str(t):dict(count=0,suppressed=0) for t in (.1,.5)}
    selected=[]
    for sid,x,gain in tensors:
        with torch.inference_mode():s=model(x).numpy()
        d=gain.numpy();ix=int(s.argmax()) if len(s) and s.max()>0 else None
        selected.append(dict(scene_id=sid,action_index=ix,max_score=float(s.max()) if len(s) else None,
                             selected_U=0. if ix is None else float(d[ix])))
        for t in (.1,.5):
            rr=tail_recall(s,d,t);result[str(t)]['count']+=rr['count'];result[str(t)]['suppressed']+=rr['suppressed']
    for rr in result.values():rr['recall']=rr['suppressed']/rr['count'] if rr['count'] else None
    return dict(tail=result,mean_selected_U=float(sum(r['selected_U'] for r in selected)/80),
                denominator_scenes=80,zero_action_scenes=80-len(selected),rows=selected)

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--model',choices=['SF','WF'],required=True)
    parser.add_argument('--plan',default=str(Path(__file__).absolute().parent/'plan.local.json'));args=parser.parse_args()
    plan=read(args.plan);root=Path(plan['run_root']);name=args.model;c=config(plan['formal_config']);p=panel(c);require_alignment(c)
    assert plan['main_updates']==c['training']['updates']==100
    assert plan['seeds']==c['training']['seeds'] and c['selector_device']=='cpu'
    torch.set_num_threads(4);torch.use_deterministic_algorithms(True)
    assert not torch.cuda.is_available()
    sources={x:sha(Path(__file__).absolute().parent/x) for x in ('losses.py','train_local.py','local_support.py')}
    contract=digest(dict(plan=plan,formal=p['contract'],sources=sources,
                         runtime=dict(torch=torch.__version__,numpy=np.__version__,threads=4,device='cpu')))
    write(root/('lock_'+name+'.json'),dict(contract=contract,plan=plan,formal_contract=p['contract'],sources=sources,
            GPU_used=False,CUDA_VISIBLE_DEVICES='',torch=torch.__version__,numpy=np.__version__,cpu_threads=4,pid=os.getpid()))
    def dataset(fold):
        train=[];train_x={};test_x={};gain_hashes={};feature_hashes={}
        for sid in p['splits'][str(fold)]['outer_train']:
            x=feature(c,name,fold,'train',sid);d=verified_gain(c,name,sid)['D'].ravel().astype(np.float32)
            assert len(x)==len(d);train_x[sid]=x
            if len(d):train.append((sid,torch.from_numpy(x),torch.from_numpy(d)))
            gain_hashes[sid]=sha(Path(c['run_root'])/'gains'/name/(sid+'.npz'))
            feature_hashes['train/'+sid]=sha(feature_path(name,fold,'train',sid))
        for sid in p['splits'][str(fold)]['outer_test']:
            test_x[sid]=feature(c,name,fold,'test',sid)
            feature_hashes['test/'+sid]=sha(feature_path(name,fold,'test',sid))
        return train,train_x,test_x,gain_hashes,feature_hashes
    def initialize(seed,fold):
        torch.manual_seed(seed+fold);m=ranker();assert sum(pp.numel() for pp in m.parameters())==14321
        optimizer=torch.optim.AdamW(m.parameters(),lr=.001,weight_decay=.0001)
        return m,optimizer,np.random.default_rng(seed+fold)
    def update(m,optimizer,rng,tensors,kind):
        m.train();optimizer.zero_grad();total=0.
        for sid,x,gain in tensors:total+=objective(m,x,gain,rng,kind,512,1e-5,plan['magnitude_scale_m'])/80
        assert torch.isfinite(total);total.backward();torch.nn.utils.clip_grad_norm_(m.parameters(),5);optimizer.step()
        return float(total.detach())
    completed=[]
    for fold in range(5):
        tensors,train_x,test_x,gh,fh=dataset(fold)
        for kind in plan['losses']:
            for seed in plan['seeds']:
                out=root/'training'/kind/name/str(seed)/str(fold);cc=digest([contract,kind,name,seed,fold])
                if (out/'complete.json').exists():
                    verify_commit(out/'complete.json',cc);completed.append([kind,seed,fold]);continue
                started=time.time();m,optim,rng=initialize(seed,fold)
                initial=digest({key:v.detach().numpy().tolist() for key,v in m.state_dict().items()})
                trace=[]
                for step in range(1,101):
                    value=update(m,optim,rng,tensors,kind)
                    if step in (25,50,75,100):
                        m.eval();tr=training_tail(m,tensors);trace.append(dict(update=step,loss=value,**{k:v for k,v in tr.items() if k!='rows'}))
                m.eval();out.mkdir(parents=True,exist_ok=True);files=[]
                state=out/'ranker.pt';torch.save(dict(state_dict=m.state_dict(),contract=cc,loss=kind,K=c['K'][name],plan=plan),state);files.append(state)
                reload=ranker();reload.load_state_dict(torch.load(state,map_location='cpu',weights_only=True)['state_dict']);reload.eval()
                if kind=='baseline':
                    original=Path(c['run_root'])/'training'/name/str(seed)/str(fold)/'ranker.pt'
                    old=torch.load(original,map_location='cpu',weights_only=True)['state_dict']
                    # CPU platform arithmetic differs slightly; require equality to the independently rerun local baseline.
                    local=torch.load(Path(plan['local_baseline_validation'])/name/str(seed)/str(fold)/'ranker.pt',map_location='cpu',weights_only=True)['state_dict']
                    assert all(torch.equal(v,local[k]) for k,v in m.state_dict().items()),'Local baseline training changed'
                decisions=[]
                for part,xs in [('train',train_x),('test',test_x)]:
                    for sid,x in xs.items():
                        s=raw_scores(m,x);assert np.array_equal(s,raw_scores(reload,x))
                        if kind=='baseline' and part=='test':
                            # Frozen original OOF scores verified by archive manifest before extraction.
                            with np.load(Path(c['run_root'])/'training'/name/str(seed)/str(fold)/'scores'/(sid+'.npz')) as z:
                                assert select(s,p['native_N'][name][sid],c['K'][name])==select(z['scores'],p['native_N'][name][sid],c['K'][name])
                        score_path=out/'scores'/part/(sid+'.npz');save_npz(score_path,scores=s);files.append(score_path)
                        if part=='test':
                            ix,subset=select(s,p['native_N'][name][sid],c['K'][name])
                            decisions.append(dict(scene_id=sid,action_index=ix,selected_ranks=list(subset),max_score=float(s.max()) if len(s) else None))
                choice=out/'decisions.json';write(choice,dict(contract=cc,rows=decisions,heldout_gain_read_for_selection=False));files.append(choice)
                curve=out/'training_curve.json';write(curve,trace);files.append(curve)
                commit(out/'complete.json',cc,files,loss=kind,model=name,seed=seed,fold=fold,
                    baseline_OOF_decisions_reproduced_exact=kind=='baseline',original_parameters_bitwise_equal=False,execution_platform='Windows_CPU',train_gain_files=gh,feature_files=fh,
                    initialization=initial,updates=100,CPU=True,training_seconds=time.time()-started)
                completed.append([kind,seed,fold])
                write(root/('progress_'+name+'.json'),dict(status='main_running',completed=completed,main_models=len(completed)))
                print(name,kind,seed,fold,'MAIN_DONE',len(completed),'/60','seconds',round(time.time()-started,1),flush=True)
    # Separate, symmetric, train-only optimization probe. All train actions are
    # already present in baseline BCE; pair sampling remains the same512.
    probe=plan['upper_bound_probe'];fold=probe['fold'];seed=probe['seed'];kind='baseline'
    out=root/'probe'/name;cc=digest([contract,'upper_bound_probe',name])
    if not (out/'complete.json').exists():
        tensors,train_x,test_x,gh,fh=dataset(fold);m,optim,rng=initialize(seed,fold);trace=[];files=[]
        # test_x is loaded for source parity by dataset(), but is never scored,
        # labelled, or used for this train-only probe.
        del test_x
        for step in range(1,probe['updates']+1):
            value=update(m,optim,rng,tensors,kind)
            if step in probe['checkpoint_updates']:
                m.eval();tr=training_tail(m,tensors);trace.append(dict(update=step,loss=value,**tr))
                for sid,x in train_x.items():
                    s=raw_scores(m,x);path=out/'scores'/str(step)/(sid+'.npz');save_npz(path,scores=s);files.append(path)
                    if step==100:
                        with np.load(root/'training/baseline'/name/str(seed)/str(fold)/'scores/train'/(sid+'.npz')) as old:assert np.array_equal(s,old['scores'])
                write(out/'curve.json',trace)
                print(name,'TRAIN_ONLY_PROBE',step,'recall',tr['tail'],'mean_U',tr['mean_selected_U'],flush=True)
        state=out/'ranker_1000.pt';torch.save(dict(state_dict=m.state_dict(),plan=probe),state);files.append(state);files.append(out/'curve.json')
        commit(out/'complete.json',cc,files,train_only=True,updates=1000,all_train_actions=True,pairs=512)
    else:verify_commit(out/'complete.json',cc)
    write(root/('progress_'+name+'.json'),dict(status='complete',completed=completed,main_models=60,probe_complete=True))
    print(name,'ALL_MAIN_AND_PROBE_COMPLETE',flush=True)

if __name__=='__main__':main()
