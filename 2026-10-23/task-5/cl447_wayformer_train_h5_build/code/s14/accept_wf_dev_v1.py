#!/usr/bin/env python3
"""CL447 supplement 14: acceptance of the Wayformer development H5 (read-only inputs; new files in OUT_DIR only).

Derived from CL133's accept_cl133.py (a938822c).  Reference = AutoBot's current development H5 (CL133 h5_b1: built on
the same host with the same provenance base); old = the provenance of the pre-exemption AutoBot development H5.

  K  (dispatch 1) the record keys (scenario_id, center_objects_id) equal the reference's, key by key; same group names
     and file_list order; the ego exemption covers the same keys as in the reference (listed per scene).
  A1 (CL133 reproduction, adapted as in CL447's frozen cross-check wf_xcheck_v3, whose digest is imported): for every
     common key: same field set; same-shape fields are equal under the exact rule; agent-slot fields (15 vs 32 slots)
     are equal on the reference's slots; map fields of model-determined shape are counted as not compared; any other
     shape or dtype difference fails.  Provenance identity fields and the reference's slot ids are equal.
  A2 (CL133) no duplicate, no gap: one ego record per frozen window; non-ego key set equals the old one.
  A3 (CL133) independent confirmation of the records the exemption added: the same 19 checks and the set equality.
  C  (dispatch 3) center_gt_trajs and center_gt_trajs_mask: digest equality per key; only counts are written.
     A different shape or dtype of these two fields stops the run (exit 3) before their values are read.

Equality comparisons write counts only: no value, position, distribution or key of a differing value.  Unlike CL133
no moving distance is written; only whether the old exclusion condition holds.
exit: 0 PASS, 1 FAIL, 2 error, 3 STOP (shape or dtype of a ground-truth field)
argv: CONFIG.json CONFIG_SHA256 OUT_DIR
"""
import collections
import csv
import gzip
import hashlib
import importlib.util
import io
import json
import pickle
import sys
import time
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
GT_FIELDS = ('center_gt_trajs', 'center_gt_trajs_mask')
MAP_FIELDS = ('map_polylines', 'map_polylines_mask', 'map_polylines_center')


class StopShape(Exception):
    pass


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for blk in iter(lambda: f.read(1 << 20), b''):
            h.update(blk)
    return h.hexdigest()


def bound_bytes(b, label):
    raw = Path(b['path']).read_bytes()
    if sha_bytes(raw) != b['sha256']:
        raise ValueError(label + ' SHA mismatch')
    return raw


def load_xcheck(binding):
    if sha_file(binding['path']) != binding['sha256']:
        raise ValueError('wf_xcheck_v3 SHA mismatch')
    spec = importlib.util.spec_from_file_location('wf_xcheck_v3', binding['path'])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def read_prov(raw):
    out = {}
    for line in raw.decode('utf-8').splitlines():
        d = json.loads(line)
        key = (d['scenario_id'], d['center_objects_id'])
        if key in out:
            raise ValueError('duplicate provenance identity')
        out[key] = d
    return out


def compare_record(ref, new, X):
    """{field: outcome} for one key.  ref / new map a field name to an object with .shape, .dtype and [()]."""
    for f in GT_FIELDS:
        if f not in ref or f not in new:
            raise StopShape('%s is absent' % f)
        if tuple(ref[f].shape) != tuple(new[f].shape) or ref[f].dtype != new[f].dtype:
            raise StopShape('%s: reference %s %s, new %s %s'
                            % (f, ref[f].dtype, tuple(ref[f].shape), new[f].dtype, tuple(new[f].shape)))
    out = {}
    if set(ref.keys()) != set(new.keys()):
        out['<field set>'] = 'differ'
    for k in sorted(set(ref.keys()) & set(new.keys())):
        a, b = ref[k], new[k]
        sa, sb = tuple(a.shape), tuple(b.shape)
        if a.dtype != b.dtype:
            out[k] = 'dtype_differs'
        elif sa == sb:
            out[k] = 'equal' if X.digest(a[()], np) == X.digest(b[()], np) else 'differ'
        elif (k.startswith('obj_trajs') and len(sa) == len(sb) and sa[0] == 15 and sb[0] == 32 and sa[1:] == sb[1:]):
            head = np.asarray(b[()])[:sa[0]]
            out[k] = 'equal_on_reference_slots' if X.digest(a[()], np) == X.digest(head, np) else 'differ'
        elif k in MAP_FIELDS and X.model_shape_diff(sa, sb):
            out[k] = 'map_shape_not_compared'
        else:
            out[k] = 'shape_differs'
    return out


