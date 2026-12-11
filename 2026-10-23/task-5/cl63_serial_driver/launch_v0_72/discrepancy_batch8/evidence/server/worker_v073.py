"""CL v0.73 read-only filter worker.  Runs as `python -B -I -c <this source> /dev/stdin` under supervisor.py (PID 1,
Landlock: writable only the namespace's own /tmp, /dev/shm and /dev/null; no product dir).  Parameters come from the
CL73_PARAMS environment variable.  Reads the one batch-8 scene through the same native instance as the dev third
shell (dev_filter_confirm.native_instance: unpatched bound base_dataset c190bd89, frozen AutoBot CONFIG), records
the raw scene facts, the bound MetaDrive get_object_summary of the sdc track, and every per-track input and branch
value of the frozen trajectory_filter as preprocess calls it.  Writes nothing; prints one JSON line to stdout."""
import copy
import hashlib
import inspect
import json
import os
import pickle
import sys
import traceback
from pathlib import Path

sys.dont_write_bytecode = True
P = json.loads(os.environ['CL73_PARAMS'])
OUT = {'schema': 'cl73-readonly-filter-worker-v1', 'pid_in_namespace': os.getpid(), 'errors': {}}


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def stat3(path):
    s = os.stat(path)
    return [s.st_ino, s.st_size, s.st_mtime_ns]


def f(x):
    """A float exactly as stored: shortest repr and hex of the double it converts to."""
    x = float(x)
    return {'repr': repr(x), 'hex': x.hex()}


def plain(x):
    try:
        import numpy as np
        if isinstance(x, np.generic):
            return {'numpy_type': type(x).__name__, 'value': f(x) if isinstance(x, np.floating) else x.item()}
    except ImportError:
        pass
    if isinstance(x, float):
        return f(x)
    if isinstance(x, (int, str, bool)) or x is None:
        return x
    return {'type': type(x).__name__, 'repr': repr(x)[:300]}


def guarded(name, fn):
    try:
        OUT[name] = fn()
        return OUT[name]
    except BaseException:
        OUT['errors'][name] = traceback.format_exc()[-4000:]
        return None


def files_ok():
    rows = []
    for item in P['files']:
        before = stat3(item['path'])
        digest = sha_file(item['path'])
        rows.append({'label': item['label'], 'path': item['path'], 'expected': item['sha256'], 'sha256': digest,
                     'match': digest == item['sha256'], 'stable': before == stat3(item['path'])})
    return rows


def array_facts(a):
    import numpy as np
    a = np.asarray(a)
    return {'dtype': str(a.dtype), 'shape': list(a.shape)}


def scene_facts(scenario, sdc):
    import numpy as np
    md = scenario['metadata']
    out = {'metadata_keys': sorted(str(k) for k in md.keys()), 'sdc_id': str(md['sdc_id']),
           'scenario_id': str(md.get('scenario_id')), 'has_tracks_to_predict': 'tracks_to_predict' in md,
           'tracks_to_predict': repr(md.get('tracks_to_predict'))[:2000],
           'scalars': {str(k): plain(v) for k, v in md.items() if isinstance(v, (int, float, str, bool, np.generic))},
           'ts': [f(t) for t in md['ts']] if 'ts' in md else None, 'ts_len': len(md['ts']) if 'ts' in md else None,
           'top_level_keys': sorted(str(k) for k in scenario.keys()), 'length': plain(scenario.get('length'))}
    tracks = scenario['tracks']
    summary = md['object_summary']
    out['track_ids_in_tracks_order'] = [str(k) for k in tracks]
    out['track_ids_in_object_summary_order'] = [str(k) for k in summary]
    out['same_order'] = out['track_ids_in_tracks_order'] == out['track_ids_in_object_summary_order']
    ego = tracks[sdc]
    st = ego['state']
    out['ego'] = {'type': str(ego['type']), 'track_keys': sorted(str(k) for k in ego.keys()),
                  'state_arrays': {str(k): array_facts(v) for k, v in st.items()},
                  'position': [[f(c) for c in row] for row in np.asarray(st['position'])],
                  'valid': [plain(v) for v in np.asarray(st['valid']).reshape(-1)],
                  'metadata': {str(k): plain(v) for k, v in (ego.get('metadata') or {}).items()},
                  'stored_object_summary': {str(k): plain(v) for k, v in summary[sdc].items()}}
    return out


