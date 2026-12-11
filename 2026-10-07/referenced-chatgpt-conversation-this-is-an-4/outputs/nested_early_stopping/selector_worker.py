"""Nested stopping selection: inner U only; no outer-test scoring in this process."""
from bootstrap import *
import numpy as np,torch,argparse,time
from cross_backbone.train import ranker,scene_loss
def model_init(seed,fold):
    torch.manual_seed(seed+fold);m=ranker();opt=torch.optim.AdamW(m.parameters(),lr=.001,weight_decay=.0001)
    return m,opt,np.random.default_rng(seed+fold)
def step(m,opt,rng,data,count):
    m.train();opt.zero_grad();loss=0.
    for x,d in data:loss+=scene_loss(m,x,d,rng,512,1e-5)/count
    loss.backward();torch.nn.utils.clip_grad_norm_(m.parameters(),5);opt.step()
def main():
    a=argparse.ArgumentParser();a.add_argument('--worker',type=int,required=True);args=a.parse_args()
    plan=read(HERE/'plan.json');root=Path(plan['run_root']);p=read(SNAPSHOT/'panel.json');c=config(plan['formal_config'])
    torch.set_num_threads(4);torch.use_deterministic_algorithms(True);seed=plan['seeds'][args.worker];done=[]
    assert read(root/'feature_provenance.json')['passed']
    for name in plan['models']:
        for f in range(5):
            for k,inner in enumerate(p['splits'][str(f)]['inner']):
                out=root/'inner_training'/name/str(f)/str(k)/str(seed);cc=digest([plan,name,f,k,seed])
                if (out/'complete.json').exists():verify_commit(out/'complete.json',cc);done.append([name,f,k]);continue
                val=set(inner['predict_ids']);ids=[sid for sid in p['splits'][str(f)]['outer_train'] if sid not in val]
                data=[];vx={};hashes={}
                for sid in ids:
                    path=root/'inner_features'/name/str(f)/str(k)/'train'/(sid+'.npz');x=load_npz(path)['X'];d=verified_gain(c,name,sid)['D'].ravel().astype(np.float32)
                    assert len(x)==len(d)
                    if len(d):data.append((torch.from_numpy(x),torch.from_numpy(d)))
                    hashes[sid]=sha(path)
                for sid in inner['predict_ids']:vx[sid]=load_npz(root/'inner_features'/name/str(f)/str(k)/'val'/(sid+'.npz'))['X']
                m,opt,rng=model_init(seed,f);rows=[];files=[];started=time.time()
                for update in range(1,1001):
                    step(m,opt,rng,data,60)
                    if update not in plan['checkpoints']:continue
                    m.eval();state=out/str(update)/'ranker.pt';state.parent.mkdir(parents=True,exist_ok=True);torch.save(dict(state_dict=m.state_dict()),state);files.append(state)
                    for sid,x in vx.items():
                        with torch.inference_mode():score=m(torch.from_numpy(x)).numpy()
                        q=out/str(update)/'scores'/(sid+'.npz');save_npz(q,scores=score);files.append(q)
                        ix=None if not len(score) or score.max()<=0 else int(score.argmax())
                        d=verified_gain(c,name,sid)['D'].ravel();u=0. if ix is None else float(d[ix])
                        rows.append(dict(model=name,outer_fold=f,inner_fold=k,seed=seed,step=update,scene_id=sid,U=u,action_index=ix))
                q=out/'validation_rows.json';write(q,rows);files.append(q)
                commit(out/'complete.json',cc,files,train_ids=ids,validation_ids=inner['predict_ids'],feature_hashes=hashes,
                    no_outer_test_gain_access=True,continuous_updates=1000)
                done.append([name,f,k]);write(root/('selector_progress_'+str(args.worker)+'.json'),dict(status='running',completed=done))
                print('INNER_SELECTOR_COMPLETE',name,f,k,seed,'seconds',time.time()-started,flush=True)
    write(root/('selector_progress_'+str(args.worker)+'.json'),dict(status='complete',completed=done))
if __name__=='__main__':main()
