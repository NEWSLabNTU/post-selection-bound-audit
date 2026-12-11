"""Materialize strict nested features; no target file access during forecasting."""
from bootstrap import *
from motion_worker import tag
import numpy as np
def main():
    plan=read(HERE/'plan.json');root=Path(plan['run_root']);p=read(SNAPSHOT/'panel.json');proof=[]
    for w in range(3):assert read(root/('motion_progress_'+str(w)+'.json'))['status']=='complete'
    by_sid={e['scene_id']:e for e in p['entries']}
    def save_both(f,k,part,sid,desc,training_ids,label):
        sf=load_npz(ASSETS/'prepared'/sid/'inputs.npz');wf=load_npz(ASSETS/'native_inputs/WF'/(sid+'.npz'))
        tokens=read(ASSETS/'native_inputs/WF'/(sid+'.json'))
        wd,extra=native_descriptors(tokens['original_SF_tokens'],desc,tokens['native_tokens'],wf)
        for model,inp,dd,budget in [('SF',sf,desc,18),('WF',wf,wd,19)]:
            q=root/'inner_features'/model/str(f)/str(k)/part/(sid+'.npz') if k is not None else root/'outer_features'/model/str(f)/part/(sid+'.npz')
            save_npz(q,X=build184(inp,dd,budget));proof.append(dict(model=model,fold=f,inner=k,part=part,scene_id=sid,donor=label,
                donor_train_ids=training_ids,sha256=sha(q),file=str(q),extra_CV=extra if model=='WF' else []))
    for f in range(5):
        s=p['splits'][str(f)];groups=[i['predict_ids'] for i in s['inner']]
        for k in range(4):
            val=set(groups[k]);tr=set(s['outer_train'])-val
            for sid in s['outer_train']:
                own=next(i for i,g in enumerate(groups) if sid in g)
                if own==k:
                    ids=sorted(tr)
                    if f in (3,4):
                        j=next(j for j in plan['motion_training_jobs'] if j['fold']==f and j['kind']=='parent60' and j['excluded']==[k]);label=tag(j)
                        desc=load_npz(root/'motion'/label/'descriptors'/(sid+'.npz'))['future16']
                    else:
                        metadata=read(ASSETS/'donors'/str(f)/('motion_inner_'+str(k)+'.json'))
                        assert set(metadata['contract']['train_ids'])==tr;label='verified_legacy_parent60_'+str(f)+'_'+str(k)
                        old=feature(None,'SF',f,'train',sid);desc=recover_future16(old,p['native_N']['SF'][sid])
                    part='val'
                else:
                    excluded=sorted([k,own]);j=next(j for j in plan['motion_training_jobs'] if j['fold']==f and j['kind']=='subcrossfit' and j['excluded']==excluded)
                    label=tag(j);ids=j['train_ids'];assert not val&set(ids) and sid not in ids
                    desc=load_npz(root/'motion'/label/'descriptors'/(sid+'.npz'))['future16'];part='train'
                assert not val&set(ids);save_both(f,k,part,sid,desc,ids,label)
        if f in (3,4):
            for part,seq in [('train',s['outer_train']),('test',s['outer_test'])]:
                for sid in seq:
                    if part=='train':
                        own=next(i for i,g in enumerate(groups) if sid in g)
                        j=next(j for j in plan['motion_training_jobs'] if j['fold']==f and j['kind']=='parent60' and j['excluded']==[own])
                    else:j=next(j for j in plan['motion_training_jobs'] if j['fold']==f and j['kind']=='parent80')
                    label=tag(j);dd=load_npz(root/'motion'/label/'descriptors'/(sid+'.npz'))['future16']
                    save_both(f,None,part,sid,dd,j['train_ids'],label)
        print('STRICT_NESTED_FEATURES_FOLD_COMPLETE',f,flush=True)
    write(root/'feature_provenance.json',dict(passed=True,proof=proof,heldout_target_access=False,inner_val_excluded_from_all_inner_feature_donors=True,
        repaired_outer_folds=[3,4],unchanged_outer_folds=[0,1,2]))
if __name__=='__main__':main()
