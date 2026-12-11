#!/usr/bin/env python3
"""CL447 supplement 12: read-only characterisation of the selection differences between the two batch 0001 products.

Frozen before the run.  Changes nothing in the data, the code or the products; writes only into <out dir>.

Sort keys are obtained from the unchanged native code (base_dataset.py c190bd89) on the mirrored train scenes: preprocess,
get_interested_agents, get_agent_data, get_map_data are called as process() calls them, and numpy.argsort as seen by that
module is observed (arguments and result recorded, behaviour unchanged).  get_agent_data receives zeros in place of the
future (the sort key at line 621-624 does not use it); no future dataset of either H5 is read.

CHECKS (any failure -> exit 1, outputs kept, stop and report):
  C0 identities: base_dataset, reference product, candidate 0.h5, compare_v1.json, read config, manifest, mapping SHAs
  C1 the counts found again from provenance and H5 equal compare_v1.json (set differs / order differs / map differs)
     and the set-differs count is 570, the map count 414 as dispatched
  C2 every scene SHA equals the manifest; only the argsorts of lines 624 and 788 occur; every group is covered once
  C3 the observed order reproduces the candidate provenance for every group (fidelity of the recomputation)
  C4 for every swapped agent the frame-21 validity in the product holding it equals the validity behind the observed key
  C5 for every map-differing record the keys recomputed from the candidate product equal the observed keys, position by position
FINDINGS (reported, never judged): who was swapped, validity, keys, where ties are, cutoff ties in the whole batch.

NOT examined: other batches, futures, any dataset other than obj_trajs / _pos / _last_pos / _mask / map_polylines / _mask.
argv: <mirror of /mnt/disk1> <reference product> <compare_v1.json> <reference receipt> <out dir>
"""
import collections
import contextlib
import csv
import hashlib
import io
import json
import pickle
import sys
import types
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
BASE_SHA = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
COMPARE_SHA = 'c84d20f961a678033d06b92cbb377efca96b2ded67375d209100112e639074dd'
INVALID = 1e10
AGENT_LINE, MAP_LINE = 624, 788
CURRENT = 20  # frame 21 = last history frame


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def map_keys(polylines, mask, offset):
    """base_dataset.py lines 784-787 applied to stored rows (float32 xy and bool mask are stored unchanged)."""
    xy = polylines[:, :, 0:2].astype(np.float32) - np.reshape(offset, (1, 1, 2))
    m = mask.astype(np.int32)
    d = np.linalg.norm(xy, axis=-1).sum(-1) / np.clip(m.sum(axis=-1).astype(float), a_min=1.0, a_max=None)
    d[m.sum(-1) == 0] = INVALID
    return d


def cutoff(keys, k):
    """State of the cutoff: values on both sides of it, how many share the boundary value, how many of those are kept."""
    n = len(keys)
    if n <= k:
        return {'n': n, 'truncates': False, 'tie': False, 'value': None, 'next': None, 'tie_size': 0, 'tie_kept': 0}
    s = np.sort(keys)
    v = float(s[k - 1])
    return {'n': n, 'truncates': True, 'tie': bool(s[k - 1] == s[k]), 'value': v, 'next': float(s[k]),
            'tie_size': int((keys == v).sum()), 'tie_kept': int((s[:k] == v).sum())}


def finite_tie(keys):
    s = np.sort(keys[keys != INVALID])
    return bool((s[1:] == s[:-1]).any())


class ObservedNumpy:
    """numpy as base_dataset sees it, with argsort observed."""

    def __init__(self):
        self.calls = []

    def __getattr__(self, name):
        return getattr(np, name)

    def argsort(self, a, *args, **kwargs):
        out = np.argsort(a, *args, **kwargs)
        self.calls.append((sys._getframe(1).f_lineno, np.array(a, copy=True), np.array(out, copy=True)))
        return out


