#!/usr/bin/env python3
"""CL133 acceptance (read-only inputs; writes only into OUT_DIR, new files).

  A1 reproduction (ruling 2026-11-11, option A): every old record (identity = scenario_id + center_objects_id) exists in
     the new H5 with the same field set / dtype / shape; the set of differing element positions equals the expected set
     (cl133_compare.expected_after_ego_pass: only in the newly-covered scenes, non-ego records, ego slot, future index 59,
     obj_trajs_future_mask / obj_trajs_future_state) and the new values there are the native ego-pass values.  Any other
     differing element fails.  Provenance identity/input fields (scenario_id, center, n_valid_slots, slot ids) equal.
  A2 no duplicate / no gap: new ego records == 2,915, one-to-one with dev_targets_ego.csv.gz rows; new non-ego identity
     set == old non-ego identity set.
  A3 the 783 new ego records: sdc_id path (scene metadata.sdc_id -> tracks[sdc_id] -> record center / provenance slot 0
     / native sdc and to-predict one-hot flags on the history slot 0), anchor frame (cbound start_token == scenario_id,
     its anchor timestamp == frozen list, history anchor state == record center state), old exclusion reason
     (metadata.object_summary[sdc].moving_distance < 2 m), and equality with the CL75 receipt's ego_missing list.

Never prints or aggregates future-field values: future fields are only compared old-vs-new (equality).
Usage: accept_cl133.py CONFIG.json CONFIG_SHA256 OUT_DIR
"""
import collections
import csv
import gzip
import hashlib
import io
import json
import os
import pickle
import sys
import time
import warnings
from pathlib import Path

import h5py
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cl133_compare import diff_positions, expected_after_ego_pass, new_holds_native_value  # noqa: E402

warnings.simplefilter('ignore', DeprecationWarning)
OLD_PREFIX = '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/'


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def bound_bytes(b, label):
    raw = Path(b['path']).read_bytes()
    if sha_bytes(raw) != b['sha256']:
        raise SystemExit(label + ' SHA mismatch')
    return raw


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for blk in iter(lambda: f.read(1 << 20), b''):
            h.update(blk)
    return h.hexdigest()


def read_prov(path):
    out = {}
    for line in Path(path).read_text(encoding='utf-8').splitlines():
        d = json.loads(line)
        key = (d['scenario_id'], d['center_objects_id'])
        if key in out:
            raise SystemExit('duplicate provenance identity %r in %s' % (key, path))
        out[key] = d
    return out


def load_group(f, name):
    g = f[name]
    return {k: g[k][()] for k in g.keys()}


