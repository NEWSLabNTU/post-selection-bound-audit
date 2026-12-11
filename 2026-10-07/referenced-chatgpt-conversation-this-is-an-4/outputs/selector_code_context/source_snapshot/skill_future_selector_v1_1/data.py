"""Read-only old assets/DBs; new tensors go exclusively to this pilot workspace."""
import importlib
from pathlib import Path
from types import SimpleNamespace
import sys
import numpy as np
from .core import *

def sources(args):
    from val_r2_three_seed_v1.workflow import verify
    from val_r2_three_seed_v1.result_checks import load_manifest, load_result
    from val_r2_three_seed_v1._engine.common import load_pool
    c, panel, models = verify(args.reference)
    spec = next(m for m in models['models'] if m['id'] == MODEL)
    require(len(panel['entries']) == 100 and len({e['group'] for e in panel['entries']}) == 100,
            'Requires the original observed100, with one scene per parent')
    manifest, _ = load_manifest(Path(args.reference)/'r1_reference/runs', MODEL, panel)
    require(sha(spec['vae_weights']) == manifest['vae_sha256'], 'VAE provenance mismatch')
    require(sha(spec['z_stats']) == manifest['z_stats_sha256'], 'Latent statistics mismatch')
    require(sha(spec['checkpoint']) == manifest['checkpoint_sha256'], 'Checkpoint mismatch')
    records = []
    for e in panel['entries']:
        arrays, meta = load_pool(Path(c['pools'])/(e['scene_id']+'.npz'))
        d, j, result = load_result(Path(args.reference)/'r1_reference/runs', MODEL, e, meta, panel, manifest)
        records.append((e, arrays, meta, d, j, result))
    return c, panel, spec, records

def native(spec):
    # Installed alongside the previous experiment; no reinstall/source changes.
    path = Path('/root/autodl-tmp/confirmation_experiment_v1')
    if path.is_dir():
        sys.path.insert(0, str(path))
    from confirmation_experiment_v1.extract import native_runtime, native_scenario
    runtime = native_runtime(spec['project_root'])
    module = importlib.import_module('Wayformer.wf_dataset')
    require(Path(module.__file__).resolve() == Path(spec['project_root'])/'Wayformer/wf_dataset.py',
            'Wrong SDK/native project')
    return runtime, native_scenario, module

