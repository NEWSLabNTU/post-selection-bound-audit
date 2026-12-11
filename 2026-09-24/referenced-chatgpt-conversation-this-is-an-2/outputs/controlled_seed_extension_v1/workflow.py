import csv
import itertools
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from .common import checked,code_hashes,load,require,save,sha,signed,fresh_output
from .protocol import SEED,OLD_IDS,NEW_ID,IDS,build_contract,verify_plan,verify_prepared
from ._engine.common import load_pool,write_csv
from .result_checks import load_manifest,load_result
from .statistics import top_actions,scene_metrics,direction_summary,cluster_mean


def previous_cache(root,panel,pools):
    root=Path(root)
    manifests={mid:load_manifest(root/'runs',mid,panel)[0] for mid in OLD_IDS}
    records={}
    for mid in OLD_IDS:
        name='runs/'+mid+'/run_manifest.json'
        records[name]=sha(root/name)
    for e in panel['entries']:
        _,meta=load_pool(Path(pools)/(e['scene_id']+'.npz'))
        for mid in OLD_IDS:
            _,_,record=load_result(root/'runs',mid,e,meta,panel,manifests[mid])
            require(record['result_source']=='fresh_exact_r1','Old seed result was not fresh exact r1')
            for filename in ('result.json','gains.npz'):
                name='runs/'+mid+'/'+e['scene_id']+'/'+filename
                records[name]=sha(root/name)
    return records


def prepare(a):
    from controlled_seed_diagnostics_v1.__main__ import verify_binding
    from controlled_seed_training_v1_1.protocol import verify_prepared as parent_data
    b,parent,gate,panel=verify_binding(a.previous_diagnostics)
    c,d,_=parent_data(b['training'])
    require(len(panel['entries'])==len({e['group'] for e in panel['entries']})==100,'Wrong panel size/group count')
    old_summary=load(Path(a.previous_diagnostics)/'tables/summary.json')
    require(old_summary['status']=='complete' and old_summary['models']==OLD_IDS
            and old_summary['training_contract_signature']==parent['signature'], 'Original seed pair summary differs')
    records=previous_cache(a.previous_diagnostics,panel,b['pools'])
    for filename in ('binding.json','models.json','tables/summary.json','tables/bootstrap_plan.json'):
        records[filename]=sha(Path(a.previous_diagnostics)/filename)
    out=fresh_output(a.workspace,[Path(a.previous_diagnostics),Path(b['training']),Path(b['pools']),
                                  Path(c['native']['project'])])
    plan=signed(dict(protocol='prespecified_third_seed_observed_panel_extension_v1',workspace=str(out),
        previous_diagnostics=str(Path(a.previous_diagnostics).resolve()),parent_training=b['training'],
        previous_diagnostic_binding_signature=b['signature'],previous_binding_sha256=sha(Path(a.previous_diagnostics)/'binding.json'),
        parent_training_contract_signature=parent['signature'],previous_result_files=records,
        panel=b['panel'],pools=b['pools'],panel_signature=panel['signature'],runtime=gate['runtime'],device=gate['runtime']['device'],
        seed=SEED,old_models=OLD_IDS,new_model=NEW_ID,total_models=IDS,code_sha256=code_hashes(),
        all_directions=[s+'->'+t for s,t in itertools.permutations(IDS,2)],
        new_directions=[s+'->'+t for s,t in itertools.permutations(IDS,2) if NEW_ID in (s,t)],
        primary_estimands=['top5_gain_m','top5_excess_over_uniform_m'],
        required_parallel_reporting=['top5_gain_over_J0','top5_excess_over_uniform_over_J0','spearman'],
        top_percent=5,top5_abstention=False,decision_epsilon_m=1e-5,scene_weight='equal',
        bootstrap_repetitions=2000,bootstrap_seed=panel['selection_seed'],
        interpretation='Adds one fixed training seed after observing the original pair. Same observed panel; supplementary replication across training instances, not new independent confirmation.',
        selection='All six directions reported; no best-seed/pair selection, no epoch/hyperparameter tuning, no r2.'))
    save(out/'plan.json',plan)
    training=out/'training'
    training.mkdir()
    save(training/'data_manifest.json',d)
    extension=dict(plan_signature=plan['signature'],parent_contract_signature=c['signature'],
        reference_seed=20261003,reference_initial_predictor_sha256=gate['initial_predictor_sha256_by_seed']['20261003'])
    save(training/'training_contract.json',build_contract(c,training,extension))
    (out/'logs').mkdir()
    print('Original two training runs and 200 matrices verified; retained without retraining/reinference.',flush=True)
    print('Third seed frozen: 20261005 | 888 train / 307 dev | 70 epochs / 3920 updates',flush=True)
    print('New exact r1: 100 scenes / 33624 swaps; report all six directions, four newly computed.',flush=True)
    print('Prepared:',out,flush=True)


