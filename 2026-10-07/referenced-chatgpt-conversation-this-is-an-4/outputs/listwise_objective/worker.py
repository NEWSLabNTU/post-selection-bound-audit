"""All three objectives share initialization, batches, stopping and runtime."""
from engine import *
import argparse,time
from scipy.stats import rankdata
def main():
    a=argparse.ArgumentParser();a.add_argument('--stage',choices=['inner','refit'],required=True);a.add_argument('--worker',type=int,required=True);args=a.parse_args()
    plan=read(ROOT/'plan.json');p=read(INPUT/'panel.json');runtime=read(ROOT/'execution.json');device=runtime['device'];setup(device)
    assert read(RESULT/'audit/input_audit.json')['passed'];seed=plan['seeds'][args.worker];done=[]
    choices=read(RESULT/'selected_steps.json') if args.stage=='refit' else None
    for objective in plan['objectives']:
        for name in plan['models']:
            for f in range(5):
                for k in (range(4) if args.stage=='inner' else [None]):
                    started=time.time();s=p['splits'][str(f)]
                    val=s['inner'][k]['predict_ids'] if k is not None else s['outer_test']
                    train=[sid for sid in s['outer_train'] if sid not in set(val)]
                    prefix=INPUT/'inner_features'/name/str(f)/str(k) if k is not None else INPUT/'outer_features'/name/str(f)
                    tr=[(sid,prefix/'train'/(sid+'.npz')) for sid in train]
                    va=[(sid,prefix/('val' if k is not None else 'test')/(sid+'.npz')) for sid in val]
                    assert len(train)==(60 if k is not None else 80) and len(val)==20
                    out=RESULT/args.stage/objective/name/str(f)/(str(k) if k is not None else 'all')/str(seed)
                    if (out/'complete.json').exists():assert verify(out/'complete.json')['experiment_contract']==contract();done.append([objective,name,f,k]);continue
                    tb=SceneBatch(tr,name,device,train,plan)
                    vb=SceneBatch(va,name,device) # scoring never loads gain labels
                    m,opt,rng=initialize(seed,f,device,plan);rows=[];files=[];train_rows=[]
                    if k is not None:checkpoints=plan['checkpoints'];final=1000
                    else:
                        t=next(x['step'] for x in choices['choices'] if x['objective']==objective and x['model']==name and x['outer_fold']==f)
                        checkpoints=[t];final=t
                    losses=[]
                    for update in range(1,final+1):
                        loss=train_step(m,opt,rng,tb,objective,plan)
                        if update%50==0:losses.append([update,float(loss.detach().cpu())])
                        if update not in checkpoints:continue
                        m.eval();folder=out/str(update);folder.mkdir(parents=True,exist_ok=True)
                        q=folder/'ranker.pt';torch.save(dict(state_dict=m.cpu().state_dict(),updates=update),q);m.to(device);files.append(q)
                        scores=vb.arrays(m)
                        for sid,score in scores.items():
                            q=folder/'scores'/(sid+'.npz');save_npz(q,scores=score);files.append(q)
                            ix,ss=subset(score,p['native_N'][name][sid],plan['K'][name]);r=dict(objective=objective,model=name,outer_fold=f,inner_fold=k,seed=seed,step=update,scene_id=sid,action_index=ix,subset=ss)
                            if k is not None:
                                d=gain(name,sid)['D'].ravel();r['U']=0. if ix is None else float(d[ix])
                            rows.append(r)
                        # Train diagnostics never influence checkpoint choice.
                        for sid,score in tb.arrays(m).items():
                            d=gain(name,sid)['D'].ravel();ix,_=subset(score,p['native_N'][name][sid],plan['K'][name])
                            u=0. if ix is None else float(d[ix]);g1=max(0.,float(d.max())) if len(d) else 0.;oracle=None
                            if g1>1e-5:oracle=float(100*(rankdata(-score)[d>=d.max()-1e-5].mean()-1)/(len(d)-1)) if len(d)>1 else 0.
                            train_rows.append(dict(step=update,scene_id=sid,U=u,top1_regret=g1-u,oracle_percentile=oracle,catastrophic_0p5=u<-.5))
                    q=out/'decisions.json';write(q,dict(rows=rows,outer_test_gain_access=False));files.append(q)
                    q=out/'train_diagnostics.json';write(q,train_rows);files.append(q)
                    q=out/'loss_curve.json';write(q,losses);files.append(q)
                    commit(out/'complete.json',files,train_ids=train,validation_ids=val,objective=objective,model=name,fold=f,seed=seed,
                        feature_hashes={sid:sha(path) for sid,path in tr+va},no_outer_test_gain_access=True,continuous_updates=final,
                        scratch_refit=k is None,elapsed_s=time.time()-started,runtime=runtime,experiment_contract=contract())
                    done.append([objective,name,f,k]);write(RESULT/(args.stage+'_progress_'+str(args.worker)+'.json'),dict(status='running',completed=done))
                    print('COMPLETE',args.stage,objective,name,f,k,seed,final,round(time.time()-started,2),flush=True)
    write(RESULT/(args.stage+'_progress_'+str(args.worker)+'.json'),dict(status='complete',completed=done))
if __name__=='__main__':main()
