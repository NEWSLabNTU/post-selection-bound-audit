from core import *
from weights import distribution
from functools import lru_cache
import argparse,itertools
@lru_cache(None)
def metaof(p,new):return verify(Path(p)/'complete.json') if new else old.verify(Path(p)/'complete.json')
def side_channel(stage,model,f,seed,sid,ids,excluded):
    own=next(g for g,ss in enumerate(groups(f)) if sid in ss)
    if stage=='deep':
        remaining=next(g for g in range(4) if g!=own and g not in excluded)
        root=RESULT/'B20'/model/str(f)/str(remaining)/str(seed);meta=metaof(str(root),True);q=root/'scores'/(sid+'.npz');step=PLAN['deep_policy_fixed_step'];sel=[]
    elif stage=='calibration':
        k=excluded[0];pair='_'.join(map(str,sorted([k,own])));root=PREV/'results/deep/B'/model/str(f)/pair/str(seed);meta=metaof(str(root),False);step=PLAN['deep_policy_fixed_step'];q=root/str(step)/'val'/(sid+'.npz');sel=[]
    else:
        root=PREV/'results/calibration/B'/model/str(f)/str(own)/str(seed);meta=metaof(str(root),False)
        ch=next(x for x in read(PREV/'results/checkpoint_choices.json')['choices'] if (x['model'],x['fold'],x['calibration_group'],x['kind'])==(model,f,own,'B'));step=ch['step'];q=root/str(step)/'val'/(sid+'.npz');sel=ch['selection_ids']
    allowed=set(ids)-{sid};assert set(meta['train_ids'])<=allowed and set(sel)<=allowed
    assert not set(meta['train_ids'])&set(s for g in excluded for s in groups(f)[g])
    return npz(q)['scores'],dict(scene_id=sid,policy_train_ids=meta['train_ids'],policy_checkpoint_selection_ids=sel,policy_step=step,policy_source=str(q),policy_source_sha256=sha(q),own_group=own,stage=stage)
def train(arm,stage,model,f,seed,tp,vp,steps,out,excluded,allow_labels):
    if (out/'complete.json').exists():return verify(out/'complete.json')
    ids=[sid for sid,_ in tp];tb=SceneBatch(tp,model,'cpu',ids,OLD);vb=SceneBatch(vp,model,'cpu');w,p=old.weight(ids,model)
    qw=np.zeros(tuple(tb.mask.shape),np.float32);proof=[];support=[]
    for j,(sid,n) in enumerate(zip(tb.ids,tb.lengths)):
        score,record=side_channel(stage,model,f,seed,sid,ids,excluded)
        q,selected=distribution(n,arm,score,model,f,ids,sid,seed,PLAN['near_top_fraction'],PLAN['near_top_mixture_weight']);qw[j,:n]=q
        record.update(arm=arm,selected_indices=selected.tolist(),action_count=n,selected_count=len(selected));proof.append(record)
        d=gain(model,sid);top=int(score.argmax()) if n and score.max()>0 else None;y=d<-.5
        support.append(dict(scene_id=sid,cat_actions=int(y.sum()),near_cat_actions=int(y[selected].sum()),cat_probability_mass=float(q[y].sum()),crossfit_Top1_index=top,crossfit_Top1_cat=bool(top is not None and y[top]),crossfit_Top1_D=None if top is None else float(d[top]),crossfit_B_exec=top is not None))
    weight_tensor=torch.from_numpy(qw);m,opt,rng=initialize(seed,f,'cpu',OLD);constant=p==0
    logit=float(np.log(1/(1+sum(tb.lengths)))) if constant else None;rows=[];files=[]
    q=out/'weight_provenance.json';write(q,proof);files.append(q);q=out/'training_support.json';write(q,support);files.append(q)
    for update in range(1,max(steps)+1):
        if not constant:
            m.train();opt.zero_grad();logits=tb.scores(m);y=(tb.g<-.5).float()
            loss=(F.binary_cross_entropy_with_logits(logits,y,pos_weight=torch.tensor(w),reduction='none')*weight_tensor).sum(1).mean()
            assert torch.isfinite(loss);loss.backward();torch.nn.utils.clip_grad_norm_(m.parameters(),OLD['clip']);opt.step()
        if update not in steps:continue
        m.eval();folder=out/str(update);folder.mkdir(parents=True,exist_ok=True);q=folder/'model.pt';torch.save(dict(state_dict=m.state_dict(),constant_logit=logit,updates=update),q);files.append(q)
        for part,batch in [('val',vb),('train',tb)]:
            scores={sid:np.full(n,logit,np.float32) for sid,n in zip(batch.ids,batch.lengths)} if constant else batch.arrays(m)
            for sid,score in scores.items():
                q=folder/part/(sid+'.npz');save_npz(q,scores=score);files.append(q)
                if part=='train' or allow_labels:
                    d=gain(model,sid);v=old.scalar_loss(score,d,w)
                    rows.append(dict(step=update,part=part,scene_id=sid,risk_loss=v))
    q=out/'metrics.json';write(q,rows);files.append(q)
    commit(out/'complete.json',files,arm=arm,stage=stage,model=model,fold=f,seed=seed,train_ids=ids,validation_ids=vb.ids,excluded_groups=excluded,positive_weight=w,scene_equal_prevalence=p,constant_fallback=constant,allowed_validation_labels=allow_labels,checkpoint_steps=steps)
    print('RISK_COMPLETE',arm,stage,model,f,seed,str(out.relative_to(RESULT)),flush=True)
def main():
    a=argparse.ArgumentParser();a.add_argument('--stage',choices=['deep','calibration','outer'],required=True);a.add_argument('--worker',type=int,required=True);args=a.parse_args();setup('cpu');torch.set_num_threads(2);seed=PLAN['seeds'][args.worker]
    choices=read(RESULT/'checkpoint_choices.json') if args.stage!='deep' else None
    for model in PLAN['models']:
        for f in range(5):
            s=PANEL['splits'][str(f)]
            domains=list(itertools.combinations(range(4),2)) if args.stage=='deep' else [(k,) for k in range(4)] if args.stage=='calibration' else [()]
            for excluded in domains:
                if args.stage=='deep':
                    pair='_'.join(map(str,excluded));prefix=PREV/'results/deep_features'/model/str(f)/pair;val=[sid for g in excluded for sid in groups(f)[g]];part='val'
                elif args.stage=='calibration':prefix=INPUT/'inner_features'/model/str(f)/str(excluded[0]);val=groups(f)[excluded[0]];part='val'
                else:prefix=INPUT/'outer_features'/model/str(f);val=s['outer_test'];part='test'
                ids=[sid for sid in s['outer_train'] if sid not in set(val)];tp=[(sid,prefix/'train'/(sid+'.npz')) for sid in ids];vp=[(sid,prefix/part/(sid+'.npz')) for sid in val]
                for arm in ['R-sham','R1']:
                    if args.stage=='deep':steps=PLAN['checkpoints'];out=risksource(arm,args.stage,model,f,seed,pair=pair)
                    elif args.stage=='calibration':steps=[next(x['step'] for x in choices['choices'] if (x['arm'],x['model'],x['fold'],x['calibration_group'])==(arm,model,f,excluded[0]))];out=risksource(arm,args.stage,model,f,seed,k=excluded[0])
                    else:steps=[choices['outer_steps'][arm][model][str(f)]];out=risksource(arm,args.stage,model,f,seed)
                    train(arm,args.stage,model,f,seed,tp,vp,steps,out,list(excluded),args.stage=='deep')
if __name__=='__main__':main()
