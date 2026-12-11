"""Token-aware sidecar extraction, preserving upstream WF tensors and Top19."""
import importlib
import sys
from dataclasses import replace
from pathlib import Path
import numpy as np
from .common import write, read, require, sha, save_npz, digest, load_npz
from .panel import panel


def collect_with_tokens(module, proc):
    """Mirror audited upstream candidate function, add IDs; assert native tensor equality."""
    import torch
    u = importlib.import_module('Wayformer.utils')
    scenario = proc.scenario
    ego = scenario.initial_ego_state.rear_axle
    rot = -ego.heading + np.pi / 2
    observations = [x.tracked_objects for x in scenario.get_past_tracked_objects(
        iteration=0, time_horizon=proc.past_time_horizon, num_samples=proc.num_past_poses)]
    timestamps = list(scenario.get_past_timestamps(iteration=0, time_horizon=proc.past_time_horizon,
                                                  num_samples=proc.num_past_poses))
    flat = [t.time_s - timestamps[0].time_s for t in timestamps]
    types = [u.TrackedObjectType.PEDESTRIAN, u.TrackedObjectType.VEHICLE, u.TrackedObjectType.BICYCLE]
    frames, token_ids = [], {}
    for objects, timestamp in zip(observations, flat):
        frame, token_ids = u.extract_agent_feature(types, objects, token_ids, timestamp)
        frames.append(frame)
    count = min(len(token_ids), 100)  # Preserve upstream cap, audit losses instead of removing it.
    out = torch.ones((count, len(frames), 9), dtype=torch.float32)
    matrix = np.array([[np.cos(rot), -np.sin(rot)], [np.sin(rot), np.cos(rot)]])
    for t, frame in enumerate(frames):
        for row in frame:
            idx = int(row[4].item())
            if idx < count:
                row[0], row[1] = matrix @ np.array([row[0] - ego.x, row[1] - ego.y])
                row[2] = u.wrap_angle(row[2] + rot)
                out[idx, t] = row
    mask = (out[:, -1, 8] >= 1.8) & (out[:, 0, 8] < .5)
    kept = out[mask]
    native = u.sampled_tracked_objects_to_agents(observations, rot, ego.x, ego.y, timestamps)
    require(torch.equal(kept, native), 'Token sidecar reconstruction changed native WF candidates')
    by_id = {index: token for token, index in token_ids.items()}
    tokens = [str(by_id[index]) for index in np.flatnonzero(mask.numpy())]
    dist = (kept[:, :, :2] ** 2).sum(-1)
    pad = (kept[:, :, 0] == 0) & (kept[:, :, 1] == 0)
    dist[pad] = 1e8
    minimum = dist.min(1).values
    order = minimum.argsort()
    sorted_pool = kept[order].numpy()
    sorted_tokens = [tokens[int(index)] for index in order]
    require(torch.equal(kept[order], proc.sort_agents_hist_by_distance(kept)), 'Native sorting differs')
    return sorted_pool, sorted_tokens, minimum[order].numpy(), dict(before_cap=len(token_ids),
                cap=100, after_history_filter=len(tokens), dropped_by_cap=max(0, len(token_ids) - 100))