def compare_provenance(ref, new):
    bad = [f for f in ('scenario_id', 'center_objects_id') if ref[f] != new[f]]
    width = len(ref['slot_object_ids'])
    if new['slot_object_ids'][:width] != ref['slot_object_ids']:
        bad.append('slot_object_ids_on_reference_slots')
    if ref['n_valid_slots'] != min(new['n_valid_slots'], width):
        bad.append('n_valid_slots')
    return bad


def text(v):
    return v.decode() if isinstance(v, bytes) else str(v)


def run(cfg, out_dir):
    import h5py
    X = load_xcheck(cfg['xcheck'])
    t0 = time.time()
    res = {'schema': 'cl447-s14-acceptance-v1', 'mode': cfg['mode'], 'script_sha256': sha_file(__file__),
           'xcheck_sha256': cfg['xcheck']['sha256']}
    receipt_path = Path(cfg['new']['receipt'])
    receipt_raw = receipt_path.read_bytes()
    built = json.loads(receipt_raw)
    if built.get('status') != 'BUILT' or built.get('plan_sha256') != cfg['new']['plan_sha256']:
        raise ValueError('build receipt is not BUILT under the bound plan')
    new_dir = Path(cfg['new']['dir'])
    if Path(built['h5']['path']) != new_dir / '0.h5':
        raise ValueError('receipt names another H5')
    files = {'new_h5': built['h5'], 'ref_h5': cfg['ref']['h5']}
    for label, b in files.items():
        if sha_file(b['path']) != b['sha256']:
            raise ValueError(label + ' SHA mismatch')
    ref_dir = Path(cfg['ref']['h5']['path']).parent
    raw = {'new_provenance': bound_bytes(built['provenance_jsonl'], 'new provenance'),
           'ref_provenance': bound_bytes(cfg['ref']['provenance'], 'ref provenance'),
           'old_provenance': bound_bytes(cfg['old_provenance'], 'old provenance'),
           'new_file_list': (new_dir / 'file_list.pkl').read_bytes(),
           'ref_file_list': (ref_dir / 'file_list.pkl').read_bytes()}
    if 'file_list' in built and sha_bytes(raw['new_file_list']) != built['file_list']['sha256']:
        raise ValueError('new file_list SHA mismatch')
    res['inputs'] = {**{k: v['sha256'] for k, v in files.items()}, **{k: sha_bytes(v) for k, v in raw.items()},
                     'build_receipt': sha_bytes(receipt_raw)}

    manifest = json.loads(bound_bytes(cfg['scene_manifest'], 'manifest'))
    prefix, root = cfg['manifest_path_prefix'], cfg['scenario_root']
    scenes = {}
    for r in manifest['scenes']:
        if not r['path'].startswith(prefix) or r['scenario_id'] in scenes:
            raise ValueError('unexpected manifest row')
        scenes[r['scenario_id']] = dict(r, path=root + '/' + r['path'][len(prefix):])
    targets = list(csv.DictReader(io.StringIO(gzip.decompress(bound_bytes(cfg['targets'], 'targets')).decode('utf-8-sig'))))
    cbound = json.loads(bound_bytes(cfg['cbound'], 'cbound'))['rows']
    cl75 = json.loads(bound_bytes(cfg['cl75_receipt'], 'receipt'))
    missing_receipt = {(e['recording_id'], int(e['actual_anchor_timestamp_us'])) for e in cl75['dev']['ego_missing']}

    # scene metadata, SHA-checked against the manifest (CL133's fields; the distance itself is not kept)
    meta = {}
    for sid, r in scenes.items():
        blob = Path(r['path']).read_bytes()
        if sha_bytes(blob) != r['sha256']:
            raise ValueError('scene SHA mismatch ' + sid)
        s = pickle.loads(blob)
        m = s['metadata']
        sdc = m['sdc_id']
        st = s['tracks'][sdc]['state'] if sdc in s['tracks'] else None
        summary = m['object_summary'][sdc]
        meta[sid] = {'sdc_id': sdc, 'sdc_in_tracks': st is not None,
                     'sdc_type': s['tracks'][sdc]['type'] if st is not None else None,
                     'scenario_id_meta': str(m['scenario_id']), 'log_name': m.get('log_name'),
                     'n_frames': len(m['ts']), 'ts20_minus_ts0': float(m['ts'][20] - m['ts'][0]),
                     'anchor_xy_heading': (np.float32(st['position'][20][0]), np.float32(st['position'][20][1]),
                                           np.float32(np.reshape(st['heading'], -1)[20])) if st is not None else None,
                     'anchor_valid': bool(np.reshape(st['valid'], -1)[20]) if st is not None else None,
                     'distance_below_2m': bool(float(summary['moving_distance']) < 2.0),
                     'other_old_conditions': bool(summary['type'] == 'VEHICLE'
                                                  and summary['valid_length'] / summary['track_length'] >= 0.5)}
        del s, blob, summary
    res['scenes_read_sha_verified'] = len(meta)

    new_p, ref_p, old_p = (read_prov(raw[k]) for k in ('new_provenance', 'ref_provenance', 'old_provenance'))
    unknown = [k for k in set(new_p) | set(ref_p) | set(old_p) if k[0] not in meta]
    if unknown:
        raise ValueError('%d provenance keys have a scenario outside the manifest' % len(unknown))
    ego = lambda d: {k for k in d if k[1] == meta[k[0]]['sdc_id']}
    new_ego, ref_ego, old_ego = ego(new_p), ego(ref_p), ego(old_p)
    added, ref_added = set(new_p) - set(old_p), set(ref_p) - set(old_p)
    expect = cfg['expect']

    with h5py.File(built['h5']['path'], 'r') as fn, h5py.File(cfg['ref']['h5']['path'], 'r') as fr:
        # ---- K
        new_list, ref_list = list(pickle.loads(raw['new_file_list'])), list(pickle.loads(raw['ref_file_list']))
        new_names = {d['group_name'] for d in new_p.values()}
        ref_names = {d['group_name'] for d in ref_p.values()}
        only_new, only_ref = sorted(set(new_p) - set(ref_p)), sorted(set(ref_p) - set(new_p))
        k = {'new_keys': len(new_p), 'reference_keys': len(ref_p), 'only_new': len(only_new), 'only_reference': len(only_ref),
             'expected_records': expect['records'],
             'same_group_name_per_key': sum(new_p[x]['group_name'] == ref_p[x]['group_name'] for x in set(new_p) & set(ref_p)),
             'file_list_same_key_order': new_list == ref_list,
             'new_groups_equal_provenance_and_file_list': set(fn.keys()) == new_names == set(new_list),
             'ref_groups_equal_provenance_and_file_list': set(fr.keys()) == ref_names == set(ref_list),
             'new_ego': len(new_ego), 'reference_ego': len(ref_ego), 'ego_key_sets_equal': new_ego == ref_ego,
             'exempted_new': len(added), 'exempted_reference': len(ref_added), 'exempted_key_sets_equal': added == ref_added}
        coverage = []
        for sid, r in scenes.items():
            key = (sid, meta[sid]['sdc_id'])
            row = {'scenario_id': sid, 'sdc_id': key[1], 'recording_id': r['recording_id'],
                   'actual_anchor_timestamp_us': r['actual_anchor_timestamp_us'],
                   'in_autobot': key in ref_p, 'in_wayformer': key in new_p,
                   'exempted_in_autobot': key in ref_added, 'exempted_in_wayformer': key in added}
            row['same'] = (row['in_autobot'] == row['in_wayformer'] is True
                           and row['exempted_in_autobot'] == row['exempted_in_wayformer'])
            coverage.append(row)
        k['coverage_rows'] = len(coverage)
        k['coverage_rows_same'] = sum(r['same'] for r in coverage)
        k['pass'] = (not only_new and not only_ref and k['new_keys'] == k['reference_keys'] == expect['records']
                     and k['same_group_name_per_key'] == k['new_keys'] and k['file_list_same_key_order']
                     and k['new_groups_equal_provenance_and_file_list'] and k['ref_groups_equal_provenance_and_file_list']
                     and k['ego_key_sets_equal'] and k['exempted_key_sets_equal']
                     and len(added) == expect['added'] and k['coverage_rows_same'] == k['coverage_rows'] == expect['ego'])
        res['K'] = k

        # ---- A1 and C
        per_field = collections.defaultdict(collections.Counter)
        prov_bad = collections.Counter()
        records_differ = gt_records_differ = compared = 0
        common = sorted(set(new_p) & set(ref_p), key=lambda x: new_p[x]['group_name'])
        for n, key in enumerate(common):
            pr, pn = ref_p[key], new_p[key]
            bad_prov = compare_provenance(pr, pn)
            for f in bad_prov:
                prov_bad[f] += 1
            out = compare_record(fr[pr['group_name']], fn[pn['group_name']], X)
            for f, what in out.items():
                per_field[f][what] += 1
            records_differ += any(v in ('differ', 'dtype_differs', 'shape_differs') for v in out.values())
            gt_records_differ += any(out[f] != 'equal' for f in GT_FIELDS)
            compared += 1
            if n % 5000 == 0:
                print('A1 %d/%d %.0fs' % (n, len(common), time.time() - t0), flush=True)
        a1 = {'records_compared': compared, 'records_with_any_difference': records_differ,
              'per_field': {f: dict(c) for f, c in sorted(per_field.items())},
              'provenance_differences': dict(prov_bad)}
        a1['pass'] = compared == expect['records'] and records_differ == 0 and not prov_bad
        res['A1'] = a1
        c = {'records_compared': compared, 'records_differ': gt_records_differ,
             'records_same': compared - gt_records_differ,
             'differ_per_field': {f: per_field[f]['differ'] for f in GT_FIELDS}}
        c['pass'] = compared == expect['records'] and gt_records_differ == 0
        res['C'] = c

        # ---- A2 (CL133)
        key_of_sid = {sid: (r['recording_id'], r['actual_anchor_timestamp_us']) for sid, r in scenes.items()}
        sid_of_key = {v: s for s, v in key_of_sid.items()}
        target_key = lambda t: (t['recording_id'], int(t['actual_anchor_timestamp_us']))
        tkeys = collections.Counter(target_key(t) for t in targets)
        ekeys = collections.Counter(key_of_sid[x[0]] for x in new_ego)
        a2 = {'target_rows': len(targets), 'target_duplicates': sum(1 for v in tkeys.values() if v > 1),
              'new_ego_records': len(new_ego), 'old_ego_records': len(old_ego),
              'ego_scene_duplicates': sum(1 for v in ekeys.values() if v > 1),
              'targets_without_ego_record': len(set(tkeys) - set(ekeys)),
              'ego_records_not_in_targets': len(set(ekeys) - set(tkeys)),
              'targets_not_in_manifest': sum(1 for x in tkeys if x not in sid_of_key),
              'target_track_ids_all_ego': all(
                  target_key(t) in sid_of_key and
                  json.loads(t['eligible_vehicle_track_ids_json']) == [meta[sid_of_key[target_key(t)]]['sdc_id']]
                  for t in targets),
              'old_nonego_records': len(set(old_p) - old_ego), 'new_nonego_records': len(set(new_p) - new_ego),
              'nonego_sets_equal': (set(old_p) - old_ego) == (set(new_p) - new_ego),
              'old_records_missing_in_new': len(set(old_p) - set(new_p)), 'added_records': len(added),
              'added_records_all_ego': added <= new_ego, 'old_ego_subset_of_new_ego': old_ego <= new_ego}
        a2['pass'] = (a2['target_rows'] == expect['ego'] and a2['target_duplicates'] == 0
                      and a2['new_ego_records'] == expect['ego'] and a2['ego_scene_duplicates'] == 0
                      and a2['targets_without_ego_record'] == 0 and a2['ego_records_not_in_targets'] == 0
                      and a2['nonego_sets_equal'] and a2['old_records_missing_in_new'] == 0
                      and a2['added_records_all_ego'] and a2['old_ego_subset_of_new_ego'] and a2['target_track_ids_all_ego'])
        res['A2'] = a2

        # ---- A3 (CL133)
        cb_by_token = {r['start_token']: r for r in cbound}
        targets_by_key = collections.defaultdict(list)
        for t in targets:
            targets_by_key[target_key(t)].append(t)
        rows3, a3 = [], collections.Counter()
        for key in sorted(added):
            sid, cid = key
            m, man, pn = meta[sid], scenes[sid], new_p[key]
            g = fn[pn['group_name']]
            cw = g['center_objects_world'][()]
            hist, hmask = g['obj_trajs'][()], g['obj_trajs_mask'][()]
            cb = cb_by_token.get(sid)
            ak = key_of_sid[sid]
            t = targets_by_key.get(ak, [])
            v = hist[0][hmask[0]]
            chk = {
                'center_is_sdc': cid == m['sdc_id'], 'sdc_in_tracks': m['sdc_in_tracks'],
                'sdc_type_vehicle': m['sdc_type'] == 'VEHICLE',
                'provenance_slot0_is_sdc': pn['slot_object_ids'][0] == m['sdc_id'],
                'record_center_id': text(g['center_objects_id'][()]) == m['sdc_id'],
                'record_scenario_id': text(g['scenario_id'][()]) == sid == m['scenario_id_meta'],
                'hist_slot0_sdc_flag_on_valid_frames': bool(len(v)) and bool(np.all(v[:, 10] == 1)) and bool(np.all(v[:, 9] == 1)),
                'center_state_equals_sdc_anchor_state': m['anchor_xy_heading'] is not None and
                    (np.float32(cw[0]), np.float32(cw[1]), np.float32(cw[6])) == m['anchor_xy_heading'],
                'sdc_valid_at_anchor_frame': bool(m['anchor_valid']), 'scene_81_frames': m['n_frames'] == 81,
                'cbound_start_token_is_scenario': cb is not None,
                'cbound_anchor_equals_frozen': cb is not None and (cb['recording_id'], cb['actual_anchor_timestamp_us']) == ak,
                'frozen_row_unique': len(t) == 1,
                'frozen_track_ids_is_sdc': len(t) == 1 and json.loads(t[0]['eligible_vehicle_track_ids_json']) == [m['sdc_id']],
                'log_name_has_recording': bool(m['log_name']) and str(m['log_name']).startswith(man['recording_id']),
                'anchor_offset_matches_ts': cb is not None and abs(
                    m['ts20_minus_ts0'] - (cb['actual_anchor_timestamp_us'] - cb['start_timestamp_us']) / 1e6) < 0.05,
                'moving_distance_lt_2m': m['distance_below_2m'],
                'other_old_filter_conditions_pass': m['other_old_conditions'],
                'in_cl75_receipt_ego_missing': ak in missing_receipt}
            for k2, ok in chk.items():
                a3[k2] += bool(ok)
            rows3.append({'scenario_id': sid, 'recording_id': ak[0], 'actual_anchor_timestamp_us': ak[1],
                          'sdc_id': m['sdc_id'], 'all_checks': all(chk.values()), **{a: bool(b) for a, b in chk.items()}})
        a3 = dict(a3)
        a3['records'] = len(added)
        a3['receipt_ego_missing'] = len(missing_receipt)
        a3['added_equals_receipt_set'] = {key_of_sid[x[0]] for x in added} == missing_receipt
        a3['all_records_all_checks'] = sum(r['all_checks'] for r in rows3)
        a3['checks_per_record'] = len(rows3[0]) - 5 if rows3 else 0
        a3['pass'] = (len(added) == expect['added'] and a3['all_records_all_checks'] == expect['added']
                      and a3['added_equals_receipt_set'])
        res['A3'] = a3

    res['seconds'] = round(time.time() - t0, 1)
    res['status'] = 'PASS' if all(res[x]['pass'] for x in ('K', 'A1', 'A2', 'A3', 'C')) else 'FAIL'
    with open(out_dir / 'key_differences.json', 'x') as f:
        json.dump({'only_new': only_new, 'only_reference': only_ref}, f, indent=1)
    for name, rows in (('ego_coverage.csv', coverage), ('a3_exempted.csv', rows3)):
        with open(out_dir / name, 'x', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ['scenario_id'], lineterminator='\n')
            w.writeheader()
            w.writerows(rows)
    return res


def main(argv):
    cfg_path, cfg_sha, out_dir = argv[1], argv[2], Path(argv[3])
    if sha_file(cfg_path) != cfg_sha:
        print('config SHA mismatch', flush=True)
        return 2
    cfg = json.loads(Path(cfg_path).read_text(encoding='utf-8'))
    out_dir.mkdir(parents=False, exist_ok=False)
    try:
        res = run(cfg, out_dir)
        code = 0 if res['status'] == 'PASS' else 1
    except StopShape as exc:
        res, code = {'status': 'STOP_SHAPE', 'detail': str(exc)}, 3
    except Exception as exc:
        res, code = {'status': 'ERROR', 'detail': '%s: %s' % (type(exc).__name__, exc)}, 2
    res['config_sha256'] = cfg_sha
    with open(out_dir / 'acceptance.json', 'x') as f:
        json.dump(res, f, indent=1, sort_keys=True)
    print(json.dumps({'status': res['status'], **{k: res[k]['pass'] for k in ('K', 'A1', 'A2', 'A3', 'C') if k in res}}),
          flush=True)
    return code


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
