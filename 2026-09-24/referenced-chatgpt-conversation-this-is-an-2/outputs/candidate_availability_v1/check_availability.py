"""Inventory candidate recordings using history and map inputs, without prediction.

No NuplanDataset/build_mapping/collect_future, checkpoints, gains or probe fitting.
Raw DB metadata queries are read-only. nuPlan may initialize its normal map cache.
"""
import argparse
import ast
from collections import Counter, defaultdict
from contextlib import closing
import hashlib
import inspect
import json
from pathlib import Path
import re
import sqlite3
import sys


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')


def recording(name):
    name = str(name).replace('\\', '/').rsplit('/', 1)[-1]
    if name.endswith('.db'):
        name = name[:-3]
    match = re.fullmatch(r'(\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+)(?:_\d+_\d+)?', name)
    if not match:
        raise ValueError('Unrecognized recording: ' + name)
    return match.group(1)


def db_inventory(path, wanted_types):
    """Read tag inventory and LiDAR-stream time bounds, never future trajectories."""
    with closing(sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True)) as con:
        con.execute('PRAGMA query_only=ON')
        logs = list(con.execute('SELECT logfile FROM log'))
        if len(logs) != 1:
            raise ValueError('Expected exactly one log in ' + str(path))
        tagged = list(con.execute('SELECT s.lidar_pc_token, s.type, l.timestamp, l.lidar_token '
                                 'FROM scenario_tag s JOIN lidar_pc l ON l.token=s.lidar_pc_token'))
        bounds = {bytes(t).hex(): [int(lo), int(hi)] for t, lo, hi in con.execute(
            'SELECT lidar_token, MIN(timestamp), MAX(timestamp) FROM lidar_pc GROUP BY lidar_token')}
    tokens = defaultdict(set)
    info = {}
    for token, typ, stamp, stream in tagged:
        key = bytes(token).hex(); tokens[str(typ)].add(key)
        info[key] = dict(seed_timestamp_us=int(stamp), stream=bytes(stream).hex())
    return dict(database=str(path), logfile=str(logs[0][0]), recording=recording(logs[0][0]),
                unique_tagged_tokens=len(info), tag_token_counts={t: len(v) for t, v in tokens.items()},
                original_type_tokens=len(set().union(*(tokens[t] for t in wanted_types))),
                stream_bounds=bounds), info


def capture_history(wf, scenario):
    """Observe the original function output, without changing what collect_agents sees."""
    import numpy as np
    import torch
    observed = []
    original = wf.sampled_tracked_objects_to_agents

    def capture(*args, **kwargs):
        raw_tokens = set()
        for frame in args[0]:
            for obj in frame.tracked_objects:
                if obj.tracked_object_type in (wf.TrackedObjectType.PEDESTRIAN, wf.TrackedObjectType.VEHICLE, wf.TrackedObjectType.BICYCLE):
                    raw_tokens.add(obj.track_token)
        result = original(*args, **kwargs)
        if not isinstance(result, tuple) or len(result) != 2:
            raise ValueError('Expected audited tensor/token tuple')
        pool, tokens = result
        observed.append((pool.detach().cpu().clone(), list(tokens), len(raw_tokens)))
        return result

    processor = wf.data_processor(scenario, 0)
    wf.sampled_tracked_objects_to_agents = capture
    try:
        baseline = processor.collect_agents()
    finally:
        wf.sampled_tracked_objects_to_agents = original
    if len(observed) != 1:
        raise ValueError('Expected exactly one history extraction call')
    pool, tokens, raw_count = observed[0]
    k = int(wf.config.NUM_AGENTS) - 1
    if k != 18 or len(tokens) != len(pool) or len(set(tokens)) != len(tokens):
        raise ValueError('Unexpected budget or token alignment')
    if tuple(pool.shape[1:]) != (20, 9) or not np.isfinite(pool.numpy()).all():
        raise ValueError('Unexpected/nonfinite history pool')
    distances = (pool[:, :, :2] ** 2).sum(dim=-1)
    distances[(pool[:, :, 0] == 0) & (pool[:, :, 1] == 0)] = 1e8
    order = distances.min(dim=1).values.argsort()
    selected = pool[order][:k].numpy()
    expected_tokens = ['ego'] + [tokens[int(i)] for i in order[:k]]
    baseline = np.asarray(baseline)
    if baseline.shape != (min(k, len(pool)) + 1, 20, 9) or not np.isfinite(baseline).all():
        raise ValueError('Unexpected/nonfinite baseline history')
    if not np.array_equal(baseline[1:], selected) or list(processor.agent_tokens) != expected_tokens:
        raise ValueError('Original baseline and observed pre-TopK pool differ')
    return processor, len(pool), raw_count


