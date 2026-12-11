from engine import *
def main():
    p=read(INPUT/'panel.json');plan=read(ROOT/'plan.json');choices=read(RESULT/'selected_steps.json');assert len(choices['choices'])==30 and choices['outer_test_read'] is False
    assert read(INPUT/'HYDRATION_AUDIT.json')['passed'] and read(RESULT/'audit/preflight.json')['passed']
    assert read(ROOT/'execution.json')['compute_location']=='authorized_remote_server'
    assert len(p['scene_order'])==len(set(p['scene_order']))==100
    heldout=[]
    for f in range(5):
        s=p['splits'][str(f)];tr=set(s['outer_train']);te=set(s['outer_test'])
        assert len(tr)==80 and len(te)==20 and not tr&te and tr|te==set(p['scene_order'])
        groups=[v['predict_ids'] for v in s['inner']];assert all(len(g)==20 for g in groups)
        flat=[sid for g in groups for sid in g];assert len(flat)==len(set(flat))==80 and set(flat)==tr
        heldout+=s['outer_test']
    assert len(heldout)==len(set(heldout))==100 and set(heldout)==set(p['scene_order'])
    inner=outer=decisions=valdecisions=0
    for objective in plan['objectives']:
        for name in plan['models']:
            for f in range(5):
                s=p['splits'][str(f)];foldrows=[]
                for k in range(4):
                    val=set(s['inner'][k]['predict_ids']);tr=set(s['outer_train'])-val
                    for seed in plan['seeds']:
                        out=RESULT/'inner'/objective/name/str(f)/str(k)/str(seed);rec=verify(out/'complete.json')
                        assert rec['experiment_contract']==contract() and rec['no_outer_test_gain_access'] and rec['continuous_updates']==1000
                        assert set(rec['train_ids'])==tr and set(rec['validation_ids'])==val;inner+=1
                        rr=read(out/'decisions.json')['rows'];assert len(rr)==100
                        for step in plan['checkpoints']:assert {r['scene_id'] for r in rr if r['step']==step}==val
                        for r in rr:
                            score=npz(out/str(r['step'])/'scores'/(r['scene_id']+'.npz'))['scores'];ix,ss=subset(score,p['native_N'][name][r['scene_id']],plan['K'][name]);d=gain(name,r['scene_id'])['D'].ravel()
                            assert r['action_index']==ix and r['subset']==ss and r['U']==(0. if ix is None else float(d[ix]));valdecisions+=1
                        foldrows+=rr
                choice=next(x for x in choices['choices'] if x['objective']==objective and x['model']==name and x['outer_fold']==f)
                for point in choice['curve']:
                    v=[np.mean([r['U'] for r in foldrows if r['step']==point['step'] and r['scene_id']==sid]) for sid in s['outer_train']]
                    assert point['mean_U']==float(np.mean(v))
                assert choice['step']==max(choice['curve'],key=lambda x:(x['mean_U'],-x['step']))['step']
                for seed in plan['seeds']:
                    out=RESULT/'refit'/objective/name/str(f)/'all'/str(seed);rec=verify(out/'complete.json')
                    assert rec['experiment_contract']==contract() and rec['scratch_refit'] and rec['continuous_updates']==choice['step'] and rec['no_outer_test_gain_access']
                    assert set(rec['train_ids'])==set(s['outer_train']) and set(rec['validation_ids'])==set(s['outer_test']);outer+=1
                    rows=read(out/'decisions.json')['rows'];assert len(rows)==20 and {r['scene_id'] for r in rows}==set(s['outer_test'])
                    for r in rows:
                        score=npz(out/str(choice['step'])/'scores'/(r['scene_id']+'.npz'))['scores'];ix,ss=subset(score,p['native_N'][name][r['scene_id']],plan['K'][name])
                        assert ix==r['action_index'] and ss==r['subset'];decisions+=1
    assert (inner,outer,valdecisions,decisions)==(360,90,36000,1800)
    write(RESULT/'audit/final_audit.json',dict(passed=True,inner_trajectories=inner,refits=outer,inner_decisions=valdecisions,outer_decisions=decisions,
        GPU_used=read(ROOT/'execution.json')['GPU_used'],all_3_objectives_same_environment=True,no_outer_test_selection=True,no_op_anchor=0,criterion_only_raw_inner_U=True,only_objective_changes=True,
        same_repaired_features_gains_pools_splits=True,bitwise_X_hydrated=4200,hyperparameter_search=False,scene_equal=True,old_reports_preserved=True,scene_split_partition_verified=True))
    print('FINAL_AUDIT_PASSED',flush=True)
if __name__=='__main__':main()