def native_tensors(e, arrays, meta, args, runtime, builder, module):
    scenario = builder(e, dict(data_root=args.data_root),
                       SimpleNamespace(map_root=args.map_root, map_version='nuplan-maps-v1.0'), runtime)
    require(scenario is not None and int(scenario.get_time_point(0).time_us) == meta['timestamp_us'],
            'Saved iteration anchor does not match native scenario')
    proc = module.data_processor(scenario, 0)
    baseline = proc.collect_agents()
    require(np.allclose(baseline, arrays['baseline_agents'], atol=1e-5, rtol=0),
            'Native baseline history no longer replays')
    require(list(proc.agent_tokens) == meta['baseline_tokens'], 'Baseline token order changed')
    ego_now = scenario.get_ego_state_at_iteration(0)
    origin = ego_now.rear_axle
    rot = np.pi/2-origin.heading
    times = list(scenario.get_past_timestamps(iteration=0, time_horizon=2., num_samples=20))
    observations = [x.tracked_objects for x in scenario.get_past_tracked_objects(
        iteration=0, time_horizon=2., num_samples=20)]
    pool_raw, tokens = module.sampled_tracked_objects_to_agents(observations, rot, origin.x, origin.y, times)
    lookup = {str(token): j for j, token in enumerate(tokens)}
    require(len(lookup) == len(tokens), 'Duplicate native candidate tokens')
    require(set(lookup) == set(meta['agent_tokens']), 'Native full candidate domain changed')
    replay = pool_raw[[lookup[t] for t in meta['agent_tokens']]].cpu().numpy()
    require(np.allclose(replay, arrays['pool'], atol=1e-5, rtol=0), 'Outside candidate histories do not replay')
    t = np.asarray([(x.time_us-meta['timestamp_us'])/1e6 for x in times])
    require(len(t) == 20 and np.all(np.diff(t)>0) and t[-1] <= 0, 'Invalid history sample times')
    present_objs = {str(o.track_token): o for o in scenario.get_tracked_objects_at_iteration(0).tracked_objects}
    present = []
    for token, a in zip(meta['agent_tokens'], arrays['pool']):
        obj = present_objs.get(token)
        valid = valid_rows(a); av = a[valid]; tv = t[valid]
        vehicle = bool(av[-1, 6] == 1)
        if obj is None:
            vel = (av[-1, :2]-av[-2, :2])/(tv[-1]-tv[-2])
            pos = av[-1, :2]-tv[-1]*vel
            present.append([*pos, av[-1, 2], *vel, 0., float(vehicle)])
        else:
            require((obj.tracked_object_type.name == 'VEHICLE') == vehicle, 'Candidate class mismatch')
            pos = rotate([obj.center.x-origin.x, obj.center.y-origin.y], rot)
            vel = rotate([obj.velocity.x, obj.velocity.y], rot)
            present.append([*pos, float(obj.center.heading+rot), *vel, 1., float(vehicle)])
    present = np.asarray(present, dtype=np.float32)
    ev = ego_now.dynamic_car_state.rear_axle_velocity_2d
    ego_present = np.r_[0., 0., np.pi/2, ego_body_velocity_to_forward_y([ev.x, ev.y])].astype(np.float32)
    # Inputs constructed before any future is read. Future visibility is not an input.
    inputs = dict(pool=arrays['pool'], ego=arrays['ego'], present=present,
                  history_times=t.astype(np.float32), ego_present=ego_present,
                  motion=motion_inputs(arrays['pool'], present, t),
                  shared=shared_features(arrays['pool'], arrays['ego'], present),
                  skill_eligible=(present[:, 5] == 1) & (present[:, 6] == 1))
    future_ego = list(scenario.get_ego_future_trajectory(iteration=0, time_horizon=3., num_samples=30))
    future = list(scenario.get_future_tracked_objects(iteration=0, time_horizon=3., num_samples=30))
    require(len(future) == len(future_ego) == 30, 'Future sampling length changed')
    ft = np.asarray([(s.time_point.time_us-meta['timestamp_us'])/1e6 for s in future_ego])
    require(np.max(np.abs(ft-np.arange(1,31)/10)) < .03, 'Future sample clock differs from 10 Hz')
    ego_replay = rotate([[s.rear_axle.x-origin.x, s.rear_axle.y-origin.y] for s in future_ego], rot)
    require(np.allclose(ego_replay, arrays['labels'][:, :2], atol=1e-4, rtol=0),
            'Future clock/coordinate gate failed: ego labels do not replay')
    world = np.zeros((len(present), 30, 2), np.float32)
    visible = np.zeros((len(present), 30), bool)
    index = {token: i for i, token in enumerate(meta['agent_tokens'])}
    for step, frame in enumerate(future):
        for obj in frame.tracked_objects:
            if str(obj.track_token) in index:
                i = index[str(obj.track_token)]
                world[i, step] = rotate([obj.center.x-origin.x, obj.center.y-origin.y], rot)
                visible[i, step] = True
    local = np.stack([rotate(y-p[:2], np.pi/2-p[2]) for y,p in zip(world,present)])
    # Missing future slots are zero placeholders, masked and never fed to VAE targets.
    local[~visible] = 0.
    targets = dict(future_local=local.astype(np.float32), future_world=world,
                   visible=visible, complete_vehicle=visible.all(1) & inputs['skill_eligible'],
                   future_times=ft)
    audit = dict(current_vehicle_count=int(inputs['skill_eligible'].sum()),
                 complete_vehicle_targets=int(targets['complete_vehicle'].sum()),
                 history_max_error=float(np.max(np.abs(replay-arrays['pool']))),
                 ego_future_max_error=float(np.max(np.abs(ego_replay-arrays['labels'][:,:2]))))
    return inputs, targets, audit

