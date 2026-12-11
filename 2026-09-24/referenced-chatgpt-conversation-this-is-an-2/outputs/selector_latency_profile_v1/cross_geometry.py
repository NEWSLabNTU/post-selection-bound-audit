"""Cross saved old/fixed geometry with old/refitted scorers; no new training.

This is a post-result development diagnostic. Old geometry is deliberately
invalid as physical forecasting; crossing it does not rehabilitate v1.
"""
import argparse
import os
import sys
from pathlib import Path

sys.dont_write_bytecode=True
_script_dir=Path(__file__).resolve().parent
sys.path[:]=[p for p in sys.path if Path(p or '.').resolve()!=_script_dir]
sys.path.insert(0,str(_script_dir.parent))

os.environ['OMP_NUM_THREADS']='4'
os.environ['MKL_NUM_THREADS']='4'
os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--new',default='/root/autodl-tmp/skill_future_selector_workspace_v1_1')
    p.add_argument('--old',default='/root/autodl-tmp/skill_future_selector_workspace_v1')
    p.add_argument('--output',default='/root/autodl-tmp/selector_latency_profile_workspace_v1/cross_geometry')
    p.add_argument('--device',default='cuda:0')
    args=p.parse_args()
    import numpy as np
    from skill_future_selector_v1_1.core import require,read,write,sha,load_npz,action,interval
    from skill_future_selector_v1_1.data import verified
    from skill_future_selector_v1_1.workflow import fit_gate
    from skill_future_selector_v1.data import verified as old_verified
    from skill_future_selector_v1.workflow import fit_gate as old_fit_gate
    from skill_future_selector_v1_1.learning import runtime,load_selector,selector_predict
    new=Path(args.new).resolve();old=Path(args.old).resolve();out=Path(args.output).resolve()
    require(not out.exists(),'Diagnostic output already exists; preserve it: '+str(out))
    for source in (old,new):
        require(out!=source and source not in out.parents and out not in source.parents,
                'Diagnostic output must stay outside frozen experiment directories')
    nc=verified(new);oc=old_verified(old)
    require(nc['entries']==oc['entries'] and nc['folds']==oc['folds'],'Panels/folds differ')
    require(nc['correction_source']['previous']==str(old),'New correction belongs to a different original root')
    new_actions=fit_gate(new,nc);old_actions=old_fit_gate(old,oc)
    torch,env=runtime(args.device)
    require(env==read(new/'fit_complete.json')['runtime']==read(old/'fit_complete.json')['runtime'],
            'Runtime differs from fitted scorers')
    new_byid={r['scene_id']:r for r in new_actions};old_byid={r['scene_id']:r for r in old_actions}
    entries={e['scene_id']:e for e in nc['entries']}
    require(len(new_byid)==len(old_byid)==100 and set(new_byid)==set(old_byid),'Coverage differs')
    versions={'old':old,'new':new};arms=('cv','skill')
    decisions={sid:dict(scene_id=sid,fold=new_byid[sid]['fold'],arms={}) for sid in sorted(new_byid)}
    source_files={};diagonal_max_error=0.;diagonal_decision_differences=0
    for fold in range(5):
        ids=[sid for sid in sorted(new_byid) if new_byid[sid]['fold']==fold]
        for arm in arms:
            models={v:load_selector(root/'folds'/str(fold)/(arm+'.pt'),args.device)
                    for v,root in versions.items()}
            for sid in ids:
                features={v:load_npz(root/'folds'/str(fold)/'features'/arm/(sid+'.npz'))['X']
                          for v,root in versions.items()}
                for v,root in versions.items():
                    fp=root/'folds'/str(fold)/'features'/arm/(sid+'.npz')
                    source_files[str(fp)]=sha(fp)
                    require(features[v].shape==(18*(entries[sid]['N']-18),184),'Feature shape differs')
                record={}
                for model_version,bundle in models.items():
                    for feature_version,x in features.items():
                        scores=selector_predict(bundle,x)
                        ix,subset=action(scores,entries[sid]['N'])
                        key=model_version+'_model__'+feature_version+'_features'
                        record[key]=dict(action_index=ix,subset=list(subset),
                            predicted_gain_m=0. if ix is None else float(scores.max()))
                        if model_version==feature_version:
                            ref_root=versions[model_version]
                            ref=load_npz(ref_root/'folds'/str(fold)/'heldout_scores'/arm/(sid+'.npz'))['predicted_gain']
                            diagonal_max_error=max(diagonal_max_error,float(np.max(np.abs(scores-ref))))
                            diagonal_decision_differences+=int(ix!=(old_byid if model_version=='old' else new_byid)[sid]['arms'][arm]['action_index'])
                decisions[sid]['arms'][arm]=record
        print('Cross geometry fold %d/5 complete; no held-out gain read'%(fold+1),flush=True)
    require(diagonal_max_error<=1e-6 and diagonal_decision_differences==0,
            'Original/fixed diagonal score/action reproduction failed')
    out.mkdir(parents=True)
    write(out/'decisions.json',list(decisions.values()))
    # Only now score fixed, persisted decisions using unchanged held-out outcomes.
    keys=('old_model__old_features','old_model__new_features','new_model__old_features','new_model__new_features')
    values={arm:{key:[] for key in keys} for arm in arms};rows=[]
    for sid,row in decisions.items():
        require(sha(old/'prepared'/sid/'gains.npz')==sha(new/'prepared'/sid/'gains.npz'),'Outcomes differ')
        gains=load_npz(new/'prepared'/sid/'gains.npz');d=gains['D'].ravel();j=float(gains['J0'])
        result=dict(scene_id=sid,fold=row['fold'],baseline_ADE=j,arms={})
        for arm in arms:
            result['arms'][arm]={}
            for key in keys:
                ix=row['arms'][arm][key]['action_index'];u=0. if ix is None else float(d[ix])
                values[arm][key].append(u);result['arms'][arm][key]=u
        rows.append(result)
    draws=load_npz(new/'tables/bootstrap_plan.npz')['draws']
    require(np.array_equal(draws,load_npz(old/'tables/bootstrap_plan.npz')['draws']),'Bootstrap plans differ')
    summary=dict(old_signature=oc['signature'],new_signature=nc['signature'],runtime=env,
        source_files_sha256=source_files,diagonal_score_max_error_m=diagonal_max_error,
        diagonal_action_differences=diagonal_decision_differences,scenes=100,arms={},
        scope='Post-result explanatory crossing on observed Val100; no retraining. Old geometry is invalid and not a recommended method.',
        interpretation='Input changes and refitting (including fitted normalization) can interact. Path-specific differences add to the total, but are not unique causal contributions or evidence that erroneous geometry is useful in deployment.')
    for arm,data in values.items():
        a={key:np.asarray(v) for key,v in data.items()}
        summary['arms'][arm]=dict(cells={key:interval(v,draws) for key,v in a.items()},contrasts={
            'fix_input_with_old_scorer':interval(a[keys[1]]-a[keys[0]],draws),
            'refit_with_fixed_input':interval(a[keys[3]]-a[keys[1]],draws),
            'refit_with_old_input':interval(a[keys[2]]-a[keys[0]],draws),
            'fix_input_with_new_scorer':interval(a[keys[3]]-a[keys[2]],draws),
            'total_new_minus_old':interval(a[keys[3]]-a[keys[0]],draws),
            'crossing_interaction':interval(a[keys[3]]-a[keys[1]]-a[keys[2]]+a[keys[0]],draws)})
        print(arm,'four-cell mean U(m):',{key:float(v.mean()) for key,v in a.items()},flush=True)
    write(out/'per_scene.json',rows);write(out/'summary.json',summary)
    print('Diagnostic saved:',out/'summary.json',flush=True)

if __name__=='__main__':main()