def summaries(scenario, sdc):
    import numpy as np
    import metadrive.scenario.scenario_description as SDm
    SD = SDm.ScenarioDescription
    out = {'module_file': SDm.__file__, 'module_sha256': sha_file(SDm.__file__), 'expected_sha256': P['metadrive_sha256']}
    out['module_match'] = out['module_sha256'] == P['metadrive_sha256']
    lines, start = inspect.getsourcelines(SD.get_object_summary)
    out['get_object_summary_source'] = {'first_line': start, 'lines': len(lines),
                                        'sha256': hashlib.sha256(''.join(lines).encode()).hexdigest()}
    ego = scenario['tracks'][sdc]
    rec = SD.get_object_summary(copy.deepcopy(ego), sdc)
    out['ego_recomputed'] = {str(k): plain(v) for k, v in rec.items()}
    ego64 = copy.deepcopy(ego)
    ego64['state']['position'] = np.asarray(ego64['state']['position'], dtype=np.float64)
    out['ego_recomputed_on_float64_copy_supplementary'] = {str(k): plain(v) for k, v in SD.get_object_summary(ego64, sdc).items()}
    stored = scenario['metadata']['object_summary']
    diffs = []
    for k, track in scenario['tracks'].items():
        r = SD.get_object_summary(copy.deepcopy(track), k)
        s = stored.get(k)
        fields = {}
        for key in ('type', 'track_length', 'valid_length', 'moving_distance'):
            a, b = (s or {}).get(key), r.get(key)
            if key == 'moving_distance' and a is not None and b is not None:
                same = float(a) == float(b)
            else:
                same = a == b
            if not same:
                fields[key] = {'stored': plain(a), 'recomputed': plain(b)}
        if fields:
            diffs.append({'track_id': str(k), 'fields': fields})
    out['stored_vs_recomputed_all_tracks'] = {'tracks': len(scenario['tracks']), 'tracks_with_any_difference': len(diffs),
                                              'differences': diffs[:200]}
    return out


def filter_capture(ds, scenario, sdc):
    import numpy as np
    base = sys.modules[type(ds).trajectory_filter.__module__]
    frozen = type(ds).trajectory_filter
    lines, start = inspect.getsourcelines(frozen)
    out = {'filter_module': type(ds).trajectory_filter.__module__, 'module_file': base.__file__,
           'module_sha256': sha_file(base.__file__),
           'filter_source': {'first_line': start, 'last_line': start + len(lines) - 1,
                             'sha256': hashlib.sha256(''.join(lines).encode()).hexdigest()},
           'config': {k: plain(ds.config[k]) for k in ('past_len', 'future_len', 'trajectory_sample_interval',
                                                      'only_train_on_ego', 'object_type') if k in ds.config} }
    out['config']['object_type'] = [str(x) for x in ds.config.get('object_type', [])]
    captured = {}

    def observed(data):
        trajs = data['track_infos']['trajs']
        cur = int(data['current_time_index'])
        ids = list(data['track_infos']['object_id'])
        captured['current_time_index'] = cur
        captured['trajs'] = array_facts(trajs)
        captured['object_id_order_matches_summary'] = ids == [k for k in data['object_summary']]
        rows = []
        for idx, (k, v) in enumerate(data['object_summary'].items()):
            typ = v['type']
            ratio = v['valid_length'] / v['track_length']
            dist = v['moving_distance']
            val = trajs[idx, cur, -1]
            branches = {'type_not_in_VEHICLE_PEDESTRIAN_CYCLIST': typ not in ['VEHICLE', 'PEDESTRIAN', 'CYCLIST'],
                        'valid_ratio_lt_0_5': bool(ratio < 0.5),
                        'moving_distance_lt_2_0_and_VEHICLE': bool(dist < 2.0 and typ == 'VEHICLE'),
                        'not_valid_at_current_idx': bool(not (val > 0))}
            first = next((b for b, hit in branches.items() if hit), None)
            rows.append({'enum_index': idx, 'track_id': str(k), 'trajs_row_object_id': str(ids[idx]),
                         'type': str(typ), 'valid_length': plain(v['valid_length']),
                         'track_length': plain(v['track_length']), 'valid_ratio': f(ratio),
                         'moving_distance': plain(dist), 'valid_at_current_idx': plain(val),
                         'branches_in_filter_order': branches, 'first_exclusion_branch': first,
                         'predicted_selected': first is None})
        captured['rows'] = rows
        result = frozen(ds, data)
        captured['returned'] = {str(k): {'track_index': int(r['track_index']), 'object_type': str(r['object_type'])}
                                for k, r in result.items()}
        return result

    work = copy.deepcopy(scenario)
    ds.trajectory_filter = observed
    try:
        ret = ds.preprocess(work)
        ttp = ret['tracks_to_predict']
        ids = list(ret['track_infos']['object_id'])
        out['preprocess_tracks_to_predict'] = {'track_ids': [str(ids[i]) for i in ttp['track_index']],
                                               'object_type': [plain(t) for t in ttp['object_type']]}
        out['preprocess_error'] = None
    except BaseException:
        out['preprocess_error'] = traceback.format_exc()[-4000:]
    finally:
        del ds.trajectory_filter
    out['filter_invoked'] = 'rows' in captured
    out['captured'] = captured
    if 'returned' in captured:
        sel = sorted(captured['returned'])
        out['filter_returned_ids'] = sel
        out['filter_returned_vehicle_ids'] = sorted(k for k, r in captured['returned'].items() if r['object_type'] == 'VEHICLE')
        out['ego_selected'] = sdc in captured['returned']
        out['branch_prediction_matches_return'] = sorted(r['track_id'] for r in captured['rows'] if r['predicted_selected']) == sel
    return out