def scenario_for(entry, c, helpers):
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_builder import NuPlanScenarioBuilder
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import ScenarioMapping
    from nuplan.planning.scenario_builder.scenario_filter import ScenarioFilter
    from nuplan.planning.utils.multithreading.worker_parallel import SingleMachineParallelExecutor
    database = Path(c.get('database_root_override', '') or Path(entry['database']).parent) / Path(entry['database']).name
    require(database.is_file(), 'Original scene database missing: ' + str(database))
    builder = NuPlanScenarioBuilder(data_root=c['data_root'], map_root=c['map_root'], sensor_root=None,
                    db_files=[str(database)], map_version=c['map_version'],
                    scenario_mapping=ScenarioMapping(scenario_map=helpers.get_scenario_map(), subsample_ratio_override=.5))
    original_filter = ScenarioFilter(*helpers.get_filter_parameters(None, None, False))
    f = replace(original_filter, scenario_types=[entry['scenario_type']], scenario_tokens=[entry['scenario_token']],
                num_scenarios_per_type=None, limit_total_scenarios=None, shuffle=False,
                remove_invalid_goals=False)
    result = builder.get_scenarios(f, SingleMachineParallelExecutor(use_process_pool=False))
    matches = [s for s in result if str(s.token) == entry['scenario_token']]
    require(len(matches) == 1, 'Missing or ambiguous scene token; no replacement allowed')
    scenario = matches[0]
    require(int(scenario.get_time_point(0).time_us) == int(entry['timestamp_us']), 'Exact anchor differs; no nearest-time replacement')
    return scenario


def export(c):
    p = panel(c)
    project = Path(c['models']['WF']['project_root']).resolve()
    require('Wayformer' not in sys.modules, 'Run WF extraction in an isolated process')
    sys.path.insert(0, str(project))
    module = importlib.import_module('Wayformer.wf_dataset')
    helpers = importlib.import_module('utils.common_utils')
    require(project in Path(module.__file__).resolve().parents, 'Wrong WF data source')
    require(int(module.config.NUM_AGENTS) == 19, 'WF native budget changed')
    sources = {str(Path(m.__file__).resolve()): sha(m.__file__) for m in
               (module, helpers, importlib.import_module('Wayformer.utils'))}
    rows = []
    for number, entry in enumerate(p['entries'], 1):
        sid = entry['scene_id']
        path = Path(c['wf_pools_root']) / (sid + '.npz')
        contract = digest([p['contract'], sid, sources])
        row = dict(scene_id=sid, scenario_token=entry['scenario_token'], status='failed')
        try:
            if path.with_suffix('.json').exists():
                old = read(path.with_suffix('.json'))
                require(old['export_contract'] == contract and old['npz_sha256'] == sha(path), 'WF existing export changed')
                row.update(status='passed', reused=True, N=old['N'])
            else:
                s = scenario_for(entry, c, helpers)
                proc = module.data_processor(s)
                pool, tokens, dist, cap = collect_with_tokens(module, proc)
                native = proc.collect_agents()
                require(len(pool) >= 19, 'Fewer than19 native WF candidates; audit and stop')
                ego = native[0].copy()
                baseline = np.concatenate([ego[None], pool[:19]])
                require(np.array_equal(baseline, native), 'Native WF no-op tensor differs')
                save_npz(path, pool=pool, ego=ego, matrix=proc.get_map_features(), labels=proc.collect_future(),
                         baseline_agents=native, dist2=dist)
                m = dict(schema=1, scene_id=sid, scenario_token=entry['scenario_token'], timestamp_us=entry['timestamp_us'],
                         iteration=entry['iteration'], agent_tokens=tokens, baseline_tokens=['ego'] + tokens[:19],
                         K=19, N=len(pool), native_order=tokens, native_topk_tensor_equal=True,
                         pipeline_variant='upstream_WF_1ego_plus19', export_contract=contract,
                         npz_sha256=sha(path), cap_audit=cap, source_sha256=sources)
                write(path.with_suffix('.json'), m)
                row.update(status='passed', reused=False, N=len(pool), cap_audit=cap)
        except Exception as exc:
            row['error'] = type(exc).__name__ + ': ' + str(exc)
        rows.append(row)
        write(Path(c['run_root']) / 'audit/WF_scene_export.json', dict(contract=p['contract'],
              requested_scenes=100, processed=len(rows), complete=len(rows) == 100,
              passed=len(rows) == 100 and all(r['status'] == 'passed' for r in rows), rows=rows))
        print('WF scene export %d/100 %s %s' % (number, sid, row['status']), flush=True)
    require(all(r['status'] == 'passed' for r in rows), 'WF export failed; full100 audit retained, no replacements')
