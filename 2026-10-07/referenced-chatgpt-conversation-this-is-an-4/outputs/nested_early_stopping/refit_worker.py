"""Scratch80-scene refit; only fixed selected/100/1000 states score outer-test."""
from bootstrap import *
from selector_worker import model_init,step
from cross_backbone.features import select
import torch,numpy as np,argparse,time
def outer_path(root,name,f,part,sid):
    return root/'outer_features'/name/str(f)/part/(sid+'.npz') if f in (3,4) else SNAPSHOT/'features'/name/str(f)/part/(sid+'.npz')
def main():
    a=argparse.ArgumentParser();a.add_argument('--worker',type=int,required=True);args=a.parse_args()
    plan=read(HERE/'plan.json');root=Path(plan['run_root']);p=read(SNAPSHOT/'panel.json');c=config(plan['formal_config'])
    choices=read(root/'selected_steps.json');assert choices['outer_test_read'] is False
    seed=plan['seeds'][args.worker];torch.set_num_threads(4);torch.use_deterministic_algorithms(True);done=[]
    for name in plan['models']:
        for f in range(5):
            t=next(x['step'] for x in choices['choices'] if x['model']==name and x['outer_fold']==f)
            out=root/'outer_refit'/name/str(f)/str(seed);cc=digest([plan,choices,name,f,seed])
            if (out/'complete.json').exists():verify_commit(out/'complete.json',cc);done.append([name,f]);continue
            data=[];xx={};files=[]
            for sid in p['splits'][str(f)]['outer_train']:
                x=load_npz(outer_path(root,name,f,'train',sid))['X'];d=verified_gain(c,name,sid)['D'].ravel().astype(np.float32)
                if len(d):data.append((torch.from_numpy(x),torch.from_numpy(d)))
            # Observations/features only; outer-test gains remain unread.
            for sid in p['splits'][str(f)]['outer_test']:xx[sid]=load_npz(outer_path(root,name,f,'test',sid))['X']
            m,opt,rng=model_init(seed,f);variants={100:['fixed100'],1000:['fixed1000']}
            variants.setdefault(t,[]).append('inner_stopped')
            for update in range(1,1001):
                step(m,opt,rng,data,80)
                if update not in variants:continue
                m.eval()
                if f not in (3,4):
                    old=Path(plan['baseline_reference'])/'trajectories'/name/str(seed)/str(f)/'checkpoints'/str(update)/'training_state.pt'
                    state=torch.load(old,map_location='cpu',weights_only=True)['state_dict']
                    assert all(torch.equal(v,state[k]) for k,v in m.state_dict().items())
                for variant in variants[update]:
                    folder=out/variant;folder.mkdir(parents=True,exist_ok=True);state=folder/'ranker.pt'
                    torch.save(dict(state_dict=m.state_dict(),updates=update),state);files.append(state);rows=[]
                    for sid,x in xx.items():
                        with torch.inference_mode():score=m(torch.from_numpy(x)).numpy()
                        q=folder/'scores'/(sid+'.npz');save_npz(q,scores=score);files.append(q)
                        ix,subset=select(score,p['native_N'][name][sid],plan['native_K'][name])
                        rows.append(dict(scene_id=sid,action_index=ix,subset=list(subset)))
                    q=folder/'decisions.json';write(q,dict(rows=rows,outer_test_labels_read=False,selected_updates=update));files.append(q)
            commit(out/'complete.json',cc,files,no_outer_test_gain_access=True,scratch_refit=True,inner_chosen_t=t)
            done.append([name,f]);write(root/('refit_progress_'+str(args.worker)+'.json'),dict(status='running',completed=done))
            print('OUTER_REFIT_COMPLETE',name,f,seed,t,flush=True)
    write(root/('refit_progress_'+str(args.worker)+'.json'),dict(status='complete',completed=done))
if __name__=='__main__':main()