def load_native(mirror, plan):
    root = mirror / Path(plan['unitraj_root']).relative_to('/mnt/disk1')
    sys.path.insert(0, str(root))
    for name, path in (('unitraj', root / 'unitraj'), ('unitraj.datasets', root / 'unitraj/datasets')):
        m = types.ModuleType(name)
        m.__path__, m.__package__ = [str(path)], name
        sys.modules[name] = m
    import unitraj.datasets.base_dataset as base
    from unitraj.datasets.wayformer_dataset import WayformerDataset
    from omegaconf import OmegaConf
    cfg = json.loads((mirror / Path(plan['read_config']['path']).relative_to('/mnt/disk1')).read_bytes())
    ds = WayformerDataset.__new__(WayformerDataset)
    ds.config, ds.is_validation, ds.starting_frame = OmegaConf.create(cfg), False, 0
    return base, ds, cfg, root


def scene_keys(base, ds, observed, root, mapping, name):
    """One scene -> (error or None, per-centre list of dict(ids, keys, valid, top, map_keys, map_top, ...))."""
    del observed.calls[:]
    real, base.np = base.np, observed
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            info = ds.preprocess(base.read_scenario(str(root), mapping, name))
            ti = info['track_infos']
            cur = info['current_time_index']
            ts = np.array(info['timestamps_seconds'][:cur + 1], dtype=np.float32)
            full = ti['trajs']
            past = full[:, :cur + 1]
            types_ = np.array(ti['object_type'])
            centres, idx = ds.get_interested_agents(
                track_index_to_predict=np.array(info['tracks_to_predict']['track_index']),
                obj_trajs_full=full, current_time_index=cur, obj_types=types_, scene_id=info['scenario_id'])
            if centres is None:
                return None, []
            ds.get_agent_data(center_objects=centres, obj_trajs_past=past,
                              obj_trajs_future=np.zeros_like(full[:, cur + 1:]), track_index_to_predict=idx,
                              sdc_track_index=info['sdc_track_index'], timestamps=ts, obj_types=types_)
            if len(info['map_infos']['all_polylines']) == 0:
                info['map_infos']['all_polylines'] = np.zeros((2, 7), dtype=np.float32)
            ds.get_map_data(center_objects=centres, map_infos=info['map_infos'])
    except Exception as exc:
        return '%s: %s' % (type(exc).__name__, exc), []
    finally:
        base.np = real
    lines = [c[0] for c in observed.calls]
    agent = [c for c in observed.calls if c[0] == AGENT_LINE]
    roads = [c for c in observed.calls if c[0] == MAP_LINE]
    if len(agent) != 1 or len(roads) > 1 or len(agent) + len(roads) != len(lines):
        return 'unexpected argsort lines %s' % lines, []
    kept = np.nonzero(np.logical_not(past[:, :, -1].sum(axis=-1) == 0))[0]  # line 607
    _, akeys, aorder = agent[0]
    if akeys.shape[1] != len(kept):
        return 'candidate count differs', []
    ids = [str(ti['object_id'][i]) for i in kept]
    valid = past[kept, -1, -1] != 0
    frames = (past[kept, :, -1] != 0)
    out = []
    for c in range(akeys.shape[0]):
        row = {'ids': ids, 'keys': akeys[c], 'key_dtype': akeys.dtype.str, 'valid': valid, 'frames': frames,
               'types': types_[kept], 'top': aorder[c, :ds.config['max_num_agents']], 'map_keys': None, 'map_top': None}
        if roads:
            row['map_keys'], row['map_top'] = roads[0][1][c], roads[0][2][c, :ds.config['max_num_roads']]
        out.append(row)
    return None, out