def summarize(rows, inventory):
    report = {}
    for g in sorted({d['recording'] for d in inventory}):
        rr = [r for r in rows if r['recording'] == g]
        valid = [r for r in rr if r['status'] == 'inputs_ok']
        bounded = [r for r in valid if r['time_bounds_cover_history_and_future']]
        replaceable = [r for r in bounded if r['N'] > 18]
        anchors = sorted({r['anchor_timestamp_us'] for r in replaceable})
        spaced, last = 0, None
        for stamp in anchors:
            if last is None or stamp - last >= 5_000_000:
                spaced += 1; last = stamp
        report[g] = dict(builder_scenes=len(rr), checked=sum(r['status'] != 'not_checked' for r in rr),
                         inputs_ok=len(valid), errors=sum(r['status'] == 'error' for r in rr),
                         with_time_bounds=len(bounded),
                         N_distribution=dict(Counter('N>18' if r['N'] > 18 else 'N=18' if r['N'] == 18 else 'N<18' for r in bounded)),
                         unique_replaceable_anchors=len(anchors),
                         descriptive_5s_spaced_replaceable_anchors=spaced,
                         replaceable_anchor_span_seconds=(anchors[-1]-anchors[0])/1e6 if anchors else 0,
                         raw_tracks_over_100=sum(r.get('raw_history_type_filtered_tracks', 0)>100 for r in rr),
                         error_stages=dict(Counter(r.get('stage') for r in rr if r['status']=='error')))
    return report