def prepare(args):
    root = Path(args.output); root.mkdir(parents=True, exist_ok=True)
    c, panel, spec, records = sources(args)
    config = dict(protocol=PROTOCOL, code_sha256=code_hashes(), reference=str(Path(args.reference).resolve()),
                  panel_signature=panel['signature'], model=spec,
                  vae_sha256=sha(spec['vae_weights']), z_stats_sha256=sha(spec['z_stats']),
                  checkpoint_sha256=sha(spec['checkpoint']), data_root=str(Path(args.data_root).resolve()),
                  map_root=str(Path(args.map_root).resolve()), entries=panel['entries'],
                  folds=folds(panel['entries'], 5, 'outer'))
    config['signature'] = digest(config)
    path = root/'protocol.json'
    if path.exists():
        require(read(path) == config, 'Existing pilot has a different code/protocol; preserve it')
    else:
        write(path, config)
    runtime, builder, module = native(spec)
    audits = []
    for j, (e, a, m, d, baseline, result) in enumerate(records):
        sid = e['scene_id']; folder = root/'prepared'/sid; record = folder/'complete.json'
        if record.exists():
            row = read(record)
            require(row['signature'] == config['signature'], 'Scene prepared with different protocol')
            for name, h in row['files'].items():
                require(sha(folder/name) == h, 'Prepared scene corrupted: '+sid+'/'+name)
        else:
            print('Prepare %d/100: %s | fingerprint DB and replay history' % (j+1, sid), flush=True)
            require(sha(e['database']) == panel['selected_database_sha256'][e['database']], 'Source DB changed')
            inp, target, audit = native_tensors(e, a, m, args, runtime, builder, module)
            save_npz(folder/'inputs.npz', **inp)
            save_npz(folder/'targets.npz', **target)
            save_npz(folder/'gains.npz', D=d, J0=np.asarray(baseline))
            row = dict(signature=config['signature'], scene_id=sid, audit=audit,
                       files={name: sha(folder/name) for name in ('inputs.npz','targets.npz','gains.npz')})
            write(record, row)
        audits.append(row)
        print('Prepared %d/100 | %s | current vehicles %d, complete future targets %d' %
              (j+1,sid,row['audit']['current_vehicle_count'],row['audit']['complete_vehicle_targets']), flush=True)
    write(root/'prepared.json', dict(signature=config['signature'], scenes=audits, complete=True))
    print('Preparation complete; no predictor training or downstream inference.', flush=True)

def verified(root):
    root = Path(root); c = read(root/'protocol.json')
    require(c['signature'] == digest({k:v for k,v in c.items() if k!='signature'}), 'Protocol signature changed')
    require(c['protocol'] == PROTOCOL and c['code_sha256'] == code_hashes(), 'Frozen protocol/code changed')
    for name, key in [('vae_weights','vae_sha256'), ('z_stats','z_stats_sha256'),('checkpoint','checkpoint_sha256')]:
        require(sha(c['model'][name]) == c[key], 'Frozen model asset changed: '+name)
    a = read(root/'prepared.json')
    require(a['signature'] == c['signature'] and a['complete'] and len(a['scenes']) == 100, 'Preparation incomplete')
    require(len({s['scene_id'] for s in a['scenes']}) == 100 and
            {s['scene_id'] for s in a['scenes']} == {e['scene_id'] for e in c['entries']},
            'Prepared coverage differs from frozen panel')
    for s in a['scenes']:
        require(s['signature'] == c['signature'] and
                set(s['files']) == {'inputs.npz','targets.npz','gains.npz'}, 'Invalid prepared record')
        for name,h in s['files'].items():
            require(sha(root/'prepared'/s['scene_id']/name) == h, 'Prepared tensor changed')
    require('correction_source' in c, 'Use repair to bind the fixed prepared inputs')
    source = c['correction_source']
    require(sha(root/'ego_velocity_patch.json') == source['patch_sha256'], 'Correction patch changed')
    require(sha(Path(source['previous'])/'protocol.json') == source['previous_protocol_sha256'],
            'Original v1 protocol changed')
    repair = read(root/'repair_audit.json')
    require(repair['signature'] == c['signature'] and repair['scenes'] == 100,
            'Repair audit missing or bound to a different run')
    return c

def scene_inputs(root, sid):
    return load_npz(Path(root)/'prepared'/sid/'inputs.npz')

def scene_targets(root, sid):
    return load_npz(Path(root)/'prepared'/sid/'targets.npz')

def scene_gains(root, sid):
    return load_npz(Path(root)/'prepared'/sid/'gains.npz')