def main():
    rows = guarded('files', files_ok)
    if not rows or not all(r['match'] and r['stable'] for r in rows):
        print(json.dumps(OUT, sort_keys=True), flush=True)
        return 3
    sys.path.insert(0, P['code_dir'])
    import dev_filter_confirm as DF
    ds, read_scenario = DF.native_instance(P['native'])
    OUT['native_instance'] = {'dev_filter_confirm_file': DF.__file__, 'sha256': sha_file(DF.__file__)}
    mapping = pickle.loads(open(P['mapping_path'], 'rb').read())
    name, root = P['export_name'], P['scenario_root']
    rel = mapping[name]
    full = os.path.normpath(os.path.join(root, rel, name))
    OUT['scene_path'] = {'mapping_rel': rel, 'normalized': full, 'expected': P['scene_path'],
                         'match': full == P['scene_path'], 'link_free': os.path.realpath(full) == full}
    if not (OUT['scene_path']['match'] and OUT['scene_path']['link_free']):
        print(json.dumps(OUT, sort_keys=True), flush=True)
        return 4
    before = stat3(full)
    scenario = read_scenario(root, {name: rel}, name)
    OUT['scene_read'] = {'stat_before': before, 'stat_after': stat3(full), 'sha256_after': sha_file(full),
                         'reader': '%s.%s' % (read_scenario.__module__, read_scenario.__name__)}
    sdc = str(scenario['metadata']['sdc_id'])
    guarded('scene', lambda: scene_facts(scenario, sdc))
    guarded('object_summary', lambda: summaries(scenario, sdc))
    guarded('filter', lambda: filter_capture(ds, scenario, sdc))
    # confirm_scene compares Path(root)/rel/name textually; the mapping dir may hold '..', so pass that same join
    joined = (Path(root) / rel / name).as_posix()
    scene = {'export_name': name, 'mapping_dir': rel, 'path': joined, 'sha256': P['scene_sha256'],
             'scenario_id': P['scenario_id'], 'sdc_id': sdc}
    guarded('dev_filter_confirm_crosscheck', lambda: DF.confirm_scene(ds, read_scenario, root, scene))
    OUT['scene_stat_end'] = stat3(full)
    print(json.dumps(OUT, sort_keys=True), flush=True)
    return 0


if __name__ == '__main__':
    try:
        code = main()
    except BaseException:
        OUT['errors']['main'] = traceback.format_exc()[-4000:]
        print(json.dumps(OUT, sort_keys=True), flush=True)
        code = 2
    raise SystemExit(code)