def main(argv):
    cfg_path, cfg_sha, out_dir = argv[1], argv[2], Path(argv[3])
    if sha_file(cfg_path) != cfg_sha:
        raise SystemExit('config SHA mismatch')
    cfg = json.loads(Path(cfg_path).read_text(encoding='utf-8'))
    out_dir.mkdir(parents=False, exist_ok=False)
    t0 = time.time()
    res = {'schema': 'cl133-acceptance-v1', 'config_sha256': cfg_sha}
    for label in ('old_h5', 'old_provenance', 'new_h5', 'new_provenance'):
        if sha_file(cfg[label]['path']) != cfg[label]['sha256']:
            raise SystemExit(label + ' SHA mismatch')
    manifest = json.loads(bound_bytes(cfg['scene_manifest'], 'manifest'))
    root = cfg['scenario_root']
    scenes = {}
    for r in manifest['scenes']:
        scenes[r['scenario_id']] = dict(r, path=root + '/' + r['path'][len(OLD_PREFIX):])
    targets = list(csv.DictReader(io.StringIO(gzip.decompress(bound_bytes(cfg['targets'], 'targets')).decode('utf-8-sig'))))
    cbound = json.loads(bound_bytes(cfg['cbound'], 'cbound'))['rows']
    receipt = json.loads(bound_bytes(cfg['cl75_receipt'], 'receipt'))
    missing_receipt = {(e['recording_id'], int(e['actual_anchor_timestamp_us'])) for e in receipt['dev']['ego_missing']}

    # ---- scene metadata (history / summary only), SHA-checked against the manifest
    meta = {}
    for sid, r in scenes.items():
        raw = Path(r['path']).read_bytes()
        if sha_bytes(raw) != r['sha256']:
            raise SystemExit('scene SHA mismatch ' + sid)
        s = pickle.loads(raw)
        m = s['metadata']
        sdc = m['sdc_id']
        st = s['tracks'][sdc]['state'] if sdc in s['tracks'] else None
        meta[sid] = {'sdc_id': sdc, 'sdc_in_tracks': st is not None,
                     'sdc_type': s['tracks'][sdc]['type'] if st is not None else None,
                     'scenario_id_meta': str(m['scenario_id']), 'log_name': m.get('log_name'),
                     'n_frames': len(m['ts']), 'ts20_minus_ts0': float(m['ts'][20] - m['ts'][0]),
                     'anchor_xy_heading': (np.float32(st['position'][20][0]), np.float32(st['position'][20][1]),
                                           np.float32(np.reshape(st['heading'], -1)[20])) if st is not None else None,
                     'anchor_valid': bool(np.reshape(st['valid'], -1)[20]) if st is not None else None,
                     'moving_distance': float(m['object_summary'][sdc]['moving_distance']),
                     'summary_type': m['object_summary'][sdc]['type'],
                     'valid_ratio': m['object_summary'][sdc]['valid_length'] / m['object_summary'][sdc]['track_length']}
        del s, raw
    res['scenes_read_sha_verified'] = len(meta)

    old_p, new_p = read_prov(cfg['old_provenance']['path']), read_prov(cfg['new_provenance']['path'])
    is_ego = lambda key: key[1] == meta[key[0]]['sdc_id']  # noqa: E731
    old_ego = {k for k in old_p if is_ego(k)}
    new_ego = {k for k in new_p if is_ego(k)}
    added = set(new_p) - set(old_p)
    removed = set(old_p) - set(new_p)
    added_scenes = {k[0] for k in added}

    # ---- A2
    key_of_sid = {sid: (r['recording_id'], r['actual_anchor_timestamp_us']) for sid, r in scenes.items()}
    sid_of_key = {v: k for k, v in key_of_sid.items()}
    tkeys = collections.Counter((t['recording_id'], int(t['actual_anchor_timestamp_us'])) for t in targets)
    ekeys = collections.Counter(key_of_sid[k[0]] for k in new_ego)
    a2 = {'target_rows': len(targets), 'target_duplicates': sum(1 for v in tkeys.values() if v > 1),
          'new_ego_records': len(new_ego), 'old_ego_records': len(old_ego),
          'ego_scene_duplicates': sum(1 for v in ekeys.values() if v > 1),
          'targets_without_ego_record': len(set(tkeys) - set(ekeys)), 'ego_records_not_in_targets': len(set(ekeys) - set(tkeys)),
          'targets_not_in_manifest': sum(1 for k in tkeys if k not in sid_of_key),
          'target_track_ids_all_ego': all(
              (t['recording_id'], int(t['actual_anchor_timestamp_us'])) in sid_of_key and
              json.loads(t['eligible_vehicle_track_ids_json']) ==
              [meta[sid_of_key[(t['recording_id'], int(t['actual_anchor_timestamp_us']))]]['sdc_id']] for t in targets),
          'old_nonego_records': len(set(old_p) - old_ego), 'new_nonego_records': len(set(new_p) - new_ego),
          'nonego_sets_equal': (set(old_p) - old_ego) == (set(new_p) - new_ego),
          'old_records_missing_in_new': len(removed), 'added_records': len(added),
          'added_records_all_ego': added <= new_ego, 'old_ego_subset_of_new_ego': old_ego <= new_ego}
    a2['pass'] = (a2['target_rows'] == 2915 and a2['target_duplicates'] == 0 and a2['new_ego_records'] == 2915
                  and a2['ego_scene_duplicates'] == 0 and a2['targets_without_ego_record'] == 0
                  and a2['ego_records_not_in_targets'] == 0 and a2['nonego_sets_equal'] and a2['old_records_missing_in_new'] == 0
                  and a2['added_records_all_ego'] and a2['old_ego_subset_of_new_ego'] and a2['target_track_ids_all_ego'])
    res['A2'] = a2

    # ---- A1
    a1 = collections.Counter()
    violations, prov_diff = [], []
    group_name_changed = 0
    with h5py.File(cfg['old_h5']['path'], 'r') as fo, h5py.File(cfg['new_h5']['path'], 'r') as fn:
        if set(fo.keys()) != {d['group_name'] for d in old_p.values()} or set(fn.keys()) != {d['group_name'] for d in new_p.values()}:
            raise SystemExit('H5 groups differ from provenance')
        for n, key in enumerate(sorted(old_p)):
            po, pn = old_p[key], new_p.get(key)
            if pn is None:
                violations.append({'key': list(key), 'kind': 'missing_in_new'})
                continue
            for fld in ('scenario_id', 'center_objects_id', 'n_valid_slots', 'slot_object_ids'):
                if po[fld] != pn[fld]:
                    prov_diff.append({'key': list(key), 'field': fld})
            group_name_changed += po['group_name'] != pn['group_name']
            ro, rn = load_group(fo, po['group_name']), load_group(fn, pn['group_name'])
            actual = diff_positions(ro, rn)
            sdc = meta[key[0]]['sdc_id']
            if key[0] in added_scenes and key[1] != sdc:
                slot = po['slot_object_ids'].index(sdc) if sdc in po['slot_object_ids'] else None
                expected, cells = expected_after_ego_pass(ro, slot)
                a1['records_under_rule'] += 1
                a1['records_under_rule_with_ego_slot'] += slot is not None
                if not new_holds_native_value(rn, cells):
                    violations.append({'key': list(key), 'kind': 'rule_cell_not_native_value'})
            else:
                expected = set()
            a1['records_compared'] += 1
            a1['actual_diff_positions'] += len(actual)
            a1['expected_diff_positions'] += len(expected)
            if actual != expected:
                violations.append({'key': list(key), 'kind': 'diff_set_mismatch',
                                   'unexpected': sorted([f, list(i) if isinstance(i, tuple) else i] for f, i in actual - expected)[:50],
                                   'expected_but_equal': sorted([f, list(i) if isinstance(i, tuple) else i] for f, i in expected - actual)[:50]})
            if n % 2000 == 0:
                print('A1 %d/%d %.0fs' % (n, len(old_p), time.time() - t0), flush=True)
    a1 = dict(a1)
    a1.update(provenance_identity_field_diffs=len(prov_diff), group_name_changed=group_name_changed,
              violations=len(violations), sets_exactly_equal=not violations)
    a1['pass'] = not violations and not prov_diff
    res['A1'] = a1

    # ---- A3
    cb_by_token = {r['start_token']: r for r in cbound}
    rows3, a3 = [], collections.Counter()
    with h5py.File(cfg['new_h5']['path'], 'r') as fn:
        for key in sorted(added):
            sid, cid = key
            m, man, pn = meta[sid], scenes[sid], new_p[key]
            g = fn[pn['group_name']]
            cw = g['center_objects_world'][()]
            hist, hmask = g['obj_trajs'][()], g['obj_trajs_mask'][()]
            cb = cb_by_token.get(sid)
            ak = (man['recording_id'], man['actual_anchor_timestamp_us'])
            t = [x for x in targets if (x['recording_id'], int(x['actual_anchor_timestamp_us'])) == ak]
            v = hist[0][hmask[0]]
            chk = {
                'center_is_sdc': cid == m['sdc_id'], 'sdc_in_tracks': m['sdc_in_tracks'], 'sdc_type_vehicle': m['sdc_type'] == 'VEHICLE',
                'provenance_slot0_is_sdc': pn['slot_object_ids'][0] == m['sdc_id'],
                'record_center_id': str(g['center_objects_id'][()].decode() if isinstance(g['center_objects_id'][()], bytes) else g['center_objects_id'][()]) == m['sdc_id'],
                'record_scenario_id': (g['scenario_id'][()].decode() if isinstance(g['scenario_id'][()], bytes) else str(g['scenario_id'][()])) == sid == m['scenario_id_meta'],
                'hist_slot0_sdc_flag_on_valid_frames': bool(len(v)) and bool(np.all(v[:, 10] == 1)) and bool(np.all(v[:, 9] == 1)),
                'center_state_equals_sdc_anchor_state': m['anchor_xy_heading'] is not None and
                    (np.float32(cw[0]), np.float32(cw[1]), np.float32(cw[6])) == m['anchor_xy_heading'],
                'sdc_valid_at_anchor_frame': bool(m['anchor_valid']), 'scene_81_frames': m['n_frames'] == 81,
                'cbound_start_token_is_scenario': cb is not None,
                'cbound_anchor_equals_frozen': cb is not None and (cb['recording_id'], cb['actual_anchor_timestamp_us']) == ak,
                'frozen_row_unique': len(t) == 1,
                'frozen_track_ids_is_sdc': len(t) == 1 and json.loads(t[0]['eligible_vehicle_track_ids_json']) == [m['sdc_id']],
                'log_name_has_recording': bool(m['log_name']) and str(m['log_name']).startswith(man['recording_id']),
                'anchor_offset_matches_ts': cb is not None and abs(m['ts20_minus_ts0'] - (cb['actual_anchor_timestamp_us'] - cb['start_timestamp_us']) / 1e6) < 0.05,
                'moving_distance_lt_2m': m['moving_distance'] < 2.0,
                'other_old_filter_conditions_pass': m['summary_type'] == 'VEHICLE' and m['valid_ratio'] >= 0.5,
                'in_cl75_receipt_ego_missing': ak in missing_receipt}
            for k2, ok in chk.items():
                a3[k2] += bool(ok)
            rows3.append({'scenario_id': sid, 'recording_id': ak[0], 'actual_anchor_timestamp_us': ak[1],
                          'sdc_id': m['sdc_id'], 'moving_distance_m': '%.6f' % m['moving_distance'],
                          'all_checks': all(chk.values()), **{k2: bool(ok) for k2, ok in chk.items()}})
    a3 = dict(a3)
    a3['records'] = len(added)
    a3['receipt_ego_missing'] = len(missing_receipt)
    a3['added_equals_receipt_set'] = {key_of_sid[k[0]] for k in added} == missing_receipt
    a3['moving_distance_max_m'] = max(meta[k[0]]['moving_distance'] for k in added) if added else None
    a3['all_records_all_checks'] = sum(r['all_checks'] for r in rows3)
    a3['pass'] = len(added) == 783 and a3['all_records_all_checks'] == 783 and a3['added_equals_receipt_set']
    res['A3'] = a3
    res['seconds'] = round(time.time() - t0, 1)
    res['status'] = 'PASS' if a1['pass'] and a2['pass'] and a3['pass'] else 'FAIL'
    with open(out_dir / 'acceptance.json', 'x') as f:
        json.dump(res, f, indent=1, sort_keys=True)
    with open(out_dir / 'a1_violations.json', 'x') as f:
        json.dump({'violations': violations[:2000], 'provenance_diffs': prov_diff[:2000]}, f, indent=1)
    with open(out_dir / 'a3_783.csv', 'x', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows3[0]) if rows3 else ['scenario_id'])
        w.writeheader()
        w.writerows(rows3)
    print(json.dumps(res, sort_keys=True), flush=True)
    return 0 if res['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