def completion(root):
    root=Path(root)
    plan,parent,parent_gate,panel=verify_plan(root)
    c=checked(load(root/'training/training_contract.json'))
    from .protocol import check_invariants
    check_invariants(parent,c)
    gate=checked(load(root/'training/smoke/gate.json'))
    require(gate['passed'] and gate['contract_signature']==c['signature'] and gate['runtime']==plan['runtime'],
            'Third-seed smoke gate differs')
    folder=root/'training/runs'/('seed_%s'%SEED)
    r=checked(load(folder/'complete.json'))
    final=folder/'final_epoch_070.ckpt'
    require(r['seed']==SEED and r['contract_signature']==c['signature'] and r['completed_epochs']==70
            and r['optimizer_updates']==3920 and r['runtime']==plan['runtime'] and r['VAE_z_unchanged'],
            'Third seed training incomplete or contract/runtime differs')
    require(Path(r['checkpoint']).resolve()==final.resolve() and r['checkpoint_sha256']==sha(final),
            'Third-seed final checkpoint changed')
    require(r['initial_predictor_sha256']==gate['initial_predictor_sha256_by_seed'][str(SEED)],'Third seed initialization changed')
    require(r['checkpoint_selection']=='final_epoch_070; no development/confirmation selection','Checkpoint selection changed')
    rt=r['native_checkpoint_roundtrip']
    require(rt['exact_state_tensors_equal'] and rt['maximum_prediction_error']<=1e-6
            and rt['absolute_tolerance']==1e-6 and rt['checkpoint_sha256']==sha(final),'Final roundtrip failed')
    return plan,c,gate,panel,r


def model_config(root):
    root=Path(root)
    plan,c,gate,panel,r=completion(root)
    old=checked(load(Path(plan['previous_diagnostics'])/'models.json'))
    spec=dict(id=NEW_ID,kind='skillformer',enabled=True,project_root=c['native']['project'],
        checkpoint=r['checkpoint'],checkpoint_sha256=r['checkpoint_sha256'],vae_weights=c['native']['vae'],
        z_stats=c['native']['z_stats'],source_sha256=c['native']['code_sha256'],training_contract_signature=c['signature'])
    result=signed(dict(protocol=plan['protocol'],plan_signature=plan['signature'],models=old['models']+[spec]))
    path=root/'models.json'
    if path.exists(): require(checked(load(path))==result,'Registered model configuration changed')
    else:save(path,result)
    return plan,c,gate,panel,r,result


def infer(a):
    from .locking import lock
    root=Path(a.workspace)
    with lock(root/'inference.lock'):
        plan,c,gate,panel,r,models=model_config(root)
        from .runtime import environment
        _,runtime=environment(c,plan['device'])
        require(runtime==plan['runtime'],'Third-seed inference GPU/runtime differs')
        from ._engine import inference
        inference.infer(SimpleNamespace(config=str(root/'models.json'),model=NEW_ID,panel=plan['panel'],
            pools=plan['pools'],device=plan['device'],output=str(root/'diagnostics/runs')))


def result_roots(root,plan):
    return {mid:Path(plan['previous_diagnostics'])/'runs' for mid in OLD_IDS}|{NEW_ID:Path(root)/'diagnostics/runs'}


def verify_new_manifest(root,plan,panel,models):
    from ._engine.inference import code_hashes as native_hashes
    from ._engine import inference
    manifest,_=load_manifest(Path(root)/'diagnostics/runs',NEW_ID,panel)
    spec=models['models'][-1]
    require(manifest['model']==spec and manifest['checkpoint_sha256']==spec['checkpoint_sha256'], 'New inference model identity differs')
    require(manifest['code_sha256']==native_hashes(spec['project_root'],True)
            and manifest['vae_sha256']==sha(spec['vae_weights']) and manifest['z_stats_sha256']==sha(spec['z_stats']),
            'Native inference assets differ')
    require(manifest['harness_sha256']=={p.name:sha(p) for p in sorted(Path(inference.__file__).parent.glob('*.py'))},
            'Exact r1 inference implementation changed')
    require(manifest['device']==plan['device'] and manifest['runtime_gpu']==plan['runtime']['GPU']
            and manifest['torch_version']==plan['runtime']['torch'] and manifest['numpy_version']==plan['runtime']['numpy'],
            'Inference runtime changed')
    cfg=manifest['adapter']['config']
    require(cfg['USE_HISTORY'] is False and cfg['NUM_HEADS']==2 and cfg['use_z_norm'] is True,'Native config semantics changed')
    return manifest


