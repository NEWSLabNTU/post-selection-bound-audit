"""Independent read-only review of numeric NPZ motion artifacts; no source imports/checkpoints."""
import json
from pathlib import Path
import numpy as np

OUT = Path(__file__).resolve().parent
ROOT = OUT / 'received' / 'skill_future_selector_workspace_v1'

def read_json(p):
    return json.loads(p.read_text(encoding='utf-8'))

def npz(p):
    with np.load(p, allow_pickle=False) as z:
        return {k: z[k].copy() for k in z.files}

def rot(x, a):
    c, s = np.cos(a), np.sin(a)
    return np.asarray(x) @ np.array([[c, s], [-s, c]])

def scalar(x):
    return float(x)

def safe_max(x):
    return float(np.max(x)) if np.size(x) else 0.0

def stats(v):
    a = np.asarray(v, dtype=float)
    if not a.size:
        return None
    return {'n': len(a), 'mean': scalar(a.mean()), 'median': scalar(np.median(a)),
            'p90': scalar(np.quantile(a,.9)), 'min': scalar(a.min()), 'max': scalar(a.max())}

selection = read_json(ROOT/'selected_actions.json')
original = {x['scene_id']: x for x in read_json(ROOT/'tables/motion_per_scene.json')}
per_scene = []
all_metrics = {k: {'vehicle_cv': [], 'vehicle_skill': [], 'point_cv': [], 'point_skill': []}
               for k in ('visible_current_vehicle','complete_current_vehicle')}
coverage = dict(candidate_vehicles=0,current_available_vehicles=0,visible_current_vehicles=0,
                complete_current_vehicles=0,visible_current_vehicle_points=0,
                total_current_vehicle_future_slots=0,candidate_count=0,noneligible_count=0)
check = dict(local_to_world_visible_max_abs_m=0.0,world_to_local_visible_max_abs_m=0.0,
             euclidean_error_invariance_max_abs_m=0.0,motion_inputs_recompute_max_abs=0.0,
             eligible_flag_mismatch_count=0,complete_flag_mismatch_count=0,
             noneligible_skill_cv_max_abs_m=0.0,original_visible_ade_max_abs_m=0.0,
             missing_future_local_nonzero_count=0,max_future_time_deviation_s=0.0,
             current_heading_last_history_heading_max_wrapped_abs=0.0)
