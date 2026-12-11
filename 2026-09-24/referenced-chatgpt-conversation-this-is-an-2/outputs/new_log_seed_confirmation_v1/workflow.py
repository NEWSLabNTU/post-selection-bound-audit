import copy
import itertools
import shutil
import subprocess
import sys
import tarfile
from datetime import datetime,timezone
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from .common import checked,code_hashes,load,require,save,sha,signed,relative_path
from ._engine.common import load_pool,validate_panel,write_csv
from .result_checks import load_manifest,load_result
from .statistics import top_actions,scene_metrics,direction_summary,cluster_mean
from ._native.data import stage_lock,order_key

IDS=['skillformer_seed_20261003','skillformer_seed_20261004','skillformer_seed_20261005']
SELECTION_SEED=20261004
PROTOCOL='frozen_three_seed_unattempted_val_parents_v1'
MIN_PARENTS=10


def unused_groups(plan,state,training_parents):
    require(state['plan_signature']==plan['signature'] and state['status']=='complete','Original extraction incomplete or bound to another plan')
    attempted={r['group'] for r in state['attempts']}|{r['group'] for r in state['accepted']}
    excluded=set(plan['excluded_recordings'])|attempted|set(training_parents)
    groups=[copy.deepcopy(g) for g in plan['groups'] if g['group'] not in excluded]
    groups.sort(key=lambda g:order_key(SELECTION_SEED,'new-parent',g['group']))
    require(len({g['group'] for g in groups})==len(groups),'Duplicate candidate parents')
    for g in groups:
        require(g['candidates'] and all(c['group']==g['group'] for c in g['candidates']),'Candidate parent mismatch')
    return groups,sorted(excluded),attempted