def summarize(a):
    root=Path(a.workspace)
    plan,c,gate,panel,r,models=model_config(root)
    require(not (root/'tables').exists(),'Existing summary retained; do not overwrite it')
    roots=result_roots(root,plan)
    ms={mid:load_manifest(roots[mid],mid,panel)[0] for mid in OLD_IDS}
    ms[NEW_ID]=verify_new_manifest(root,plan,panel,models)
    bootstrap=load(Path(plan['previous_diagnostics'])/'tables/bootstrap_plan.json')
    groups=sorted(e['group'] for e in panel['entries'])
    draws=np.asarray(bootstrap['draws'],dtype=int)
    require(bootstrap['groups']==groups and draws.shape==(2000,100)
            and np.array_equal(draws,np.random.default_rng(panel['selection_seed']).integers(0,100,size=(2000,100))),
            'Original paired bootstrap plan differs')
    rows=[];selected_rows=[];sensitivity=[];inputs=[]
    for e in panel['entries']:
        _,meta=load_pool(Path(plan['pools'])/(e['scene_id']+'.npz'))
        cache={mid:load_result(roots[mid],mid,e,meta,panel,ms[mid]) for mid in IDS}
        require(all(v[2]['result_source']=='fresh_exact_r1' for v in cache.values()),'Unexpected result cache')
        inputs.append(dict(scene_id=e['scene_id'],results={mid:v[2] for mid,v in cache.items()}))
        for mid in IDS:
            D,baseline,_=cache[mid];g=max(0.,float(D.max()))
            sensitivity.append(dict(scene_id=e['scene_id'],group=e['group'],model=mid,baseline_ADE_m=baseline,
                G1_m=g,G1_over_J0=g/baseline if baseline>1e-5 else None,uniform_gain_m=float(D.mean()),swaps=int(D.size)))
        for source,target in itertools.permutations(IDS,2):
            A,ja,_=cache[source];B,jb,_=cache[target]
            chosen,detail=top_actions(A)
            rows.append(dict(scene_id=e['scene_id'],group=e['group'],source=source,target=target,N=e['N'],K=e['K'],
                swaps=int(A.size),**detail,**scene_metrics(A,B,ja,jb,chosen,1e-5)))
            for order,index in enumerate(chosen,1):
                o,i=map(int,np.unravel_index(int(index),A.shape))
                selected_rows.append(dict(scene_id=e['scene_id'],group=e['group'],source=source,target=target,
                    source_order_in_top_set=order,out_token=meta['agent_tokens'][o],in_token=meta['agent_tokens'][e['K']+i],
                    out_rank=o+1,in_rank=e['K']+i+1,source_gain_m=float(A[o,i]),target_gain_m=float(B[o,i])))
    directions={s+'->'+t:direction_summary([x for x in rows if x['source']==s and x['target']==t],groups,draws)
                for s,t in itertools.permutations(IDS,2)}
    # Verify that the two previously reported directions were not changed by this extension.
    prior=load(Path(plan['previous_diagnostics'])/'tables/summary.json')
    for direction,content in prior['directions'].items():
        require_close(directions[direction],content)
    self_stats={mid:{key:cluster_mean([x for x in sensitivity if x['model']==mid],key,groups,draws)
        for key in ('baseline_ADE_m','G1_m','G1_over_J0','uniform_gain_m')} for mid in IDS}
    result=dict(status='complete',protocol=plan['protocol'],plan_signature=plan['signature'],models=IDS,
        scenes=100,recording_groups=100,full_r1_swaps_per_model=33624,new_swaps_computed=33624,
        reused_old_verified_swaps=67248,total_unique_swaps=100872,directions=directions,
        model_sensitivity=self_stats,seed05_training_final_dev=r['final_dev'],
        primary_estimands=plan['primary_estimands'],required_parallel_reporting=plan['required_parallel_reporting'],
        interpretation=plan['interpretation'],limitations=[
            'All six directions share models/scenes; they are not six independent replications.',
            'Three fixed seeds and a shared frozen VAE do not establish general cross-model transfer.',
            'Top-5% is oracle-ranked using future truth, not a deployable selector.',
            'All 100 scene outcomes have already been observed; supplemental exploration only.',
            'Report absolute U and E and per-scene normalized U/J0 and E/J0 together.',
            'Unadjusted descriptive recording bootstrap intervals; no best-pair selection.',
            'A positive average can coexist with harmful individual scenes; no causal attribution to old training failures.'])
    table=[]
    for direction,content in directions.items():
        for key,value in content['measures'].items():
            ci=value['descriptive_recording_bootstrap_ci95']
            table.append(dict(direction=direction,measure=key,mean=value['mean'],ci95_low=ci[0] if ci else None,
                              ci95_high=ci[1] if ci else None,valid_scenes=value['valid_scenes']))
    out=root/'tables.partial'
    save(out/'summary.json',result)
    save(out/'input_audit.json',dict(plan_sha256=sha(root/'plan.json'),scene_records=inputs))
    save(out/'bootstrap_plan.json',bootstrap)
    write_csv(out/'transfer_per_scene.csv',rows)
    write_csv(out/'selected_top5_actions.csv',selected_rows)
    write_csv(out/'sensitivity_per_scene.csv',sensitivity)
    write_csv(out/'transfer_summary.csv',table)
    save(out/'completion.json',signed(dict(plan_signature=plan['signature'],
        file_sha256={p.name:sha(p) for p in sorted(out.iterdir()) if p.is_file() and p.name!='completion.json'})))
    out.rename(root/'tables')
    out=root/'tables'
    print('Verified 100 scenes / 3 fixed seeds / all six directions. Original pair unchanged.',flush=True)
    for direction in plan['all_directions']:
        for key in ('top5_gain_m','top5_excess_over_uniform_m','top5_gain_over_J0','top5_excess_over_uniform_over_J0'):
            print(direction,key,directions[direction]['measures'][key],flush=True)
    print('Summary:',out/'summary.json',flush=True)