def main(argv):
    mirror, ref, cmp_path, rec_path, out = Path(argv[1]), Path(argv[2]), Path(argv[3]), Path(argv[4]), Path(argv[5])
    here = lambda p: mirror / Path(p).relative_to('/mnt/disk1')
    script_sha = sha_file(__file__)
    out.mkdir()
    failures = []

    def check(name, ok, **info):
        if not ok and len(failures) < 1000:
            failures.append({'check': name, **info})
        return ok

    plan = json.loads((mirror / 'thsxw/cl447_wayformer_h5/runtime/train-s02-batch-0001/attempt-2/plan_write.json').read_bytes())['writer']
    receipt = json.loads(rec_path.read_bytes())
    cand = here(plan['output_root'])
    gate = json.loads((cand / 'gate_report.json').read_bytes())
    compared = json.loads(cmp_path.read_bytes())
    base_path = here(plan['unitraj_root']) / 'unitraj/datasets/base_dataset.py'
    identities = {
        'base_dataset.py': (sha_file(base_path), BASE_SHA),
        'compare_v1.json': (sha_file(cmp_path), COMPARE_SHA),
        'reference 0.h5': (sha_file(ref / '0.h5'), receipt['writer']['h5']['sha256']),
        'reference provenance.jsonl': (sha_file(ref / 'provenance.jsonl'), receipt['file_sha256']['provenance.jsonl']),
        'candidate 0.h5': (sha_file(cand / '0.h5'), gate['h5']['sha256'])}
    for key in ('read_config', 'scene_manifest', 'dataset_mapping'):
        identities[key] = (sha_file(here(plan[key]['path'])), plan[key]['sha256'])
    for name, (got, want) in identities.items():
        check('C0', got == want, item=name, got=got, want=want)
    if failures:
        (out / 'summary.json').write_text(json.dumps({'status': 'STOP', 'failures': failures}, indent=1))
        return 1

    import h5py
    base, ds, cfg, _ = load_native(mirror, plan)
    observed = ObservedNumpy()
    k_agents, k_roads = cfg['max_num_agents'], cfg['max_num_roads']
    offset = cfg['center_offset_of_map']
    manifest = json.loads(here(plan['scene_manifest']['path']).read_bytes())['scenes']
    mapping = pickle.loads(here(plan['dataset_mapping']['path']).read_bytes())
    scenario_root = here(plan['scenario_root'])
    pr = {r['group_name']: r for r in map(json.loads, (ref / 'provenance.jsonl').read_text().splitlines())}
    pc = {r['group_name']: r for r in map(json.loads, (cand / 'provenance.jsonl').read_text().splitlines())}
    check('C1', set(pr) == set(pc), item='provenance group sets')

    n = collections.Counter()
    f = collections.Counter()                 # findings (counts)
    changed_values = collections.Counter()    # agent key values at changed positions
    swap_agents = collections.Counter()
    swap_records = collections.defaultdict(set)
    map_values = collections.Counter()
    map_columns = collections.Counter()
    map_column_sets = collections.Counter()
    dtypes = collections.Counter()
    extreme = {'min_gap_at_cutoff_both_valid': None, 'map_min_gap_at_cutoff_both_finite': None}
    scene_errors, seen = [], set()
    per_record = open(out / 'set_diff_records.jsonl', 'x', encoding='utf-8')
    per_agent_file = open(out / 'set_diff_agents.csv', 'x', encoding='utf-8', newline='')
    per_agent = csv.writer(per_agent_file, lineterminator='\n')
    per_agent.writerow(['group', 'scenario_id', 'center_objects_id', 'only_in', 'agent_id', 'slot', 'valid_at_frame21',
                        'sort_key', 'sort_key_hex', 'is_1e10', 'same_key_candidates', 'valid_history_frames',
                        'last_valid_frame', 'object_type_code'])
    order_file = open(out / 'order_diff_records.jsonl', 'x', encoding='utf-8')
    map_file = open(out / 'map_diff_records.jsonl', 'x', encoding='utf-8')

    with h5py.File(ref / '0.h5', 'r') as fr, h5py.File(cand / '0.h5', 'r') as fc:
        for cnt, scene in enumerate(manifest):
            check('C2', sha_file(here(scene['path'])) == scene['sha256'], item=scene['export_name'])
            error, rows = scene_keys(base, ds, observed, scenario_root, mapping, scene['export_name'])
            if error:
                scene_errors.append([scene['export_name'], error])
                continue
            for c, row in enumerate(rows):
                g = '%s_sample-0-%d-%d' % (plan['batch_id'], cnt, c)
                if not check('C2', g in pr and g in pc and g not in seen, item='group', group=g):
                    continue
                seen.add(g)
                ids, keys, top = row['ids'], row['keys'], row['top']
                pos = {a: i for i, a in enumerate(ids)}
                sr, sc = pr[g]['slot_object_ids'], pc[g]['slot_object_ids']
                recomputed = [ids[i] for i in top] + [None] * (k_agents - len(top))
                check('C3', recomputed == sc, group=g)
                dtypes[row['key_dtype']] += 1

                # whole-batch facts about ties and the cutoff
                cut = cutoff(keys, k_agents)
                f['records'] += 1
                f['records_truncating'] += cut['truncates']
                f['records_candidates_gt_K_valid_gt_K'] += int(row['valid'].sum()) > k_agents
                f['records_candidates_gt_K_valid_le_K'] += cut['truncates'] and int(row['valid'].sum()) <= k_agents
                f['records_cutoff_tie'] += cut['tie']
                f['records_cutoff_tie_at_1e10'] += cut['tie'] and cut['value'] == INVALID
                f['records_cutoff_tie_at_finite'] += cut['tie'] and cut['value'] != INVALID
                f['records_any_finite_tie_among_candidates'] += finite_tie(keys)
                f['records_valid_candidate_with_key_1e10'] += bool((keys[row['valid']] == INVALID).any())
                if cut['truncates'] and cut['next'] < INVALID:
                    gap = cut['next'] - cut['value']
                    old = extreme['min_gap_at_cutoff_both_valid']
                    if old is None or gap < old['gap_m']:
                        extreme['min_gap_at_cutoff_both_valid'] = {'gap_m': gap, 'group': g, 'value': cut['value'], 'next': cut['next']}
                kr = [float(keys[pos[a]]) if a in pos else None for a in sr]
                seq = [v for v in kr if v is not None]
                f['reference_order_not_ascending_in_keys'] += any(b < a for a, b in zip(seq, seq[1:]))
                f['reference_selected_key_multiset_differs'] += sorted(seq) != sorted(float(keys[i]) for i in top)
                f['reference_agent_not_a_candidate'] += any(a is not None and a not in pos for a in sr)
                valid_ids = {a for a, v in zip(ids, row['valid']) if v}
                f['records_selected_valid_set_differs'] += (valid_ids & set(sr)) != (valid_ids & set(sc))
                f['records_valid_agent_slot_differs'] += any(a != b and (a in valid_ids or b in valid_ids) for a, b in zip(sr, sc))

                hr, hc = fr[g], fc[g]
                if sr != sc:
                    n['slots_differ'] += 1
                    only_r = [a for a in sr if a is not None and a not in sc]
                    only_c = [a for a in sc if a is not None and a not in sr]
                    set_differs = bool(only_r or only_c)
                    n['set_differs' if set_differs else 'order_differs'] += 1
                    kind = 'set' if set_differs else 'order'
                    arr = {k: (hr[k][()], hc[k][()]) for k in ('obj_trajs', 'obj_trajs_pos', 'obj_trajs_last_pos', 'obj_trajs_mask')}
                    for a in set(sr) & set(sc):
                        if a is None:
                            continue
                        i, j = sr.index(a), sc.index(a)
                        f['common_agents_compared_by_id'] += 1
                        f['common_agents_rows_differ_by_id'] += any(x[i].tobytes() != y[j].tobytes() for x, y in arr.values())
                    changed = [i for i in range(k_agents) if sr[i] != sc[i]]
                    positions = []
                    for i in changed:
                        a = float(keys[pos[sr[i]]]) if sr[i] in pos else None
                        b = float(keys[pos[sc[i]]]) if sc[i] in pos else None
                        f[kind + ':changed_positions'] += 1
                        f[kind + ':changed_positions_same_key'] += a is not None and a == b
                        f[kind + ':changed_positions_both_1e10'] += a == b == INVALID
                        f[kind + ':changed_positions_empty_slot'] += a is None or b is None
                        changed_values['%s:%r|%r' % (kind, a, b) if (a != b) else '%s:%r' % (kind, a)] += 1
                        positions.append({'slot': i, 'reference_id': sr[i], 'candidate_id': sc[i], 'reference_key': a, 'candidate_key': b})
                    f[kind + ':records_all_changed_positions_1e10'] += all(p['reference_key'] == p['candidate_key'] == INVALID for p in positions)
                    record = {'group': g, 'scenario_id': pr[g]['scenario_id'], 'center_objects_id': pr[g]['center_objects_id'],
                              'cutoff': cut, 'candidates': len(ids), 'valid_at_frame21': int(row['valid'].sum()),
                              'changed_positions': positions}
                    if set_differs:
                        record.update(only_reference=[], only_candidate=[])
                        for side, agents, slots, which in (('reference', only_r, sr, 0), ('candidate', only_c, sc, 1)):
                            for a in agents:
                                slot = slots.index(a)
                                mask = arr['obj_trajs_mask'][which][slot]
                                v_product = bool(mask[CURRENT])
                                if not check('C4', a in pos, group=g, agent=a, item='not a candidate'):
                                    continue
                                i = pos[a]
                                key = float(keys[i])
                                check('C4', v_product == bool(row['valid'][i]) and (v_product or key == INVALID), group=g, agent=a)
                                last = np.nonzero(mask)[0]
                                info = {'id': a, 'slot': slot, 'valid_at_frame21': v_product, 'key': key,
                                        'valid_history_frames': int(mask.sum()), 'last_valid_frame': int(last[-1]) + 1 if len(last) else None,
                                        'last_pos_distance_m': float(np.linalg.norm(arr['obj_trajs_last_pos'][which][slot, :2].astype(np.float64)))}
                                record['only_' + side].append(info)
                                per_agent.writerow([g, pr[g]['scenario_id'], pr[g]['center_objects_id'], side, a, slot, int(v_product),
                                                    repr(key), key.hex(), int(key == INVALID), int((keys == key).sum()),
                                                    info['valid_history_frames'], info['last_valid_frame'], int(row['types'][i])])
                                swap_agents['total'] += 1
                                swap_agents['side:' + side] += 1
                                label = 'valid_at_frame21' if v_product else 'invalid_at_frame21'
                                swap_agents[label] += 1
                                swap_records[label].add(g)
                                swap_agents['key_1e10' if key == INVALID else 'key_other'] += 1
                                swap_agents['some_valid_history' if last.size else 'no_valid_history'] += 1
                                swap_agents['valid_history_frames=%d' % info['valid_history_frames']] += 1
                                if not v_product:
                                    d = info['last_pos_distance_m']
                                    band = '<10' if d < 10 else '10-30' if d < 30 else '30-50' if d < 50 else '50-100' if d < 100 else '>=100'
                                    swap_agents['last_seen_distance_m:' + band] += 1
                        f['set:cutoff_tie_at_1e10'] += cut['tie'] and cut['value'] == INVALID
                        f['set:only_counts_equal'] += len(only_r) == len(only_c)
                        per_record.write(json.dumps(record, sort_keys=True) + '\n')
                    else:
                        order_file.write(json.dumps(record, sort_keys=True) + '\n')

                # map: which records differ (from the products), and at which key values
                mr, mc = hr['map_polylines'][()], hc['map_polylines'][()]
                mk = row['map_keys']
                if mk is not None:
                    mcut = cutoff(mk, k_roads)
                    f['map:records_truncating'] += mcut['truncates']
                    f['map:records_cutoff_tie'] += mcut['tie']
                    f['map:records_cutoff_tie_at_1e10'] += mcut['tie'] and mcut['value'] == INVALID
                    f['map:records_cutoff_tie_at_finite'] += mcut['tie'] and mcut['value'] != INVALID
                    f['map:records_any_finite_tie_among_candidates'] += finite_tie(mk)
                    if mcut['truncates'] and mcut['next'] < INVALID:
                        gap = mcut['next'] - mcut['value']
                        old = extreme['map_min_gap_at_cutoff_both_finite']
                        if old is None or gap < old['gap']:
                            extreme['map_min_gap_at_cutoff_both_finite'] = {'gap': gap, 'group': g}
                if mr.tobytes() != mc.tobytes():
                    n['map_differs'] += 1
                    mask_r, mask_c = hr['map_polylines_mask'][()], hc['map_polylines_mask'][()]
                    dr, dc = map_keys(mr, mask_r, offset), map_keys(mc, mask_c, offset)
                    if check('C5', mk is not None, group=g):
                        want = mk[row['map_top']]
                        check('C5', np.array_equal(dc[:len(want)], want), group=g)
                    positions = []
                    for i in range(mr.shape[0]):
                        if mr[i].tobytes() == mc[i].tobytes():
                            continue
                        a, b = float(dr[i]), float(dc[i])
                        f['map:changed_positions'] += 1
                        f['map:changed_positions_same_key'] += a == b
                        f['map:changed_positions_key_1e10'] += a == b == INVALID
                        f['map:changed_positions_finite_tie'] += a == b != INVALID
                        geometry_same = mr[i, :, :2].tobytes() == mc[i, :, :2].tobytes() and mask_r[i].tobytes() == mask_c[i].tobytes()
                        f['map:changed_positions_same_xy_and_mask'] += geometry_same
                        cols = np.nonzero((mr[i] != mc[i]).any(axis=0))[0].tolist()
                        for col in cols:
                            map_columns[col] += 1
                        map_column_sets[','.join(map(str, cols))] += 1
                        map_values[repr(a) if a == b else '%r|%r' % (a, b)] += 1
                        positions.append({'slot': i, 'reference_key': a, 'candidate_key': b, 'same_key': a == b,
                                          'same_key_slots_in_reference': int((dr == a).sum()), 'same_xy_and_mask': geometry_same,
                                          'differing_columns': cols})
                    f['map:records_all_changed_positions_tied'] += all(p['same_key'] for p in positions)
                    f['map:records_all_changed_positions_finite'] += all(p['reference_key'] != INVALID and p['candidate_key'] != INVALID for p in positions)
                    f['map:records_key_sequence_identical'] += bool(np.array_equal(dr, dc))
                    map_file.write(json.dumps({'group': g, 'changed_positions': positions,
                                               'tied_values': sorted({p['reference_key'] for p in positions if p['same_key']})},
                                              sort_keys=True) + '\n')
    for handle in (per_record, per_agent_file, order_file, map_file):
        handle.close()

    check('C2', seen == set(pr), item='coverage', covered=len(seen), expected=len(pr), scene_errors=len(scene_errors))
    old = compared['P1_provenance']['descriptive']
    check('C1', n['set_differs'] == old['slots_other_set'] == 570, item='set differs', got=n['set_differs'])
    check('C1', n['order_differs'] == old['slots_same_set_other_order'], item='order differs', got=n['order_differs'])
    check('C1', n['slots_differ'] == old['records_differ'], item='slots differ', got=n['slots_differ'])
    check('C1', n['map_differs'] == compared['H_h5']['per_dataset']['map_polylines']['records_differ'] == 414,
          item='map differs', got=n['map_differs'])
    check('C0', sha_file(__file__) == script_sha, item='script changed during the run')
    numeric = lambda k: float(k.split('|')[0])
    finite = [numeric(k) for k in map_values if numeric(k) != INVALID]
    summary = {
        'schema': 'cl447-s12-characterise-v1', 'script_sha256': script_sha, 'status': 'STOP' if failures else 'CHECKS_PASS',
        'identities': {k: {'sha256': v[0], 'expected': v[1]} for k, v in identities.items()},
        'scope': {'scenes': len(manifest), 'scenes_hashed': len(manifest), 'groups_covered': len(seen),
                  'groups_expected': len(pr), 'scene_errors': scene_errors, 'K_agents': k_agents, 'K_roads': k_roads},
        'failures': failures, 'counts': dict(n), 'findings': {k: int(v) for k, v in sorted(f.items())},
        'agent_key_dtypes': dict(dtypes), 'swapped_agents': dict(sorted(swap_agents.items())),
        'swapped_agents_records': {k: len(v) for k, v in sorted(swap_records.items())},
        'agent_changed_position_values': dict(changed_values.most_common()),
        'map_tied_values': {'distinct': len(map_values), 'finite_distinct': len(finite),
                            'finite_min': min(finite, default=None), 'finite_max': max(finite, default=None),
                            'most_common': map_values.most_common(30)},
        'map_differing_columns': {str(k): v for k, v in sorted(map_columns.items())},
        'map_differing_column_sets': dict(map_column_sets.most_common()),
        'extremes': extreme,
        'outputs': {p.name: sha_file(p) for p in sorted(out.iterdir())}}
    (out / 'summary.json').write_text(json.dumps(summary, sort_keys=True, indent=1))
    print(json.dumps({'status': summary['status'], 'failures': len(failures), 'counts': summary['counts']}), flush=True)
    return 1 if failures else 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
