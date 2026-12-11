"""Observed-panel, controlled two-seed exact r1 follow-up; not a fresh confirmation."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace
import numpy as np
from ._engine.common import (read_json, write_json, write_csv, sha256, digest_json,
                             validate_panel, load_pool)
from .result_checks import load_manifest, load_result
from .statistics import top_actions, scene_metrics, direction_summary, cluster_mean

TRAINING = '/root/autodl-tmp/controlled_seed_workspace_v1_1'
WORKSPACE = '/root/autodl-tmp/controlled_seed_diagnostic_workspace_v1'
PANEL = '/root/autodl-tmp/confirmation_workspace_v1/panel/panel.json'
POOLS = '/root/autodl-tmp/confirmation_workspace_v1/pools'
IDS = ['skillformer_seed_20261003', 'skillformer_seed_20261004']


def require(ok, message):
    if not ok:
        raise ValueError(message)


def checked(path):
    obj = read_json(path)
    require(obj.get('signature') == digest_json({k: v for k, v in obj.items() if k != 'signature'}),
            'Signature mismatch: ' + str(path))
    return obj


def signed(obj):
    return dict(obj, signature=digest_json(obj))


def code_hashes():
    root = Path(__file__).parent
    return {p.relative_to(root).as_posix(): sha256(p) for p in sorted(root.rglob('*.py'))
            if 'tests' not in p.parts and '__pycache__' not in p.parts}


def verify_training(training):
    root = Path(training)
    c = checked(root / 'training_contract.json')
    gate = checked(root / 'smoke/gate.json')
    models = checked(root / 'trained_models.json')
    require(c['protocol'] == 'controlled_predictor_seed_mini_v1' and c['seeds'] == [20261003, 20261004],
            'Wrong controlled seed protocol')
    require(gate['passed'] and gate['contract_signature'] == c['signature'], 'Smoke gate differs')
    require(models['contract_signature'] == c['signature'] and [m['id'] for m in models['models']] == IDS,
            'Trained model identities differ')
    from controlled_seed_training_v1_1.common import code_hashes as training_code_hashes
    require(c['harness_sha256'] == training_code_hashes(), 'Frozen training implementation changed')
    require(c['workspace'] == str(root.resolve()), 'Training workspace changed')
    initial = []
    records = {}
    for seed, spec in zip(c['seeds'], models['models']):
        completion = root / 'runs' / ('seed_%s' % seed) / 'complete.json'
        result = checked(completion)
        expected_checkpoint = completion.parent / 'final_epoch_070.ckpt'
        require(result['contract_signature'] == c['signature'] and result['seed'] == seed
                and result['completed_epochs'] == 70 and result['optimizer_updates'] == 3920,
                'Incomplete or different training budget')
        require(result['runtime'] == gate['runtime'] and result['VAE_z_unchanged']
                and result['checkpoint_selection'] == 'final_epoch_070; no development/confirmation selection',
                'Training runtime, frozen assets or checkpoint selection differs')
        require(Path(spec['checkpoint']).resolve() == expected_checkpoint.resolve()
                and Path(result['checkpoint']).resolve() == expected_checkpoint.resolve()
                and result['checkpoint_sha256'] == spec['checkpoint_sha256'] == sha256(expected_checkpoint),
                'Final checkpoint checksum/path differs')
        require(result['initial_predictor_sha256'] == gate['initial_predictor_sha256_by_seed'][str(seed)],
                'Initial seed state differs from gate')
        rt = result['native_checkpoint_roundtrip']
        require(rt['strict_native_adapter_loaded'] and rt.get('exact_state_tensors_equal') is True
                and rt.get('absolute_tolerance') == 1e-6 and rt['maximum_prediction_error'] <= 1e-6
                and rt['checkpoint_sha256'] == spec['checkpoint_sha256'], 'Final round-trip gate differs')
        require(spec['source_sha256'] == c['native']['code_sha256']
                and spec['project_root'] == c['native']['project']
                and spec['vae_weights'] == c['native']['vae'] and spec['z_stats'] == c['native']['z_stats'],
                'Trained model source/VAE/z binding differs')
        initial.append(result['initial_predictor_sha256'])
        records[spec['id']] = dict(completion_sha256=sha256(completion), final_dev=result['final_dev'],
                                   checkpoint_sha256=result['checkpoint_sha256'])
    require(initial[0] != initial[1], 'Seeds initialized identical predictors')
    for name, expected in c['native']['code_sha256'].items():
        require(sha256(Path(c['native']['project']) / name) == expected, 'Native source changed: ' + name)
    for key in ('vae', 'z_stats'):
        require(sha256(c['native'][key]) == c['native'][key + '_sha256'], 'Frozen asset changed: ' + key)
    return c, gate, models, records


def prepare(a):
    from controlled_seed_training_v1_1.protocol import verify_prepared
    verify_prepared(a.training)  # Repeat numeric inputs and parent split/exclusion checks.
    c, gate, models, records = verify_training(a.training)
    panel = validate_panel(a.panel, a.pools)
    require(panel['signature'] == c['confirmation']['panel_signature']
            and len(panel['entries']) == 100 and len({e['group'] for e in panel['entries']}) == 100,
            'Require the original excluded 100-scene/100-parent panel')
    parents = set(c['confirmation']['excluded_parents'])
    require({e['group'] for e in panel['entries']} == parents, 'Confirmation parent inventory differs')
    require(panel['seed'] == 20260930 and panel['decision_epsilon_m'] == 1e-5,
            'Original inference seed or numerical epsilon changed')
    require(sum(e['K'] * (e['N']-e['K']) for e in panel['entries']) == panel['total_r1_swaps'] == 33624,
            'Full action budget differs')
    out = Path(a.workspace).resolve()
    protected = [Path(a.training).resolve(), Path(a.pools).resolve(), Path(a.panel).parent.resolve(),
                 Path(c['native']['project']).resolve()]
    require(not out.exists(), 'Use a new workspace; do not overwrite prior results')
    require(all(out != x and out not in x.parents and x not in out.parents for x in protected),
            'Diagnostic output overlaps protected inputs')
    out.mkdir(parents=True)
    write_json(out / 'models.json', models)
    binding = signed(dict(protocol='controlled_seed_observed_panel_followup_v1',
        training=str(Path(a.training).resolve()), training_contract_signature=c['signature'],
        smoke_gate_sha256=sha256(Path(a.training)/'smoke/gate.json'),
        trained_models_sha256=sha256(Path(a.training)/'trained_models.json'),
        models_sha256=sha256(out/'models.json'), completed_records=records,
        panel=str(Path(a.panel).resolve()), panel_sha256=sha256(a.panel), panel_signature=panel['signature'],
        pools=str(Path(a.pools).resolve()), device=a.device, runtime=gate['runtime'], code_sha256=code_hashes(),
        analysis=dict(top_percent=5, epsilon_m=1e-5, bootstrap_repetitions=2000,
                      bootstrap_seed=panel['selection_seed'], scene_weight='equal',
                      directions=[IDS[0]+'->'+IDS[1], IDS[1]+'->'+IDS[0]],
                      top5_abstention=False, exact_ties='canonical outgoing rank then incoming rank'),
        interpretation='Already observed panel; controlled seed-pair follow-up, not a new independent confirmation.'))
    write_json(out/'binding.json', binding)
    print('Verified trained seeds; shared frozen VAE/z; all 100 parents excluded from predictor training/dev.', flush=True)
    print('Frozen observed panel: 100 scenes / 100 parents | 33624 swaps/model | 67248 total', flush=True)
    print('Top-5% protocol locked in both directions. No diagnostic inference yet.', flush=True)
    print('Workspace:', out, flush=True)


def verify_binding(workspace):
    root = Path(workspace)
    b = checked(root/'binding.json')
    require(b['code_sha256'] == code_hashes(), 'Diagnostic implementation changed')
    c, gate, models, records = verify_training(b['training'])
    require(b['training_contract_signature'] == c['signature'] and b['completed_records'] == records
            and b['smoke_gate_sha256'] == sha256(Path(b['training'])/'smoke/gate.json')
            and b['trained_models_sha256'] == sha256(Path(b['training'])/'trained_models.json')
            and b['models_sha256'] == sha256(root/'models.json'), 'Training binding changed')
    require(checked(root/'models.json') == models, 'Diagnostic model config changed')
    require(sha256(b['panel']) == b['panel_sha256'], 'Panel file changed')
    panel = validate_panel(b['panel'], b['pools'])
    require(panel['signature'] == b['panel_signature'], 'Panel signature changed')
    return b, c, gate, panel


def worker(a):
    from .locking import lock
    with lock(Path(a.workspace)/('worker_'+a.model+'.lock')):
        worker_locked(a)


def worker_locked(a):
    from controlled_seed_training_v1_1.runtime import environment
    b, c, gate, panel = verify_binding(a.workspace)
    _, runtime = environment(c, b['device'])
    require(runtime == gate['runtime'] == b['runtime'], 'GPU/runtime differs from training gate')
    from ._engine import inference
    inference.infer(SimpleNamespace(config=str(Path(a.workspace)/'models.json'), model=a.model,
        panel=b['panel'], pools=b['pools'], device=b['device'], output=str(Path(a.workspace)/'runs')))
    print(a.model, 'all 100 scenes complete', flush=True)


def manifests(b, panel, root):
    from ._engine.inference import code_hashes as native_code_hashes
    config = checked(root/'models.json')
    answer = {}
    for spec in config['models']:
        m, record = load_manifest(root/'runs', spec['id'], panel)
        require(m['model'] == spec and m['checkpoint_sha256'] == spec['checkpoint_sha256'],
                'Inference manifest checkpoint/config differs')
        require(m['code_sha256'] == native_code_hashes(spec['project_root'], True), 'Native code inventory differs')
        require(m['vae_sha256'] == sha256(spec['vae_weights']) and m['z_stats_sha256'] == sha256(spec['z_stats']),
                'Inference VAE/z binding differs')
        require(m['device'] == b['device'] and m['torch_version'] == b['runtime']['torch']
                and m['numpy_version'] == b['runtime']['numpy'] and m['runtime_gpu'] == b['runtime']['GPU'],
                'Inference runtime differs')
        from ._engine import inference
        expected = {p.name:sha256(p) for p in sorted(Path(inference.__file__).parent.glob('*.py'))}
        require(m['harness_sha256'] == expected, 'Inference engine fingerprint differs')
        require(m['adapter']['config'].get('USE_HISTORY') is False
                and m['adapter']['config'].get('NUM_HEADS') == 2
                and m['adapter']['config'].get('use_z_norm') is True, 'Native history/head/z semantics differ')
        answer[spec['id']] = m
    return answer


def progress(a):
    b, _, _, panel = verify_binding(a.workspace)
    root = Path(a.workspace)
    for mid in IDS:
        path = root/'runs'/mid/'run_manifest.json'
        if not path.exists():
            print(mid, 'not started', flush=True)
            continue
        m, _ = load_manifest(root/'runs', mid, panel)
        require(m['checkpoint_sha256'] == b['completed_records'][mid]['checkpoint_sha256'],
                'Progress manifest belongs to another checkpoint')
        scenes = swaps = 0
        for e in panel['entries']:
            if not (root/'runs'/mid/e['scene_id']/'result.json').exists():
                continue
            _, meta = load_pool(Path(b['pools'])/(e['scene_id']+'.npz'))
            D, _, _ = load_result(root/'runs', mid, e, meta, panel, m)
            scenes += 1
            swaps += D.size
        print('%s verified complete %s/100 scenes | %s/33624 swaps' % (mid, scenes, swaps), flush=True)
    print('Scene completion only; this command does not assert a worker is still running.', flush=True)


def summarize(a):
    b, c, _, panel = verify_binding(a.workspace)
    root = Path(a.workspace)
    ms = manifests(b, panel, root)
    destination = root/'tables'
    require(not destination.exists(), 'Summary exists; preserve it; use status or inspect the saved summary')
    rows, selected_rows, sensitivity, audit_rows = [], [], [], []
    for e in panel['entries']:
        _, meta = load_pool(Path(b['pools'])/(e['scene_id']+'.npz'))
        cache = {mid: load_result(root/'runs', mid, e, meta, panel, ms[mid]) for mid in IDS}
        require(all(v[2]['result_source'] == 'fresh_exact_r1' for v in cache.values()), 'Unexpected cache reuse')
        audit_rows.append(dict(scene_id=e['scene_id'], results={mid:v[2] for mid,v in cache.items()}))
        for mid in IDS:
            D, baseline, _ = cache[mid]
            g = max(0.,float(D.max()))
            sensitivity.append(dict(scene_id=e['scene_id'],group=e['group'],model=mid,
                baseline_ADE_m=baseline,G1_m=g,G1_over_J0=g/baseline if baseline>1e-5 else None,
                uniform_gain_m=float(D.mean()),swaps=int(D.size),positive_G1_gt_epsilon=g>1e-5))
        for source, target in (IDS, IDS[::-1]):
            A, ja, _ = cache[source]
            B, jb, _ = cache[target]
            chosen, details = top_actions(A)
            rows.append(dict(scene_id=e['scene_id'],group=e['group'],source=source,target=target,
                N=e['N'],K=e['K'],swaps=int(A.size),**details,
                **scene_metrics(A,B,ja,jb,chosen,1e-5)))
            for rank, index in enumerate(chosen,1):
                o,i = map(int,np.unravel_index(int(index),A.shape))
                selected_rows.append(dict(scene_id=e['scene_id'],group=e['group'],source=source,target=target,
                    source_order_in_top_set=rank,out_rank=o+1,in_rank=e['K']+i+1,
                    out_token=meta['agent_tokens'][o],in_token=meta['agent_tokens'][e['K']+i],
                    source_gain_m=float(A[o,i]),target_gain_m=float(B[o,i]),selected_by_source_only=True))
    groups = sorted({e['group'] for e in panel['entries']})
    draws = np.random.default_rng(panel['selection_seed']).integers(0,len(groups),size=(2000,len(groups)))
    directions = {source+'->'+target:direction_summary(
        [r for r in rows if r['source']==source],groups,draws) for source,target in (IDS,IDS[::-1])}
    per_model = {mid:{key:cluster_mean([r for r in sensitivity if r['model']==mid],key,groups,draws)
                     for key in ('baseline_ADE_m','G1_m','G1_over_J0','uniform_gain_m')}
                 for mid in IDS}
    paired_model_difference = {}
    model_rows = {mid:{r['scene_id']:r for r in sensitivity if r['model']==mid} for mid in IDS}
    for key in ('baseline_ADE_m','G1_m','G1_over_J0','uniform_gain_m'):
        differences=[]
        for e in panel['entries']:
            x,y=(model_rows[mid][e['scene_id']][key] for mid in IDS)
            differences.append(dict(scene_id=e['scene_id'],group=e['group'],
                delta=x-y if x is not None and y is not None else None))
        paired_model_difference[key]=cluster_mean(differences,'delta',groups,draws)
    summary = dict(status='complete',protocol=b['protocol'],scenes=100,recording_groups=100,
        models=IDS,full_r1_swaps_per_model=33624,total_swaps=67248,top_percent=5,
        scene_weight='equal',bootstrap_repetitions=2000,bootstrap_seed=panel['selection_seed'],
        directions=directions,model_sensitivity=per_model,
        paired_model_difference=dict(sign=IDS[0]+' minus '+IDS[1],measures=paired_model_difference),
        positive_G1_scenes={mid:sum(r['positive_G1_gt_epsilon'] for r in sensitivity if r['model']==mid) for mid in IDS},
        original_panel_signature=panel['signature'],training_contract_signature=c['signature'],
        training_final_dev=b['completed_records'],
        interpretation=b['interpretation'],limitations=[
            'Two seeds only: no estimate of variability across a population of training runs.',
            'Same architecture and shared frozen mini-trained VAE/z; VAE exposure can include mini dev trajectories.',
            'Different seeds affect initialization, data shuffle and dropout jointly.',
            '100 previously observed Val parents were excluded from predictor training and dev; this is supplementary exploration.',
            'Oracle positive headroom alone does not establish deployable agent importance.',
            'Top-5% source ranking uses future target labels through oracle gain; it is not deployable selection.',
            'U measures actual target improvement; E subtracts exact uniform random over the same domain.',
            'Per-scene normalized means differ from gain-mean divided by baseline-mean.',
            'Unadjusted descriptive recording bootstrap intervals; crossing zero does not prove no effect.',
            'Do not compare these runs with old v2/v3 as a controlled causal effect of seed alone.'])
    table=[]
    for direction, value in directions.items():
        for key, record in value['measures'].items():
            ci=record['descriptive_recording_bootstrap_ci95']
            table.append(dict(direction=direction,measure=key,mean=record['mean'],
                ci95_low=ci[0] if ci else None,ci95_high=ci[1] if ci else None,
                valid_scenes=record['valid_scenes'],excluded_scenes=record['excluded_scenes']))
    write_json(destination/'summary.json',summary)
    write_json(destination/'bootstrap_plan.json',dict(groups=groups,draws=draws,seed=panel['selection_seed']))
    write_json(destination/'input_audit.json',dict(binding_sha256=sha256(root/'binding.json'),scene_records=audit_rows))
    write_csv(destination/'transfer_per_scene.csv',rows)
    write_csv(destination/'selected_top5_actions.csv',selected_rows)
    write_csv(destination/'sensitivity_per_scene.csv',sensitivity)
    write_csv(destination/'transfer_summary.csv',table)
    print('Verified 100 shared scenes / 100 parents / 2 seed directions',flush=True)
    for direction,value in directions.items():
        for key in ('top5_gain_m','top5_excess_over_uniform_m','spearman'):
            print(direction,key,value['measures'][key],flush=True)
    print('Summary:',destination/'summary.json',flush=True)


def run(a):
    from .locking import lock
    root=Path(a.workspace)
    with lock(root/'run.lock'):
        verify_binding(a.workspace)
        for mid in IDS:
            subprocess.run([sys.executable,'-u','-m','controlled_seed_diagnostics_v1','worker',
                            '--workspace',str(root),'--model',mid],check=True)
        if not (root/'tables').exists():
            summarize(a)
        else:
            require(read_json(root/'tables/summary.json')['status']=='complete','Existing summary incomplete')
            print('Existing summary retained. No summary overwrite.',flush=True)


def main():
    os.environ['OMP_NUM_THREADS']='8'
    os.environ['MKL_NUM_THREADS']='8'
    os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
    p=argparse.ArgumentParser(description=__doc__)
    s=p.add_subparsers(dest='command',required=True)
    for name in ('prepare','run','worker','progress','summarize'):
        q=s.add_parser(name)
        q.add_argument('--workspace',default=WORKSPACE)
        if name=='prepare':
            q.add_argument('--training',default=TRAINING)
            q.add_argument('--panel',default=PANEL)
            q.add_argument('--pools',default=POOLS)
            q.add_argument('--device',default='cuda:0')
        if name=='worker': q.add_argument('--model',choices=IDS,required=True)
    a=p.parse_args()
    try:
        globals()[a.command](a)
    except (ValueError,FileNotFoundError,subprocess.CalledProcessError) as e:
        print('Stopped: '+str(e),file=sys.stderr,flush=True)
        sys.exit(2)


if __name__=='__main__': main()