def export(a):
    # Execute on the old GPU machine: this verifies the original completions and weights.
    from controlled_seed_extension_v1.workflow import model_config,result_roots
    plan,c,gate,panel,record,models=model_config(a.extension)
    roots=result_roots(a.extension,plan)
    out=Path(a.output).resolve()
    require(not out.exists(),'Export destination already exists; preserve it')
    out.mkdir(parents=True)
    payload=out/'payload';payload.mkdir()
    parent_data=checked(load(Path(a.extension)/'training/data_manifest.json'))
    save(payload/'training_data_manifest.json',parent_data)
    save(payload/'training_contract.json',c)
    save(payload/'original_models.json',models)
    save(payload/'original_panel.json',panel)
    specs=[]
    for spec in models['models']:
        require(spec['id'] in IDS and sha(spec['checkpoint'])==spec['checkpoint_sha256'],'Final checkpoint binding differs')
        final=payload/'checkpoints'/(spec['id']+'.ckpt');final.parent.mkdir(exist_ok=True)
        shutil.copyfile(spec['checkpoint'],final)
        require(sha(final)==spec['checkpoint_sha256'],'Checkpoint copy differs')
        specs.append(copy.deepcopy(spec))
    require([s['id'] for s in specs]==IDS,'Unexpected model inventory')
    # Replay inputs are fixed by panel order and N, without looking at gain/loss.
    selected=[panel['entries'][0],panel['entries'][-1]]
    excluded_ids={e['scene_id'] for e in selected}
    selected.append(max((e for e in panel['entries'] if e['scene_id'] not in excluded_ids),key=lambda e:(e['N'],e['scene_id'])))
    ms={mid:load_manifest(roots[mid],mid,panel)[0] for mid in IDS}
    references=[]
    for e in selected:
        pool=Path(plan['pools'])/(e['scene_id']+'.npz');_,meta=load_pool(pool)
        require(sha(pool)==e['pool_sha256'] and sha(pool.with_suffix('.json'))==e['metadata_sha256'],'Replay pool changed')
        for p in (pool,pool.with_suffix('.json')):
            target=payload/'replay_pools'/p.name;target.parent.mkdir(exist_ok=True);shutil.copyfile(p,target)
        references.append(e)
        for mid in IDS:
            D,b,_=load_result(roots[mid],mid,e,meta,panel,ms[mid])
            # Three rank-fixed swaps plus baseline; no oracle-selected replay action.
            indices=sorted({(0,0),(17,D.shape[1]-1),(8,D.shape[1]//2)})
            save(payload/'replay_expected'/mid/(e['scene_id']+'.json'),dict(baseline=b,
                swaps=[dict(out=o,in_column=i,J=b-float(D[o,i])) for o,i in indices]))
    save(payload/'replay_entries.json',references)
    files={p.relative_to(payload).as_posix():sha(p) for p in sorted(payload.rglob('*')) if p.is_file()}
    manifest=signed(dict(protocol=PROTOCOL,models=specs,files=files,source_sha256=c['native']['code_sha256'],
        vae_sha256=sha(c['native']['vae']),z_stats_sha256=sha(c['native']['z_stats']),
        training_parents=sorted(set(parent_data['parent_roles']['train'])|set(parent_data['parent_roles']['dev'])),
        old_panel_signature=panel['signature'],runtime=gate['runtime'],reference_panel_seed=panel['seed'],
        old_extension_plan_signature=plan['signature'],code_sha256=code_hashes()))
    save(payload/'export_manifest.json',manifest)
    archive=out/'seed_checkpoints_for_new_logs_v1.tar.gz'
    with tarfile.open(archive,'w:gz') as f:
        for p in sorted(payload.rglob('*')):
            if p.is_file():f.add(p,arcname=p.relative_to(payload).as_posix())
    print('Frozen three final checkpoints exported; no retraining or inference.',flush=True)
    print('Archive:',archive,flush=True);print('SHA256:',sha(archive),flush=True)


def unpack(archive,output):
    output=Path(output)
    require(not output.exists(),'Received assets already exist; preserve them')
    with tarfile.open(archive) as f:
        members=f.getmembers();names=[m.name for m in members]
        require(len(names)==len(set(names)) and all(m.isfile() for m in members),'Invalid/duplicate export members')
        paths=[relative_path(output,m.name) for m in members]
        require(shutil.disk_usage(output.parent).free>sum(m.size for m in members)+1024**3,'Insufficient receiving disk space')
        output.mkdir()
        for m,p in zip(members,paths):
            p.parent.mkdir(parents=True,exist_ok=True)
            with f.extractfile(m) as src,p.open('xb') as dst:shutil.copyfileobj(src,dst)
    return verify_export(output)


def verify_export(root):
    root=Path(root);m=checked(load(root/'export_manifest.json'))
    require(m['protocol']==PROTOCOL and [s['id'] for s in m['models']]==IDS,'Export protocol/models differ')
    for name,fingerprint in m['files'].items():require(sha(relative_path(root,name))==fingerprint,'Exported file changed: '+name)
    for spec in m['models']:
        require(m['files']['checkpoints/'+spec['id']+'.ckpt']==spec['checkpoint_sha256'],'Checkpoint fingerprint binding differs')
    require(m['code_sha256']==code_hashes(),'Export/receive code differs')
    return m


def prepare(a):
    from ._native.deployment import verify_bundle
    oldroot=Path(a.previous);oldplan=checked(load(oldroot/'inventory/candidate_plan.json'))
    state=checked(load(oldroot/'pools/extraction_audit.json'))
    oldpanel=checked(load(oldroot/'panel/panel.json'))
    require(oldpanel['candidate_plan_signature']==oldplan['signature'],'Old panel plan differs')
    out=Path(a.workspace).resolve();require(not out.exists(),'Workspace exists; rerun only the launcher to resume')
    out.parent.mkdir(parents=True,exist_ok=True);out.mkdir();(out/'logs').mkdir()
    m=unpack(a.archive,out/'received')
    require(oldpanel['signature']==m['old_panel_signature'],'Servers do not share the same previous 100-scene panel')
    assets=Path(a.assets).resolve();verify_bundle(assets,allow_install_metadata=True)
    project=assets/'projects/skillformer'
    from ._engine.inference import code_hashes as native_hashes
    # Source record includes extra native files; each stays exactly bound.
    for name,h in m['source_sha256'].items():require(sha(relative_path(project,name))==h,'Native source mismatch: '+name)
    specs=[]
    for original in m['models']:
        spec=copy.deepcopy(original)
        spec.update(project_root=str(project),checkpoint=str(out/'received/checkpoints'/(spec['id']+'.ckpt')),
                    vae_weights=str(project/'pth/trajectory_vae_8d_best.pth'),z_stats=str(project/'z_stats.pt'))
        spec.pop('reuse_results',None)
        require(sha(spec['vae_weights'])==m['vae_sha256'] and sha(spec['z_stats'])==m['z_stats_sha256'],'Shared VAE/z changed')
        specs.append(spec)
    models=signed(dict(protocol=PROTOCOL,export_signature=m['signature'],models=specs))
    save(out/'models.json',models)
    groups,excluded,attempted=unused_groups(oldplan,state,m['training_parents'])
    require(len(groups)>=MIN_PARENTS,'Too few unattempted candidate parents; no GPU inference started')
    newplan=copy.deepcopy(oldplan);newplan.pop('signature')
    newplan.update(created_utc=datetime.now(timezone.utc).isoformat(),requested_size=len(groups),groups=groups,selection_seed=SELECTION_SEED,excluded_recordings=excluded,
        selection_rule='All previously unattempted parents; fixed SHA256 parent order; retain original candidate order/cap; first native-valid N>18 per parent; freeze every eligible parent before predictions',
        continuation_protocol=PROTOCOL,old_plan_signature=oldplan['signature'],old_extraction_sha256=sha(oldroot/'pools/extraction_audit.json'))
    save(out/'candidate_plan.json',signed(newplan))
    contract=signed(dict(protocol=PROTOCOL,workspace=str(out),code_sha256=code_hashes(),models_sha256=sha(out/'models.json'),
        assets=str(assets),project=str(project),map_root=str(assets/'maps'),export_signature=m['signature'],
        previous=str(oldroot.resolve()),previous_files={name:sha(oldroot/name) for name in ('inventory/candidate_plan.json','pools/extraction_audit.json','panel/panel.json')},
        native_extraction_source=state['source_sha256'],candidate_plan_sha256=sha(out/'candidate_plan.json'),
        requested_candidate_parents=len(groups),minimum_eligible_parents=MIN_PARENTS,selection_seed=SELECTION_SEED,
        all_directions=[s+'->'+t for s,t in itertools.permutations(IDS,2)],model_seed=m['reference_panel_seed'],
        top_percent=5,abstention=False,decision_epsilon_m=1e-5,primary_estimands=['top5_gain_m','top5_excess_over_uniform_m'],
        parallel_reporting=['top5_gain_over_J0','top5_excess_over_uniform_over_J0','spearman','beneficial_harmful_scene_counts'],
        bootstrap_repetitions=2000,bootstrap_seed=SELECTION_SEED,analysis='Outcome-blind new-log small-panel validation after observed100; three fixed checkpoints and all six directions; descriptive intervals, no best-direction selection.'))
    save(out/'contract.json',contract)
    print('Unattempted candidate parents:',len(groups),'| prior attempted:',len(attempted),'| excludes training/dev/mini/observed.',flush=True)
    print('Frozen final checkpoints:',', '.join(IDS),flush=True)
    print('Prespecified: accept all input-eligible parents; minimum 10; freeze before GPU; all six directions.',flush=True)
    print('Prepared:',out,flush=True)


def verify(root):
    root=Path(root).resolve();c=checked(load(root/'contract.json'))
    require(c['protocol']==PROTOCOL and c['workspace']==str(root) and c['code_sha256']==code_hashes(),'Experiment contract/code changed')
    require(sha(root/'models.json')==c['models_sha256'] and sha(root/'candidate_plan.json')==c['candidate_plan_sha256'],'Frozen plan or models changed')
    for name,h in c['previous_files'].items():require(sha(Path(c['previous'])/name)==h,'Prior inventory changed: '+name)
    m=verify_export(root/'received');require(m['signature']==c['export_signature'],'Export binding changed')
    for name,h in m['source_sha256'].items():require(sha(relative_path(c['project'],name))==h,'Native source changed: '+name)
    models=checked(load(root/'models.json'))
    for spec in models['models']:
        require(sha(spec['checkpoint'])==spec['checkpoint_sha256'] and sha(spec['vae_weights'])==m['vae_sha256'] and sha(spec['z_stats'])==m['z_stats_sha256'],'Checkpoint or shared assets changed')
    return c,m,models


def extract(a):
    root=Path(a.workspace);c,_,_=verify(root)
    from ._native.extract import extract_pools,native_runtime
    args=SimpleNamespace(plan=str(root/'candidate_plan.json'),project=c['project'],map_root=c['map_root'],map_version='nuplan-maps-v1.0',output=str(root/'pools'))
    require(native_runtime(c['project'])['source_sha256']==c['native_extraction_source'],'Native extraction source changed from original100')
    try:extract_pools(args)
    except ValueError:
        # Original extractor requires exact quota; this protocol predefines exhaustive
        # qualification of ALL unused parents and a variable eligible sample size.
        state=checked(load(root/'pools/extraction_audit.json'))
        if state['status']!='insufficient_native_eligible_recordings':raise
        plan=checked(load(root/'candidate_plan.json'))
        attempted={x['group'] for x in state['attempts']}
        require(attempted=={g['group'] for g in plan['groups']},'Qualification did not exhaust fixed parents')
        require(not any(x['status']=='technical_error' for x in state['attempts']),'Unresolved technical error in eligibility audit')
        print('Exhaustive qualification complete: eligible',len(state['accepted']),'/',len(plan['groups']),flush=True)
    freeze(root,c)


def freeze(root,c):
    state=checked(load(root/'pools/extraction_audit.json'));plan=checked(load(root/'candidate_plan.json'))
    require(state['plan_signature']==plan['signature'] and state['status'] in ('complete','insufficient_native_eligible_recordings'),'Qualification unfinished')
    entries=state['accepted'];n=len(entries)
    require(n>=MIN_PARENTS,'Fewer than 10 eligible new parents; preserving audit; do not infer or change threshold')
    require(len({e['group'] for e in entries})==n and not set(e['group'] for e in entries)&set(plan['excluded_recordings']),'New panel parent overlap')
    p=signed(dict(schema=1,protocol='oracle_transfer_r1_v1',confirmation_protocol=PROTOCOL,size=n,seed=c['model_seed'],selection_seed=SELECTION_SEED,
        decision_epsilon_m=1e-5,entries=entries,total_r1_swaps=sum(e['K']*(e['N']-e['K']) for e in entries),
        candidate_plan_signature=plan['signature'],extraction_audit_sha256=sha(root/'pools/extraction_audit.json'),
        grouping='one scene per full timestamp-and-vehicle recording',no_model_outcomes_used_for_selection=True,
        selection_rule=plan['selection_rule'],excluded_recordings=plan['excluded_recordings']))
    path=root/'panel/panel.json'
    if path.exists():require(checked(load(path))==p,'Existing frozen panel differs')
    else:save(path,p)
    validate_panel(path,root/'pools')
    print('Frozen NEW scenes / parents:',n,'/',n,'| r1 swaps/model:',p['total_r1_swaps'],flush=True)


def worker(a):
    root=Path(a.workspace);c,m,models=verify(root)
    require(a.model in IDS,'Unregistered model')
    import torch
    require(torch.cuda.is_available(),'GPU unavailable; no training or inference started')
    require(torch.__version__==m['runtime']['torch'] and np.__version__==m['runtime']['numpy'] and torch.cuda.get_device_name(0)==m['runtime']['GPU'],'Inference runtime/GPU differs from controlled seeds')
    import platform
    import pytorch_lightning as pl
    require('.'.join(platform.python_version().split('.')[:2])==m['runtime']['python_major_minor']
            and pl.__version__==m['runtime']['lightning'] and torch.version.cuda==m['runtime']['cuda_runtime'],
            'Python/Lightning/CUDA runtime differs from controlled training')
    torch.set_num_threads(8)
    torch.backends.cuda.matmul.allow_tf32=False
    torch.backends.cudnn.allow_tf32=False
    if a.stage=='replay':
        from ._engine.adapters import create_adapter
        spec=next(s for s in models['models'] if s['id']==a.model)
        model=create_adapter(spec,'cuda:0',c['model_seed']);records=[]
        for e in load(root/'received/replay_entries.json'):
            arrays,meta=load_pool(root/'received/replay_pools'/(e['scene_id']+'.npz'))
            score=model.bind(arrays,meta);r=load(root/'received/replay_expected'/a.model/(e['scene_id']+'.json'))
            errors=[abs(float(score(tuple(range(18)))['J'])-r['baseline'])]
            from ._engine.inference import canonical_subset
            for action in r['swaps']:
                errors.append(abs(float(score(canonical_subset(18,action['out'],action['in_column']))['J'])-action['J']))
            require(max(errors)<=1e-5,'Cross-server fixed-action replay failed; do not bypass tolerance')
            records.append(dict(scene_id=e['scene_id'],maximum_error_m=max(errors)))
        save(root/'replay'/(a.model+'.json'),signed(dict(contract_signature=c['signature'],models_sha256=c['models_sha256'],passed=True,records=records,maximum_error_m=max(r['maximum_error_m'] for r in records))))
        print('Cross-server replay passed:',a.model,flush=True)
    else:
        require(a.stage=='infer','Unknown worker stage')
        p=validate_panel(root/'panel/panel.json',root/'pools');gate=checked(load(root/'replay/replay_gate.json'))
        require(gate['contract_signature']==c['signature'] and gate['panel_signature']==p['signature'],'Missing bound replay gate')
        from ._engine.inference import infer
        infer(SimpleNamespace(config=str(root/'models.json'),model=a.model,panel=str(root/'panel/panel.json'),pools=str(root/'pools'),device='cuda:0',output=str(root/'runs')))


def run(a):
    root=Path(a.workspace);c,_,_=verify(root)
    with stage_lock(root/'launcher'):
        p=validate_panel(root/'panel/panel.json',root/'pools')
        for mid in IDS:
            subprocess.run([sys.executable,'-u','-m','new_log_seed_confirmation_v1','worker','--workspace',str(root),'--model',mid,'--stage','replay'],check=True)
        replay=[checked(load(root/'replay'/(mid+'.json'))) for mid in IDS]
        require(all(r['passed'] and r['contract_signature']==c['signature'] for r in replay),'Replay failed')
        save(root/'replay/replay_gate.json',signed(dict(contract_signature=c['signature'],panel_signature=p['signature'],models_sha256=c['models_sha256'],all_three_passed=True)))
        for mid in IDS:
            subprocess.run([sys.executable,'-u','-m','new_log_seed_confirmation_v1','worker','--workspace',str(root),'--model',mid,'--stage','infer'],check=True)
        summarize(root)


def summarize(root):
    root=Path(root);c,_,_=verify(root);p=validate_panel(root/'panel/panel.json',root/'pools')
    if (root/'tables').exists():check_tables(root,c,p);print('Summary already complete; retained.');return
    ms={mid:load_manifest(root/'runs',mid,p)[0] for mid in IDS}
    models=checked(load(root/'models.json'))
    for spec in models['models']:
        require(ms[spec['id']]['model']==spec and ms[spec['id']]['checkpoint_sha256']==spec['checkpoint_sha256'],'Result checkpoint identity differs')
        cfg=ms[spec['id']]['adapter']['config']
        require(cfg['USE_HISTORY'] is False and cfg['NUM_HEADS']==2 and cfg['use_z_norm'] is True,'Native model config semantics changed')
    groups=sorted(e['group'] for e in p['entries']);n=len(groups)
    draws=np.random.default_rng(SELECTION_SEED).integers(0,n,(2000,n))
    rows=[];sensitivity=[];actions=[]
    for e in p['entries']:
        _,meta=load_pool(root/'pools'/(e['scene_id']+'.npz'))
        cache={mid:load_result(root/'runs',mid,e,meta,p,ms[mid]) for mid in IDS}
        for mid,(D,j,record) in cache.items():
            require(record['result_source']=='fresh_exact_r1','Unexpected reused result')
            g=max(0.,float(D.max()))
            sensitivity.append(dict(scene_id=e['scene_id'],group=e['group'],model=mid,baseline_ADE_m=j,G1_m=g,G1_over_J0=g/j if j>1e-5 else None,uniform_gain_m=float(D.mean())))
        for source,target in itertools.permutations(IDS,2):
            A,ja,_=cache[source];B,jb,_=cache[target];chosen,details=top_actions(A)
            rows.append(dict(scene_id=e['scene_id'],group=e['group'],source=source,target=target,**details,**scene_metrics(A,B,ja,jb,chosen,1e-5)))
            for ix in chosen:
                o,i=map(int,np.unravel_index(ix,A.shape))
                actions.append(dict(scene_id=e['scene_id'],source=source,target=target,out_token=meta['agent_tokens'][o],in_token=meta['agent_tokens'][18+i],source_gain_m=float(A[o,i]),target_gain_m=float(B[o,i])))
    directions={s+'->'+t:direction_summary([r for r in rows if r['source']==s and r['target']==t],groups,draws) for s,t in itertools.permutations(IDS,2)}
    summary=dict(status='complete',protocol=PROTOCOL,contract_signature=c['signature'],panel_signature=p['signature'],models=IDS,scenes=n,parents=n,
        swaps_per_model=p['total_r1_swaps'],total_swaps=3*p['total_r1_swaps'],directions=directions,
        model_sensitivity={mid:{k:cluster_mean([r for r in sensitivity if r['model']==mid],k,groups,draws) for k in ('baseline_ADE_m','G1_m','G1_over_J0','uniform_gain_m')} for mid in IDS},
        limitations=['Small outcome-blind panel from previously unattempted Val parents, after prior100 analysis; not a second training replication.',
                     'All six directions share three models and scenes; no pooling with observed100 as confirmatory analysis.',
                     'Unadjusted descriptive 95% recording bootstrap intervals; CI crossing zero does not establish zero effect.',
                     'Oracle source ranks require future truth; not a deployable selector; no retraining or r2.'])
    out=root/'tables.partial';out.mkdir(exist_ok=True)
    save(out/'summary.json',summary);save(out/'bootstrap_plan.json',dict(groups=groups,draws=draws.tolist(),seed=SELECTION_SEED))
    write_csv(out/'transfer_per_scene.csv',rows);write_csv(out/'sensitivity_per_scene.csv',sensitivity);write_csv(out/'selected_top5_actions.csv',actions)
    table=[]
    for direction,d in directions.items():
        for k,v in d['measures'].items():
            ci=v['descriptive_recording_bootstrap_ci95'];table.append(dict(direction=direction,measure=k,mean=v['mean'],ci95_low=ci[0] if ci else None,ci95_high=ci[1] if ci else None,valid_scenes=v['valid_scenes']))
    write_csv(out/'transfer_summary.csv',table)
    save(out/'completion.json',signed(dict(contract_signature=c['signature'],panel_signature=p['signature'],file_sha256={f.name:sha(f) for f in sorted(out.iterdir()) if f.is_file() and f.name!='completion.json'})))
    out.rename(root/'tables')
    print('All six directions complete. Summary:',root/'tables/summary.json',flush=True)


def check_tables(root,c,p):
    record=checked(load(root/'tables/completion.json'))
    require(record['contract_signature']==c['signature'] and record['panel_signature']==p['signature'],'Summary completion binding differs')
    for name,h in record['file_sha256'].items():require(sha(root/'tables'/name)==h,'Published table changed: '+name)


def status(a):
    root=Path(a.workspace);c,_,_=verify(root)
    if not (root/'panel/panel.json').exists():print('New panel not frozen yet; inspect logs/pipeline.log.');return
    p=validate_panel(root/'panel/panel.json',root/'pools')
    for mid in IDS:
        if not (root/'runs'/mid/'run_manifest.json').exists():print(mid,'not started');continue
        m,_=load_manifest(root/'runs',mid,p);scenes=swaps=0
        for e in p['entries']:
            if not (root/'runs'/mid/e['scene_id']/'result.json').exists():continue
            _,meta=load_pool(root/'pools'/(e['scene_id']+'.npz'));D,_,_=load_result(root/'runs',mid,e,meta,p,m);scenes+=1;swaps+=D.size
        print(mid,'verified',str(scenes)+'/'+str(len(p['entries'])),'scenes',str(swaps)+'/'+str(p['total_r1_swaps']),'swaps',flush=True)
    if (root/'tables').exists():check_tables(root,c,p);print('Six-direction tables verified complete.')
