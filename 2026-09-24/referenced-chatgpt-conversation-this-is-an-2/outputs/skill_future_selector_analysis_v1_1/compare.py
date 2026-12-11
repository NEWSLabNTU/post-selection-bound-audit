"""Compare original and corrected pilots without loading GPU models or changing them."""
import csv,hashlib,json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'skill_future_selector_analysis_v1/received/skill_future_selector_workspace_v1'
NEW=HERE/'received/skill_future_selector_workspace_v1_1'
ARMS=('history','cv','skill')

def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def digest(v):return hashlib.sha256(json.dumps(v,sort_keys=True,ensure_ascii=True).encode()).hexdigest()
def arrays(p):
    with np.load(p,allow_pickle=False) as z:return {k:z[k].copy() for k in z.files}
def ci(v,draws):
    a=np.asarray(v,dtype=float)
    return dict(mean=float(a.mean()),ci95=np.quantile(a[draws].mean(1),[.025,.975]).tolist(),n=len(a))

oc=read(OLD/'protocol.json');nc=read(NEW/'protocol.json')
patch=read(NEW/'ego_velocity_patch.json');repair=read(NEW/'repair_audit.json')
assert patch['signature']==digest({k:v for k,v in patch.items() if k!='signature'})
assert patch['source_protocol_signature']==oc['signature']
assert patch['source_protocol_sha256']==sha(OLD/'protocol.json')
assert patch['source_prepared_sha256']==sha(OLD/'prepared.json')
assert nc['correction_source']['patch_sha256']==sha(NEW/'ego_velocity_patch.json')
assert oc['entries']==nc['entries']==patch['source_entries'] and oc['folds']==nc['folds']
assert {k:v for k,v in oc['protocol'].items() if k!='version'}=={
    k:v for k,v in nc['protocol'].items() if k not in ('version','implementation_revision')}
for name in ('vae_sha256','z_stats_sha256','checkpoint_sha256'):
    assert oc[name]==nc[name]
assert read(OLD/'fit_complete.json')['runtime']==read(NEW/'fit_complete.json')['runtime']
old_actions=read(OLD/'selected_actions.json');new_actions=read(NEW/'selected_actions.json')
assert [a['scene_id'] for a in old_actions]==[a['scene_id'] for a in new_actions]
draws=arrays(NEW/'tables/bootstrap_plan.npz')['draws']
assert np.array_equal(draws,arrays(OLD/'tables/bootstrap_plan.npz')['draws'])
old_summary=read(OLD/'tables/summary.json');new_summary=read(NEW/'tables/summary.json')
rows=[];ego_path_changes=[];max_motion_error=0.;changed_ego=0
for oa,na in zip(old_actions,new_actions):
    sid=oa['scene_id'];of=OLD/'prepared'/sid;nf=NEW/'prepared'/sid
    assert oa['fold']==na['fold'] and oa['group']==na['group']
    old=arrays(of/'inputs.npz');new=arrays(nf/'inputs.npz')
    assert set(old)==set(new)
    for key in old:
        assert old[key].shape==new[key].shape and old[key].dtype==new[key].dtype
        if key=='ego_present':assert old[key][:3].tobytes()==new[key][:3].tobytes()
        else:assert old[key].tobytes()==new[key].tobytes(),(sid,key)
    for name in ('targets.npz','gains.npz'):
        assert sha(of/name)==sha(nf/name),(sid,name)
    changed_ego+=int(not np.array_equal(old['ego_present'],new['ego_present']))
    ego_path_changes.append(float(3*np.linalg.norm(new['ego_present'][3:5]-old['ego_present'][3:5])))
    fold=str(oa['fold'])
    op=arrays(OLD/'folds'/fold/'heldout_motion'/(sid+'.npz'))['predicted']
    npred=arrays(NEW/'folds'/fold/'heldout_motion'/(sid+'.npz'))['predicted']
    max_motion_error=max(max_motion_error,float(np.max(np.abs(op-npred))))
    g=arrays(nf/'gains.npz');d=g['D'].ravel();j=float(g['J0'])
    row=dict(scene_id=sid,fold=oa['fold'],baseline_ADE=j,ego_cv_3s_path_change_m=ego_path_changes[-1])
    for arm in ARMS:
        oi=oa['arms'][arm]['action_index'];ni=na['arms'][arm]['action_index']
        ou=0. if oi is None else float(d[oi]);nu=0. if ni is None else float(d[ni])
        row[arm+'_old_U']=ou;row[arm+'_new_U']=nu;row[arm+'_delta_U']=nu-ou
        row[arm+'_old_index']=oi;row[arm+'_new_index']=ni
        row[arm+'_changed']=oi!=ni
        row[arm+'_new_predicted_gain']=na['arms'][arm]['predicted_gain_m']
        if arm=='history':
            oscores=arrays(OLD/'folds'/fold/'heldout_scores'/arm/(sid+'.npz'))
            nscores=arrays(NEW/'folds'/fold/'heldout_scores'/arm/(sid+'.npz'))
            assert oscores['predicted_gain'].tobytes()==nscores['predicted_gain'].tobytes()
    rows.append(row)
assert max_motion_error==0
result=dict(scenes=100,protocol_other_than_revision_unchanged=True,panel_folds_bootstrap_unchanged=True,
    all_non_ego_velocity_input_arrays_byte_equal=True,all_target_and_gain_files_byte_equal=True,
    frozen_model_vae_z_identical_provenance=True,runtime_unchanged=True,
    motion_predictions_max_error_m=max_motion_error,changed_ego_velocity_scenes=changed_ego,
    ego_cv_3s_path_change_m=dict(median=float(np.median(ego_path_changes)),maximum=max(ego_path_changes)),arms={})
for arm in ARMS:
    delta=np.array([r[arm+'_delta_U'] for r in rows]);changed=np.array([r[arm+'_changed'] for r in rows])
    better=int((delta>1e-5).sum());worse=int((delta< -1e-5).sum())
    result['arms'][arm]=dict(
        old_U=old_summary['arms'][arm]['U_m'],new_U=new_summary['arms'][arm]['U_m'],
        new_minus_old_U=ci(delta,draws),changed_actions=int(changed.sum()),
        new_action_better=better,new_action_worse=worse,equal_gain=int((abs(delta)<=1e-5).sum()),
        old_relative_mean_ADE_improvement=old_summary['arms'][arm]['ratio_of_mean_ADE_improvement'],
        new_relative_mean_ADE_improvement=new_summary['arms'][arm]['ratio_of_mean_ADE_improvement'],
        fold_new_minus_old_mean_U={str(k):float(delta[[r['fold']==k for r in rows]].mean()) for k in range(5)},
        largest_declines=[{k:r[k] for k in ('scene_id','fold','baseline_ADE',arm+'_old_U',arm+'_new_U',arm+'_delta_U')}
            for r in sorted(rows,key=lambda x:x[arm+'_delta_U'])[:5]])
result['scope']='Same observed panel and same fitted protocol; conditional descriptive paired comparisons, not a fresh confirmation. A coordinate repair can alter learned scores/decisions without guaranteeing higher downstream gain.'
with (HERE/'v1_vs_v1_1_per_scene.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(HERE/'comparison.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k!='arms'},indent=2))
for arm,a in result['arms'].items():
    print(arm,json.dumps({k:v for k,v in a.items() if k!='largest_declines'},indent=2))