speed_records = []
ego_velocity_rows=[]
heading_jump_rows=[]
for item in selection:
    sid = item['scene_id']
    inp = npz(ROOT/'prepared'/sid/'inputs.npz')
    tgt = npz(ROOT/'prepared'/sid/'targets.npz')
    pred = npz(ROOT/'folds'/str(item['fold'])/'heldout_motion'/(sid+'.npz'))['predicted']
    p = inp['present']; eligible = inp['skill_eligible']; vis = tgt['visible']
    assert pred.shape == tgt['future_world'].shape == tgt['future_local'].shape
    assert np.isfinite(pred).all() and np.isfinite(p).all()
    cv = p[:,None,:2] + p[:,None,3:5] * (np.arange(1,31)/10)[None,:,None]
    eligible_expected = (p[:,5] == 1) & (p[:,6] == 1)
    complete_expected = vis.all(1) & eligible
    check['eligible_flag_mismatch_count'] += int(np.sum(eligible_expected != eligible))
    check['complete_flag_mismatch_count'] += int(np.sum(complete_expected != tgt['complete_vehicle']))
    local_from_world = np.stack([rot(y-pp[:2],np.pi/2-pp[2]) for y,pp in zip(tgt['future_world'],p)])
    restored = np.stack([rot(y,pp[2]-np.pi/2)+pp[:2] for y,pp in zip(tgt['future_local'],p)])
    pred_local = np.stack([rot(y-pp[:2],np.pi/2-pp[2]) for y,pp in zip(pred,p)])
    check['world_to_local_visible_max_abs_m'] = max(check['world_to_local_visible_max_abs_m'],safe_max(abs(local_from_world-tgt['future_local'])[vis]))
    check['local_to_world_visible_max_abs_m'] = max(check['local_to_world_visible_max_abs_m'],safe_max(abs(restored-tgt['future_world'])[vis]))
    err_cv = np.linalg.norm(cv-tgt['future_world'],axis=-1)
    err_skill = np.linalg.norm(pred-tgt['future_world'],axis=-1)
    err_local = np.linalg.norm(pred_local-tgt['future_local'],axis=-1)
    check['euclidean_error_invariance_max_abs_m'] = max(check['euclidean_error_invariance_max_abs_m'],safe_max(abs(err_skill-err_local)[vis]))
    check['noneligible_skill_cv_max_abs_m'] = max(check['noneligible_skill_cv_max_abs_m'],safe_max(abs(pred-cv)[~eligible]))
    check['missing_future_local_nonzero_count'] += int(np.count_nonzero(tgt['future_local'][~vis]))
    check['max_future_time_deviation_s'] = max(check['max_future_time_deviation_s'],safe_max(abs(tgt['future_times']-np.arange(1,31)/10)))
    ego_hist_vel=(inp['ego'][-1,:2]-inp['ego'][-2,:2])/(inp['history_times'][-1]-inp['history_times'][-2])
    ego_saved_vel=inp['ego_present'][3:5]
    eh=float(np.linalg.norm(ego_hist_vel)); es=float(np.linalg.norm(ego_saved_vel))
    cos=float(np.dot(ego_hist_vel,ego_saved_vel)/(eh*es)) if eh>.01 and es>.01 else None
    ego_velocity_rows.append({'scene_id':sid,'saved_ego_velocity_xy_mps':ego_saved_vel.tolist(),
         'history_last_step_velocity_xy_mps':ego_hist_vel.tolist(),
         'history_last_longitudinal_velocity_mps':float(inp['ego'][-1,3]),
         'history_speed_mps':eh,'saved_speed_mps':es,'vector_difference_mps':float(np.linalg.norm(ego_saved_vel-ego_hist_vel)),
         'direction_difference_deg':float(np.rad2deg(np.arccos(np.clip(cos,-1,1)))) if cos is not None else None})
    recomputed = []
    for a, pp in zip(inp['pool'], p):
        types = a[:,5:8]
        v = np.all((types==0)|(types==1),axis=1)&(types.sum(1)==1)
        q=np.zeros((20,7),dtype=np.float32)
        q[v,:2]=rot(a[v,:2]-pp[:2],np.pi/2-pp[2])/20
        h=a[v,2]-pp[2]; q[v,2]=np.sin(h); q[v,3]=np.cos(h); q[v,4]=a[v,3]/20
        q[:,5]=inp['history_times']/2; q[:,6]=v
        context=np.r_[pp[:2]/20,pp[3:5]/20,np.sin(pp[2]),np.cos(pp[2])]
        recomputed.append(np.r_[q.ravel(),context])
        if pp[5] == 1:
            dh=np.arctan2(np.sin(a[v,2][-1]-pp[2]),np.cos(a[v,2][-1]-pp[2]))
            check['current_heading_last_history_heading_max_wrapped_abs'] = max(check['current_heading_last_history_heading_max_wrapped_abs'],abs(float(dh)))
            heading_jump_rows.append({'abs_wrapped_rad':abs(float(dh)),'speed_mps':float(np.linalg.norm(pp[3:5]))})
    check['motion_inputs_recompute_max_abs'] = max(check['motion_inputs_recompute_max_abs'],safe_max(abs(np.asarray(recomputed,dtype=np.float32)-inp['motion'])))
    coverage['candidate_count']+=len(p); coverage['candidate_vehicles']+=int((p[:,6]==1).sum())
    coverage['current_available_vehicles']+=int(eligible.sum());coverage['noneligible_count']+=int((~eligible).sum())
    coverage['visible_current_vehicles']+=int((eligible&vis.any(1)).sum())
    coverage['complete_current_vehicles']+=int(complete_expected.sum())
    coverage['visible_current_vehicle_points']+=int((eligible[:,None]&vis).sum())
    coverage['total_current_vehicle_future_slots']+=int(eligible.sum())*30
    row={'scene_id':sid,'fold':item['fold'],'current_available_vehicles':int(eligible.sum()),
         'visible_current_vehicles':int((eligible&vis.any(1)).sum()),'complete_current_vehicles':int(complete_expected.sum()),
         'visible_current_vehicle_points':int((eligible[:,None]&vis).sum()),
         'VAE_reconstruction_ADE_complete':original[sid].get('VAE_reconstruction_ADE')}
    for label, mask in [('visible_current_vehicle',eligible[:,None]&vis),
                        ('complete_current_vehicle',np.broadcast_to(complete_expected[:,None],vis.shape))]:
        vehicles=mask.any(1);npoints=mask.sum(1)[vehicles]
        if not vehicles.any():
            row[label]=None;continue
        veh_cv=(err_cv*mask).sum(1)[vehicles]/npoints
        veh_skill=(err_skill*mask).sum(1)[vehicles]/npoints
        row[label]={'vehicles':int(vehicles.sum()),'points':int(mask.sum()),
                    'cv_ADE':scalar(veh_cv.mean()),'skill_ADE':scalar(veh_skill.mean()),
                    'cv_minus_skill_ADE':scalar((veh_cv-veh_skill).mean()),
                    'cv_FDE_last_visible':scalar(err_cv[np.flatnonzero(vehicles),30-1-np.argmax(mask[vehicles,::-1],axis=1)].mean()),
                    'skill_FDE_last_visible':scalar(err_skill[np.flatnonzero(vehicles),30-1-np.argmax(mask[vehicles,::-1],axis=1)].mean())}
        for key,v in [('vehicle_cv',veh_cv),('vehicle_skill',veh_skill),('point_cv',err_cv[mask]),('point_skill',err_skill[mask])]:
            all_metrics[label][key].extend(v.tolist())
        if label=='visible_current_vehicle':
            check['original_visible_ade_max_abs_m']=max(check['original_visible_ade_max_abs_m'],
                abs(row[label]['cv_ADE']-original[sid]['cv_ADE']),abs(row[label]['skill_ADE']-original[sid]['skill_ADE']))
            for vi,vc,vs in zip(np.flatnonzero(vehicles),veh_cv,veh_skill):
                speed_records.append({'scene_id':sid,'speed':float(np.linalg.norm(p[vi,3:5])),
                    'vehicle_cv_ADE':float(vc),'vehicle_skill_ADE':float(vs),'visible_steps':int(mask[vi].sum()),
                    'complete':bool(complete_expected[vi])})
    per_scene.append(row)

