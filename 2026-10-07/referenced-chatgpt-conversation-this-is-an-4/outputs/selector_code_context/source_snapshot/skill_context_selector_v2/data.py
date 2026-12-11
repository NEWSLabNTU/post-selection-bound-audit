"""Bind corrected cached observations to a new, independently versioned experiment."""
import shutil
from pathlib import Path
import numpy as np
from .core import *

def prepare(args):
    from skill_future_selector_v1_1.data import verified as old_verified
    from skill_future_selector_v1_1.workflow import fit_gate as old_fit_gate
    source = Path(args.source).resolve(); root = Path(args.output).resolve()
    require(root != source and source not in root.parents and root not in source.parents,
            'Use a separate workspace, outside the original source')
    old = old_verified(source); controls = old_fit_gate(source, old)
    latency = read(source/'tables/replay_latency.json')
    require(latency['signature'] == old['signature'] and latency['replayed_scenes'] == 100
            and latency['maximum_error_m'] <= 1e-5, 'Corrected v1.1 native replay is not verified')
    unaffected = read(source/'tables/unaffected_reproduction.json')
    require(unaffected['passed'] and unaffected['signature'] == old['signature'],
            'Corrected v1.1 unaffected controls are not verified')
    require({r['scene_id'] for r in controls} == {e['scene_id'] for e in old['entries']},
            'Control coverage differs from the panel')
    fixed = ('protocol.json', 'prepared.json', 'repair_audit.json', 'selected_actions.json',
             'fit_complete.json', 'tables/replay_latency.json', 'tables/unaffected_reproduction.json',
             'tables/bootstrap_plan.npz')
    source_files = {name: sha(source/name) for name in fixed}
    # Validate controls against actual action scores/subsets BEFORE copying them.
    for row in controls:
        sid = row['scene_id']; inp = scene_inputs(source, sid)
        require(int(old['folds'][sid]) == int(row['fold']), 'Control fold mismatch')
        for arm in ('history','cv','skill'):
            file = source/'folds'/str(row['fold'])/'heldout_scores'/arm/(sid+'.npz')
            pred = load_npz(file)['predicted_gain']; ix, subset = action(pred, len(inp['pool']))
            require(ix == row['arms'][arm]['action_index'] and list(subset) == row['arms'][arm]['subset'],
                    'Control decisions do not reconstruct from saved scores')
    c = dict(protocol=PROTOCOL, code_sha256=code_hashes(), source=str(source),
             source_signature=old['signature'], source_files=source_files,
             legacy_code_sha256=old['code_sha256'], entries=old['entries'], folds=old['folds'],
             model=old['model'], reference=old['reference'],
             vae_sha256=old['vae_sha256'], z_stats_sha256=old['z_stats_sha256'],
             checkpoint_sha256=old['checkpoint_sha256'], original_runtime=latency['runtime'])
    c['signature'] = digest(c)
    root.mkdir(parents=True, exist_ok=True)
    if (root/'protocol.json').exists():
        require(read(root/'protocol.json') == c, 'Existing workspace has another protocol; preserve it')
    else:
        write(root/'protocol.json', c)
    from .context import build_context
    prepared = []; audit = []
    for n,e in enumerate(c['entries'],1):
        sid=e['scene_id']; folder=root/'prepared'/sid; folder.mkdir(parents=True,exist_ok=True)
        for name in ('inputs.npz','targets.npz','gains.npz'):
            src=source/'prepared'/sid/name; dest=folder/name
            if dest.exists():require(sha(dest)==sha(src),'Existing prepared input differs')
            else:shutil.copyfile(src,dest)
        inp=scene_inputs(root,sid); target=scene_targets(root,sid); gain=scene_gains(root,sid)
        require(len(inp['pool'])==e['N'], 'Candidate count differs from frozen panel metadata')
        require(gain['D'].shape==(18,len(inp['pool'])-18),'Original r1 action domain changed')
        ctx=build_context(inp)
        require(np.isfinite(ctx['history']).all(),'Nonfinite shared-history features')
        record=dict(signature=c['signature'],scene_id=sid,
                    files={name:sha(folder/name) for name in ('inputs.npz','targets.npz','gains.npz')})
        write(folder/'complete.json',record);prepared.append(record)
        audit.append(dict(scene_id=sid,N=len(inp['pool']),tokens=len(inp['pool'])+1,
                          current_vehicles=int(inp['skill_eligible'].sum()),
                          complete_vehicle_targets=int(target['complete_vehicle'].sum()),
                          context_history_shape=list(ctx['history'].shape),
                          max_abs_acceleration_feature=float(np.abs(ctx['history'][:,:,4:6]).max()),
                          max_abs_yaw_rate_feature=float(np.abs(ctx['history'][:,:,8]).max())))
        if n==1 or n%20==0:print('Corrected cached panel/context verified %d/100'%n,flush=True)
    write(root/'controls.json',controls)
    shutil.copyfile(source/'tables/bootstrap_plan.npz',root/'bootstrap_plan.npz')
    write(root/'prepared.json',dict(signature=c['signature'],scenes=prepared,complete=True,
                                  controls_sha256=sha(root/'controls.json'),bootstrap_sha256=sha(root/'bootstrap_plan.npz')))
    write(root/'preparation_audit.json',dict(signature=c['signature'],scenes=audit,
          total_actions=sum(18*(e['N']-18) for e in c['entries']),
          no_raw_database_required=True, no_new_inference=True,
          historical_ego_clock='Shared native nuPlan past sample schedule, verified as monotonic cached history_times; do not use rounded ego column7 as time',
          prediction_uses_only='pool, ego, present, ego_present, history_times, skill_eligible'))
    print('Preparation complete: same100 parents, same33624 actions; no raw DB or model training.',flush=True)

