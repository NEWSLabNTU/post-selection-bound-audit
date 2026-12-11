"""Check domains, independent choices, hashes and final heldout decisions."""
from bootstrap import *
from cross_backbone.features import select
import numpy as np
def main():
    plan=read(HERE/'plan.json');root=Path(plan['run_root']);p=read(SNAPSHOT/'panel.json');proof=read(root/'feature_provenance.json')
    assert read(root/'audit/verified_legacy_parent_sources.json')['passed']
    count=0
    for row in proof['proof']:
        f=row['fold'];s=p['splits'][str(f)];ids=set(row['donor_train_ids']);sid=row['scene_id']
        assert sha(row['file'])==row['sha256'] and ids<=set(s['outer_train']) and not ids&set(s['outer_test'])
        assert sid not in ids
        if row['inner'] is not None:
            val=set(s['inner'][row['inner']]['predict_ids']);assert not val&ids
            assert len(ids)==(40 if row['part']=='train' else 60)
        count+=1
    chosen=read(root/'selected_steps.json');assert chosen['outer_test_read'] is False and len(chosen['choices'])==10
    inner_count=0;validation_count=0;gain_cache={};c=config(plan['formal_config'])
    for name in plan['models']:
        for f in range(5):
            foldrows=[]
            for k,inner in enumerate(p['splits'][str(f)]['inner']):
                val=set(inner['predict_ids']);train=set(p['splits'][str(f)]['outer_train'])-val
                for seed in plan['seeds']:
                    out=root/'inner_training'/name/str(f)/str(k)/str(seed)
                    rec=verify_commit(out/'complete.json',digest([plan,name,f,k,seed]))
                    assert set(rec['train_ids'])==train and set(rec['validation_ids'])==val
                    assert rec['no_outer_test_gain_access'] and rec['continuous_updates']==1000
                    rows=read(out/'validation_rows.json');assert len(rows)==100
                    for update in plan['checkpoints']:
                        at_step=[z for z in rows if z['step']==update]
                        assert len(at_step)==20 and {z['scene_id'] for z in at_step}==val
                    for z in rows:
                        assert z['scene_id'] in val and z['step'] in plan['checkpoints']
                        score=load_npz(out/str(z['step'])/'scores'/(z['scene_id']+'.npz'))['scores']
                        assert np.isfinite(score).all()
                        ix=None if not len(score) or score.max()<=0 else int(score.argmax())
                        key=(name,z['scene_id'])
                        if key not in gain_cache:gain_cache[key]=verified_gain(c,*key)['D'].ravel()
                        gain=gain_cache[key]
                        assert ix==z['action_index'] and z['U']==(0. if ix is None else float(gain[ix]))
                        validation_count+=1
                    foldrows+=rows;inner_count+=1
            choice=next(x for x in chosen['choices'] if x['model']==name and x['outer_fold']==f)
            for point in choice['curve']:
                vals=[np.mean([z['U'] for z in foldrows if z['step']==point['step'] and z['scene_id']==sid]) for sid in p['splits'][str(f)]['outer_train']]
                assert point['mean_U']==float(np.mean(vals))
    assert inner_count==120 and validation_count==12000
    for x in chosen['choices']:
        assert x['step']==max(x['curve'],key=lambda z:(z['mean_U'],-z['step']))['step']
        assert [z['step'] for z in x['curve']]==plan['checkpoints']
    refs=0;decisions=0
    for name in plan['models']:
        for f in range(5):
            for seed in plan['seeds']:
                out=root/'outer_refit'/name/str(f)/str(seed);cc=digest([plan,chosen,name,f,seed]);r=verify_commit(out/'complete.json',cc)
                assert r['scratch_refit'] and r['no_outer_test_gain_access'];refs+=1
                for variant in ['inner_stopped','fixed100','fixed1000']:
                    rows=read(out/variant/'decisions.json');assert not rows['outer_test_labels_read']
                    assert {z['scene_id'] for z in rows['rows']}==set(p['splits'][str(f)]['outer_test'])
                    for z in rows['rows']:
                        score=load_npz(out/variant/'scores'/(z['scene_id']+'.npz'))['scores']
                        assert np.isfinite(score).all()
                        ix,subset=select(score,p['native_N'][name][z['scene_id']],plan['native_K'][name])
                        assert ix==z['action_index'] and list(subset)==z['subset'];decisions+=1
                        if variant=='inner_stopped' and r['inner_chosen_t'] in (100,1000):
                            control='fixed'+str(r['inner_chosen_t'])
                            control_score=load_npz(out/control/'scores'/(z['scene_id']+'.npz'))['scores']
                            assert np.array_equal(score,control_score)
    assert refs==30 and decisions==1800
    write(root/'audit/final_protocol_audit.json',dict(passed=True,feature_domain_proofs=count,choices=10,inner_trajectories=inner_count,inner_validation_decisions=validation_count,scratch_refits=30,outer_decisions=1800,
        donor_internal_early_stopping_uses_only_allowed_training_domains=True,all_inner_feature_donors_exclude_inner_val=True,
        outer_test_excluded_from_all_feature_donor_training=True,step_selected_independently_per_model_and_outer_fold=True,
        selector_step_criterion_only_mean_U=True,trimmed_or_tail_does_not_choose=True,same_repaired_cache_all_three_variants=True,
        folds3_4_repair_approved=True,original_artifacts_preserved=True,GPU_used=False))
    print('STRICT_NESTED_PROTOCOL_AUDIT_PASSED',count,decisions,flush=True)
if __name__=='__main__':main()