aggregates={}
for label,values in all_metrics.items():
    rows=[r[label] for r in per_scene if r[label]]
    aggregates[label]={'scene_equal_weight_cv_ADE':stats([r['cv_ADE'] for r in rows]),
                      'scene_equal_weight_skill_ADE':stats([r['skill_ADE'] for r in rows]),
                      'scene_equal_weight_cv_minus_skill_ADE':stats([r['cv_minus_skill_ADE'] for r in rows]),
                      'skill_better_scenes':sum(r['cv_ADE']>r['skill_ADE'] for r in rows),
                      'cv_better_scenes':sum(r['cv_ADE']<r['skill_ADE'] for r in rows),
                      'vehicle_equal_weight_cv_ADE':stats(values['vehicle_cv']),
                      'vehicle_equal_weight_skill_ADE':stats(values['vehicle_skill']),
                      'point_equal_weight_cv_ADE':stats(values['point_cv']),
                      'point_equal_weight_skill_ADE':stats(values['point_skill']),
                      'fold_scene_mean_ADE':{str(f):{k:scalar(np.mean([r[label][k] for r in per_scene if r['fold']==f and r[label]]))
                                               for k in ('cv_ADE','skill_ADE')} for f in range(5)}}
coverage['scenes_total']=len(per_scene)
coverage['scenes_with_visible_current_vehicle']=sum(r['visible_current_vehicle'] is not None for r in per_scene)
coverage['scenes_with_complete_current_vehicle']=sum(r['complete_current_vehicle'] is not None for r in per_scene)
coverage['scenes_no_motion_eval']=[r['scene_id'] for r in per_scene if r['visible_current_vehicle'] is None]
coverage['complete_fraction_of_current_available_vehicles']=coverage['complete_current_vehicles']/coverage['current_available_vehicles']
coverage['visible_fraction_of_current_available_vehicles']=coverage['visible_current_vehicles']/coverage['current_available_vehicles']
coverage['visible_point_fraction_of_current_vehicle_slots']=coverage['visible_current_vehicle_points']/coverage['total_current_vehicle_future_slots']
speed_subgroups={}
for label,predicate in [('speed_under_0_5_mps',lambda x:x['speed']<.5),
                        ('speed_0_5_to_5_mps',lambda x:.5<=x['speed']<5),
                        ('speed_ge_5_mps',lambda x:x['speed']>=5),
                        ('incomplete_vehicle',lambda x:not x['complete']),
                        ('complete_vehicle',lambda x:x['complete'])]:
    rows=[x for x in speed_records if predicate(x)]
    speed_subgroups[label]={'vehicle_count':len(rows),'cv_ADE':scalar(np.mean([x['vehicle_cv_ADE'] for x in rows])) if rows else None,
                           'skill_ADE':scalar(np.mean([x['vehicle_skill_ADE'] for x in rows])) if rows else None}