def require_close(a,b):
    if isinstance(a,dict):
        require(set(a)==set(b),'Previous summary field inventory differs')
        for key in a:require_close(a[key],b[key])
    elif isinstance(a,list):
        require(len(a)==len(b),'Previous summary list length differs')
        for x,y in zip(a,b):require_close(x,y)
    elif isinstance(a,(int,float)) and not isinstance(a,bool):
        require(np.isclose(a,b,atol=1e-12,rtol=1e-12),'Previous numerical result changed')
    else:require(a==b,'Previous summary changed')


def status(a):
    root=Path(a.workspace)
    plan,parent,gate,panel=verify_plan(root)
    run=root/'training/runs'/('seed_%s'%SEED)
    if (run/'complete.json').exists():
        completion(root)
        print('seed20261005 verified training complete: 70/70 epochs | 3920/3920 updates',flush=True)
    elif (run/'history.json').exists():
        h=checked(load(run/'history.json'))
        print('seed20261005 last completed epoch: %s/70'%len(h['epochs']),flush=True)
    else:print('Third-seed training not yet completed an epoch.',flush=True)
    path=root/'diagnostics/runs'/NEW_ID/'run_manifest.json'
    if path.exists():
        _,_,_,_,_,models=model_config(root)
        m=verify_new_manifest(root,plan,panel,models)
        count=swaps=0
        for e in panel['entries']:
            folder=root/'diagnostics/runs'/NEW_ID/e['scene_id']
            if not (folder/'result.json').exists():continue
            _,meta=load_pool(Path(plan['pools'])/(e['scene_id']+'.npz'))
            D,_,_=load_result(root/'diagnostics/runs',NEW_ID,e,meta,panel,m)
            count+=1;swaps+=D.size
        print('seed20261005 verified diagnostic complete: %s/100 scenes | %s/33624 swaps'%(count,swaps),flush=True)
    else:print('Third-seed diagnostic inference not started.',flush=True)
    if (root/'tables/summary.json').exists():
        summary=load(root/'tables/summary.json')
        record=checked(load(root/'tables/completion.json'))
        require(summary['status']=='complete' and summary['plan_signature']==plan['signature']
                and record['plan_signature']==plan['signature'],'Summary incomplete or plan differs')
        for name,fingerprint in record['file_sha256'].items():
            require(sha(root/'tables'/name)==fingerprint,'Published summary file changed: '+name)
        print('Six-direction summary complete:',root/'tables/summary.json',flush=True)
    print('Status reports saved completion, not worker process liveness.',flush=True)