def verified(root, check_source_controls=False):
    root=Path(root);c=read(root/'protocol.json')
    require(c['signature']==digest({k:v for k,v in c.items() if k!='signature'}),'Protocol signature changed')
    require(c['protocol']==PROTOCOL and c['code_sha256']==code_hashes(),'Code/protocol changed')
    from skill_future_selector_v1_1.core import code_hashes as legacy_code
    require(legacy_code()==c['legacy_code_sha256'],'Corrected v1.1 dependency code changed')
    source=Path(c['source'])
    for name,h in c['source_files'].items():require(sha(source/name)==h,'Original source changed: '+name)
    for name,key in [('vae_weights','vae_sha256'),('z_stats','z_stats_sha256'),('checkpoint','checkpoint_sha256')]:
        require(sha(c['model'][name])==c[key],'Frozen model asset changed: '+name)
    record=read(root/'prepared.json')
    require(record['complete'] and record['signature']==c['signature'] and len(record['scenes'])==100,'Preparation incomplete')
    require({r['scene_id'] for r in record['scenes']}=={e['scene_id'] for e in c['entries']},'Scene coverage changed')
    require(sha(root/'controls.json')==record['controls_sha256'],'Control actions changed')
    require(sha(root/'bootstrap_plan.npz')==record['bootstrap_sha256'],'Original bootstrap plan changed')
    for r in record['scenes']:
        for name,h in r['files'].items():require(sha(root/'prepared'/r['scene_id']/name)==h,'Prepared tensor changed')
    if check_source_controls:
        from skill_future_selector_v1_1.data import verified as ov
        from skill_future_selector_v1_1.workflow import fit_gate as ofg
        require(read(root/'controls.json')==ofg(source,ov(source)),'Source controls changed')
    return c

def scene_inputs(root,sid):return load_npz(Path(root)/'prepared'/sid/'inputs.npz')
def scene_targets(root,sid):return load_npz(Path(root)/'prepared'/sid/'targets.npz')
def scene_gains(root,sid):return load_npz(Path(root)/'prepared'/sid/'gains.npz')