result={'review_scope':'Independent arithmetic from numeric NPZ with allow_pickle=False; attached source read as text only; no checkpoint or pickle execution.',
        'coverage':coverage,'coordinate_and_artifact_checks':check,'metrics':aggregates,
        'VAE_reconstruction_reported_complete_scene_mean':stats([r['VAE_reconstruction_ADE_complete'] for r in per_scene if r['VAE_reconstruction_ADE_complete'] is not None]),
        'exploratory_speed_subgroups_vehicle_equal_weight':speed_subgroups,'per_scene':per_scene,
        'ego_velocity_coordinate_bug':{
            'finding':'data.native_tensors rotates ego rear_axle_velocity_2d by pi/2 - global ego heading. nuPlan ego_pose vx/vy are already ego local body coordinates; correct conversion to the experiment ego+y-forward frame is a fixed +pi/2 rotation, giving [-vy,vx].',
            'source_location':'received/skill_future_selector_v1/data.py: ego_present assignment',
            'official_sources':['https://github.com/motional/nuplan-devkit/blob/master/docs/nuplan_schema.md',
                                'https://github.com/motional/nuplan-devkit/blob/master/nuplan/database/nuplan_db/nuplan_scenario_queries.py'],
            'scope_of_effect':'Affects ego extrapolation inside core.future_features and therefore CV/skill selector relative distance/change/time/lateral feature blocks. Candidate CV/skill motion prediction and the motion ADE numbers reviewed here do not use ego_present and are unaffected.',
            'validation_limit':'History finite-difference velocity is an independent approximate direction gate, not the exact current velocity. Exact fix requires native current ev.x/ev.y, or current ego heading to invert the erroneous saved rotation. Do not substitute magnitude/last historical speed as an exact fix.',
            'moving_ego_definition':'Both saved speed and last history finite-difference speed >= 1 m/s',
            'moving_ego_scene_count':sum(x['history_speed_mps']>=1 and x['saved_speed_mps']>=1 for x in ego_velocity_rows),
            'moving_ego_direction_difference_deg':stats([x['direction_difference_deg'] for x in ego_velocity_rows if x['history_speed_mps']>=1 and x['saved_speed_mps']>=1]),
            'moving_ego_more_than_30_deg_mismatch_count':sum(x['direction_difference_deg']>30 for x in ego_velocity_rows if x['history_speed_mps']>=1 and x['saved_speed_mps']>=1),
            'per_scene':ego_velocity_rows},
        'current_vs_last_history_heading_gate':{'available_agent_count':len(heading_jump_rows),
            'greater_than_pi_over_2_count':sum(x['abs_wrapped_rad']>np.pi/2 for x in heading_jump_rows),
            'greater_than_pi_over_2_speed_ge_1_count':sum(x['abs_wrapped_rad']>np.pi/2 and x['speed_mps']>=1 for x in heading_jump_rows),
            'interpretation':'The maximum heading jump is large but heading history/now variability is not alone proof of a coordinate error; inspect moving-agent subset and native track orientation if needed.'},
        'interpretation':[
            'CV and skill motion forecasts are compared on identical visible current available vehicle masks; complete-only recomputation removes unequal visibility exposure.',
            'Candidate future local/world coordinates round trip at float32 numerical precision and candidate motion inputs match source formula; no clear candidate rotation, translation or meter normalization inconsistency found. Separately, ego velocity frame conversion used only by selector future geometry has a confirmed coordinate bug.',
            'VAE reconstruction uses the actual future through its encoder and is reported only for complete vehicles; it is a representation diagnostic, not causal prediction or a guaranteed lower bound on attainable ADE.',
            'A smaller VAE reconstruction error than causal skill error leaves the history-to-latent predictor and training setup as possible bottlenecks, but does not by itself prove which cause dominates.',
            'This experiment tests ego-trained frozen VAE transfer plus one small candidate latent predictor. It does not establish that all skill representations or selectors fail.',
            'Motion ADE alone does not establish downstream action gain; selector features summarize relative future geometry and may retain useful decision information despite larger trajectory error.'
        ],
        'minimum_next_diagnostic':'First add a native ego velocity coordinate gate comparing the correctly transformed current vector with the direction of saved recent ego displacement, without changing original pilot artifacts; rebuild selector future features with exact body-to-ego+y conversion in a separate version if rerunning. For candidate motion diagnosis, use one already-defined outer fold only. On the exact same complete-vehicle masks for train and held-out scenes, export CV ADE, causal predicted-latent decoder ADE, GT-posterior-mean reconstruction ADE, and normalized latent MSE. Measure causal training versus held-out error at the existing 100-update checkpoint. If training is already worse than CV despite small GT reconstruction, inspect predictor fitting/loss; if training is strong and held-out weak, inspect generalization/normalization; if GT reconstruction is poor in the same difficult vehicles, inspect representation transfer. This is a diagnostic, not a new confirmation or threshold/seed search.'}
(OUT/'motion_review.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
print(json.dumps({k:result[k] for k in ('coverage','coordinate_and_artifact_checks','metrics','VAE_reconstruction_reported_complete_scene_mean','exploratory_speed_subgroups_vehicle_equal_weight','current_vs_last_history_heading_gate')},ensure_ascii=False,indent=2))
print(json.dumps({k:v for k,v in result['ego_velocity_coordinate_bug'].items() if k!='per_scene'},ensure_ascii=False,indent=2))