def completion_status(rows):
    if not rows:
        return 'no_builder_scenes_input_checks_not_run'
    return 'complete' if all(r['status'] == 'inputs_ok' for r in rows) else 'incomplete_or_has_errors'


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--project', default='.')
    p.add_argument('--split-audit', required=True)
    p.add_argument('--data-root', required=True)
    p.add_argument('--map-root', required=True)
    p.add_argument('--map-version', default='nuplan-maps-v1.0')
    p.add_argument('--output', default='diagnostic_candidate_availability_v1')
    args = p.parse_args()
    project = Path(args.project).resolve()
    sys.path.insert(0, str(project))
    auditpath = Path(args.split_audit).resolve()
    audit = json.loads(auditpath.read_text(encoding='utf-8'))
    groups = set(audit['candidate_recordings_NOT_CERTIFIED'])
    if len(groups) != 9 or audit['summary']['unreadable_cache_files'] or audit['summary']['unresolved_token_count']:
        raise ValueError('Expected reviewed nine-recording inventory with readable/mapped caches')
    # Pin the reviewed evidence, not an arbitrary candidate list supplied in another file.
    expected_audit = json.loads((Path(__file__).parent / 'protocol.json').read_text(encoding='utf-8'))
    if sha(auditpath) != expected_audit['split_audit_sha256'] or sorted(groups) != expected_audit['recordings']:
        raise ValueError('Split audit differs from reviewed evidence')
    for name in ['Wayformer/wf_dataset.py', 'Wayformer/wayformer_config.py', 'utils/common_utils.py']:
        if sha(project / name) != audit['source_snapshot'][name]['sha256']:
            raise ValueError('Source changed since split audit: ' + name)
    out = Path(args.output).resolve()
    if out.exists():
        raise FileExistsError('Choose a new output directory: ' + str(out))
    from utils.common_utils import get_filter_parameters, get_scenario_map
    from nuplan.planning.scenario_builder.scenario_filter import ScenarioFilter
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_builder import NuPlanScenarioBuilder
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import ScenarioMapping
    from nuplan.planning.utils.multithreading.worker_parallel import SingleMachineParallelExecutor
    import Wayformer.wf_dataset as wf
    import numpy as np
    import torch
    torch.set_num_threads(2)
    if (wf.config.NUM_AGENTS, wf.config.PAST_TIME_HORIZON, wf.config.NUM_PAST_POSES,
            wf.config.FUTURE_TIME_HORIZON, wf.config.NUM_FUTURE_POSES) != (19, 2, 20, 3, 30):
        raise ValueError('Budget/history/future horizon changed from audited pipeline')
    history_source = inspect.getsource(wf.sampled_tracked_objects_to_agents)
    cap_assignments = [node for node in ast.walk(ast.parse(history_source))
                       if isinstance(node, ast.Assign)
                       and any(isinstance(t, ast.Name) and t.id == 'max_agents' for t in node.targets)]
    if len(cap_assignments) != 1 or not isinstance(cap_assignments[0].value, ast.Constant) or cap_assignments[0].value.value != 100:
        raise ValueError('Expected audited max_agents=100 preprocessing; inspect before continuing')
    # Original semantic filters, with sampling quotas disabled for a candidate census.
    selection = ScenarioFilter(*get_filter_parameters(None, None, False))
    wanted_types = selection.scenario_types
    if not wanted_types or selection.remove_invalid_goals is not True or selection.expand_scenarios:
        raise ValueError('Unexpected original filter; do not guess a new population')
    data_root = Path(args.data_root).resolve()
    entries = [d for d in audit['database_inventory'] if d['recording'] in groups]
    dbs, inventory, token_meta = [], [], {}
    for d in entries:
        path = data_root / Path(d['database']).name
        if not path.is_file():
            raise FileNotFoundError(path)
        inv, mapping = db_inventory(path, wanted_types)
        if inv['recording'] != d['recording'] or inv['logfile'] != d['logfile']:
            raise ValueError('DB identity differs from split audit')
        for token, info in mapping.items():
            if token in token_meta:
                raise ValueError('Duplicate tagged token across candidate DBs')
            token_meta[token] = dict(info, recording=inv['recording'], database=path.name,
                                    bounds=inv['stream_bounds'][info['stream']])
        dbs.append(str(path)); inventory.append(inv)
    if {d['recording'] for d in inventory} != groups:
        raise ValueError('Incomplete candidate DB coverage')
    out.mkdir(parents=True)
    protocol = dict(script_sha256=sha(__file__), split_audit_sha256=sha(auditpath),
                    original_scenario_types=wanted_types, semantic_filters='original; remove_invalid_goals=True',
                    sampling='No per-type/total quotas; no shuffled sampling; iteration=0 only',
                    candidate_recordings=sorted(groups), predictor_inference=False, future_trajectory_read=False,
                    history_preprocessor_sha256=hashlib.sha256(inspect.getsource(wf.sampled_tracked_objects_to_agents).encode()).hexdigest(),
                    history_preprocessor_source=history_source,
                    history_utils_file_sha256=sha(inspect.getfile(wf.sampled_tracked_objects_to_agents)),
                    scenario_builder_file_sha256=sha(inspect.getfile(NuPlanScenarioBuilder)),
                    history_seconds=2, future_seconds=3, neighbor_budget=18, prefilter_cap=100,
                    torch_version=torch.__version__, numpy_version=np.__version__)
    write(out / 'protocol.json', protocol); write(out / 'db_inventory.json', inventory)
    print('Candidate recordings:', len(groups), '; original-type tagged tokens:', sum(d['original_type_tokens'] for d in inventory), flush=True)
    print('Building only these DBs with original semantic filters and no sampling quotas.', flush=True)
    builder = NuPlanScenarioBuilder(data_root=str(data_root), map_root=args.map_root, sensor_root=None,
                                   db_files=dbs, map_version=args.map_version,
                                   scenario_mapping=ScenarioMapping(scenario_map=get_scenario_map(), subsample_ratio_override=.5))
    scenes = builder.get_scenarios(selection, SingleMachineParallelExecutor(use_process_pool=False))
    unique = {}
    for sc in sorted(scenes, key=lambda s: (str(s.token), str(s.scenario_type))):
        if str(sc.token) not in token_meta or sc.scenario_type not in wanted_types:
            raise ValueError('Builder returned a scenario outside the declared population')
        unique.setdefault(str(sc.token), sc)
    rows = [dict(scene_id=f'{token}__0', scenario_token=token, iteration=0,
                 recording=token_meta[token]['recording'], scenario_type=str(sc.scenario_type), status='not_checked')
            for token, sc in unique.items()]
    write(out / 'scene_inventory.json', rows)
    print('Unique scenarios after builder filters:', len(rows), flush=True)
    last_error, repeats, interrupted = None, 0, False
    for index, row in enumerate(rows):
        try:
            sc = unique[row['scenario_token']]
            row['stage'] = 'history'
            processor, n, raw_count = capture_history(wf, sc)
            row['N'] = n; row['K'] = 18; row['raw_history_type_filtered_tracks'] = raw_count
            row['stage'] = 'map'
            matrix = np.asarray(processor.get_map_features())
            if matrix.ndim != 3 or matrix.shape[1:] != (20, int(wf.config.GRAPH_HIDDEN_SIZE)) or matrix.size == 0 or not np.isfinite(matrix).all():
                raise ValueError('Invalid/empty map input')
            row['stage'] = 'anchor_time_bounds'
            anchor = int(sc.get_time_point(0).time_us)
            lo, hi = token_meta[row['scenario_token']]['bounds']
            covered = (anchor - int(processor.past_time_horizon * 1e6) >= lo and
                       anchor + int(processor.future_time_horizon * 1e6) <= hi)
            row.update(status='inputs_ok', stage='checked', anchor_timestamp_us=anchor,
                       seed_timestamp_us=token_meta[row['scenario_token']]['seed_timestamp_us'],
                       map_shape=list(matrix.shape), time_bounds_cover_history_and_future=covered)
            last_error, repeats = None, 0
        except Exception as e:
            error = f'{type(e).__name__}: {e}'
            row.update(status='error', error=error)
            repeats = repeats + 1 if error == last_error else 1
            last_error = error
            print(row['scene_id'], error, flush=True)
        except KeyboardInterrupt:
            interrupted = True
            break
        if (index + 1) % 10 == 0:
            write(out / 'scene_inventory.json', rows)
            print(f'Checked {index + 1}/{len(rows)}', flush=True)
        if repeats >= 3:
            print('Stopped after three identical consecutive errors; inspect source/dependencies.', flush=True)
            break
    per_recording = summarize(rows, inventory)
    summary = dict(status=completion_status(rows),
                   candidate_recordings=len(groups), original_type_tagged_tokens=sum(d['original_type_tokens'] for d in inventory),
                   builder_entries=len(scenes), unique_builder_scenes=len(rows), per_recording=per_recording,
                   history_map_and_time_bounds_N_gt18=sum(v['N_distribution'].get('N>18', 0) for v in per_recording.values()),
                   certified_clean_test_recordings=None, interrupted=interrupted,
                   limits=['Input availability inventory only; no test split finalized.',
                           'Time bounds are not validation of future target length/quality; future labels were not read.',
                           'First-seen cap100 and history eligibility remain those of the unchanged original preprocessing.',
                           'Closely spaced scenes are correlated; the 5s count is descriptive, not a final sampling rule.',
                           'No quotas in this census, so counts are not the original 20%-quota validation split.',
                           'Unknown historical VAE/checkpoint/statistics provenance remains unresolved.'])
    write(out / 'scene_inventory.json', rows); write(out / 'availability_summary.json', summary)
    write(out / 'availability_bundle.json', dict(protocol=protocol, db_inventory=inventory, summary=summary, scenes=rows))
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print('Saved:', out / 'availability_bundle.json')
    if summary['status'] != 'complete':
        raise SystemExit(2)


if __name__ == '__main__':
    main()
