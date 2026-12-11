"""Thirty uninterrupted original-objective trajectories; no OOF label access."""
import os
os.environ['CUDA_VISIBLE_DEVICES']=''
os.environ['OMP_WAIT_POLICY']='PASSIVE'
os.environ['KMP_BLOCKTIME']='0'
from bootstrap import *
import argparse,time
import numpy as np
import torch

def scores(m,x):
    with torch.inference_mode():return m(torch.from_numpy(x)).numpy()

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--worker',type=int,required=True)
    args=parser.parse_args();plan=read(HERE/'plan.json');worker=args.worker
    assert worker in range(3)
    assert torch.__version__=='2.7.1+cpu' and np.__version__=='2.0.2'
    torch.set_num_threads(4);torch.use_deterministic_algorithms(True)
    assert not torch.cuda.is_available()
    root=Path(plan['run_root']);c=config(plan['formal_config']);p=panel(c);require_alignment(c)
    source={str(path):sha(path) for path in [HERE/'train.py',HERE/'bootstrap.py',WORKSPACE/'outputs/objective_ablation/local_support.py',WORKSPACE/'outputs/cross_backbone_validation/cross_backbone/train.py']}
    contract=digest(dict(plan=plan,sources=source,formal=p['contract'],torch=torch.__version__,numpy=np.__version__,threads=4))
    write(root/('worker_'+str(worker)+'_lock.json'),dict(contract=contract,source=source,plan=plan,
        GPU_used=False,torch=torch.__version__,numpy=np.__version__,threads=4,worker=worker,pid=os.getpid()))
    seed=plan['seeds'][worker];completed=[]
    for name in plan['models']:
        for fold in range(5):
            out=root/'trajectories'/name/str(seed)/str(fold);cc=digest([contract,name,seed,fold])
            if (out/'complete.json').exists():
                verify_commit(out/'complete.json',cc);completed.append([name,seed,fold]);continue
            tensors=[];xs={'train':{},'test':{}};gh={};fh={}
            for sid in p['splits'][str(fold)]['outer_train']:
                x=feature(c,name,fold,'train',sid);d=verified_gain(c,name,sid)['D'].ravel().astype(np.float32)
                assert len(x)==len(d);xs['train'][sid]=x
                if len(d):tensors.append((sid,torch.from_numpy(x),torch.from_numpy(d)))
                gh[sid]=sha(Path(c['run_root'])/'gains'/name/(sid+'.npz'));fh['train/'+sid]=sha(feature_path(name,fold,'train',sid))
            for sid in p['splits'][str(fold)]['outer_test']:
                xs['test'][sid]=feature(c,name,fold,'test',sid)
                fh['test/'+sid]=sha(feature_path(name,fold,'test',sid))
            torch.manual_seed(seed+fold);m=ranker();assert sum(v.numel() for v in m.parameters())==14321
            optimizer=torch.optim.AdamW(m.parameters(),lr=.001,weight_decay=.0001)
            rng=np.random.default_rng(seed+fold);initial=digest({k:v.detach().numpy().tolist() for k,v in m.state_dict().items()})
            start=time.time();loss_curve=[];first=1;checkpoints=[]
            # Resume only from a committed full training state. No restart at each checkpoint.
            for step in plan['checkpoints']:
                cp=out/'checkpoints'/str(step);cpcontract=digest([cc,step])
                if (cp/'complete.json').exists():
                    rec=verify_commit(cp/'complete.json',cpcontract)
                    state=torch.load(cp/'training_state.pt',map_location='cpu',weights_only=True)
                    m.load_state_dict(state['state_dict']);optimizer.load_state_dict(state['optimizer'])
                    torch.set_rng_state(state['torch_rng_state']);rng.bit_generator.state=read(cp/'continuation.json')['numpy_rng_state']
                    loss_curve=read(cp/'continuation.json')['loss_curve'];first=step+1;checkpoints.append(step)
            for update in range(first,1001):
                m.train();optimizer.zero_grad();total=0.
                for sid,x,d in tensors:total+=scene_loss(m,x,d,rng,512,1e-5)/80
                assert torch.isfinite(total);total.backward();torch.nn.utils.clip_grad_norm_(m.parameters(),5);optimizer.step()
                assert all(group['lr']==.001 for group in optimizer.param_groups)
                loss_curve.append(dict(update=update,loss=float(total.detach())))
                if update not in plan['checkpoints']:continue
                m.eval();cp=out/'checkpoints'/str(update);cp.mkdir(parents=True,exist_ok=True);files=[]
                state=cp/'training_state.pt';torch.save(dict(state_dict=m.state_dict(),optimizer=optimizer.state_dict(),torch_rng_state=torch.get_rng_state(),update=update),state);files.append(state)
                cont=cp/'continuation.json';write(cont,dict(numpy_rng_state=rng.bit_generator.state,loss_curve=loss_curve));files.append(cont)
                decisions=[]
                if update==100:
                    reference=Path(plan['reference_run'])/'training/baseline'/name/str(seed)/str(fold)
                    original=read(reference/'complete.json');verify_commit(reference/'complete.json',original['contract'])
                    previous=torch.load(reference/'ranker.pt',map_location='cpu',weights_only=True)['state_dict']
                    assert all(torch.equal(v,previous[k]) for k,v in m.state_dict().items()),'100-step original objective differs'
                for part,xx in xs.items():
                    for sid,x in xx.items():
                        s=scores(m,x)
                        if update==100:
                            old=load_npz(reference/'scores'/part/(sid+'.npz'))['scores'];assert np.array_equal(s,old)
                        path=cp/'scores'/part/(sid+'.npz');save_npz(path,scores=s);files.append(path)
                        ix,subset=select(s,p['native_N'][name][sid],c['K'][name])
                        decisions.append(dict(part=part,scene_id=sid,action_index=ix,selected_ranks=list(subset),max_score=float(s.max()) if len(s) else None))
                path=cp/'decisions.json';write(path,dict(rows=decisions,heldout_labels_read=False,checkpoint_selected_by_OOF=False));files.append(path)
                commit(cp/'complete.json',digest([cc,update]),files,model=name,seed=seed,fold=fold,update=update,
                    initialization=initial,train_gain_files=gh,feature_files=fh,continuous_trajectory=True,
                    lr=.001,scheduler=None,loss='2BCE+RankNet',baseline100_bitwise_equal=update==100)
                checkpoints.append(update)
                write(root/('progress_worker_'+str(worker)+'.json'),dict(status='running',completed=completed,
                    current=[name,seed,fold],update=update,completed_trajectories=len(completed)))
                print('CHECKPOINT_COMMITTED',name,seed,fold,update,'seconds',round(time.time()-start,1),flush=True)
            assert checkpoints==plan['checkpoints']
            commit(out/'complete.json',cc,[out/'checkpoints'/str(step)/'complete.json' for step in checkpoints],
                checkpoints=checkpoints,continuous=True,updates=1000,initialization=initial,worker=worker)
            completed.append([name,seed,fold])
    write(root/('progress_worker_'+str(worker)+'.json'),dict(status='complete',completed=completed,completed_trajectories=10,GPU_used=False))
    print('WORKER_COMPLETE',worker,flush=True)

if __name__=='__main__':main()
