"""CL149 entry: minimum usability gate (V1.2 3.3) for seed 2 on development matched.

Assembles the four mappings of cl100 ego_scorer.score(eval_list, h5_records, authority_windows, model_outputs) and
calls score() unchanged.  Nothing of its formulas is copied here.
  eval_list          rows of the registered dev window list (dev_targets_ego.csv.gz) whose recording is in
                     development_v2_matched; vehicle_id / date split from the registered vehicle_day of the matched
                     list by the existing rule (f1_city_facts.py: d, v = vehicle_day.split('_', 1)).
  h5_records         history_xy = s0_obj_trajs[track_index=0, :, 0:2], history_valid = s0_obj_trajs_mask[0] from
                     cache_v2 (FIELD_MAP_REPORT section 3); in the gate step only, center_gt_trajs and
                     center_gt_trajs_mask from the new dev H5 through cl131.scoring.H5Truth (split gate first).
  authority_windows  scene from the cache_v2 scene manifest (31a32838...) by (recording_id, anchor); the scenario
                     handed over holds only metadata.sdc_id and the ego's type and state.valid[0:51];
                     timestamps_us[k] = anchor + round((ts[k] - ts[20]) * 1e6), k = 0..50 (ruling 11-13, option A).
  model_outputs      the S0 row (a_type == 0) of each ledger shard only: trajectories traj[s0, :, :, :2], probabilities.
Modes: rehearse (A1, no truth) and gate (A2, truth through the unlock).
"""
import argparse
import csv
import gzip
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np

from cl131 import cache_build as CB
from cl131 import ledger as L
from cl131 import native_rows as NR
from cl131.common import A_S0, PAST, BlindRefused, InvariantFailed, canonical_json, sha256_file

EGO_SCORER_SHA = '2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5'
REF_PRED_SHA = 'c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb'
PURPOSE = 'minimum_usability_gate'
EVAL_FRAMES = 51


def load_ego_scorer(directory, eligibility_path):
    for name, want in (('reference_predictors.py', REF_PRED_SHA), ('ego_scorer.py', EGO_SCORER_SHA)):
        if sha256_file(os.path.join(directory, name)) != want:
            raise InvariantFailed('%s SHA differs' % name)
    if directory not in sys.path:
        sys.path.insert(0, directory)
    spec = importlib.util.spec_from_file_location('cl149_ego_scorer', os.path.join(directory, 'ego_scorer.py'))
    es = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(es)
    elig = es.load_eligibility(eligibility_path)          # checks ELIG_SHA itself
    return es, elig


def split_vehicle_day(vehicle_day):
    """Existing rule (f1_city_facts.py, f2b1dd20...): date, vehicle = vehicle_day.split('_', 1)."""
    date, vehicle = vehicle_day.split('_', 1)
    return vehicle, date


def read_matched(path, expected_sha=None):
    if expected_sha and sha256_file(path) != expected_sha:
        raise InvariantFailed('matched list SHA differs')
    rows = list(csv.DictReader(open(path, encoding='utf-8-sig', newline='')))
    return {r['recording_id']: r['vehicle_day'] for r in rows}


def read_window_list(path, expected_sha=None):
    if expected_sha and sha256_file(path) != expected_sha:
        raise InvariantFailed('window list SHA differs')
    opener = gzip.open if path.endswith('.gz') else open
    with opener(path, 'rt', encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def identity(row):
    return (str(row['recording_id']), int(row['actual_anchor_timestamp_us']), str(row['model_timestamps_sha256']))


def wid_of(row):
    return '%s|%d|ego' % (row['recording_id'], int(row['actual_anchor_timestamp_us']))


def authority_from_scene(scene, anchor_us):
    sdc = str(scene['metadata']['sdc_id'])
    track = scene['tracks'][sdc]
    valid = np.asarray(track['state']['valid']).reshape(-1)
    ts = np.asarray(scene['metadata']['ts'], dtype=np.float64).reshape(-1)
    if valid.shape[0] < EVAL_FRAMES or ts.shape[0] < EVAL_FRAMES:
        raise InvariantFailed('scene shorter than 51 frames')
    stamps = [int(anchor_us) + int(round((ts[k] - ts[PAST - 1]) * 1e6)) for k in range(EVAL_FRAMES)]
    scenario = {'metadata': {'sdc_id': sdc}, 'tracks': {sdc: {'type': track['type'], 'state': {'valid': valid[:EVAL_FRAMES].copy()}}}}
    return {'scenario': scenario, 'timestamps_us': stamps}


def s0_output(ledger_dir, lrow):
    arrays, side = L.load_shard(ledger_dir, lrow)
    s0 = np.flatnonzero(arrays['a_type'] == A_S0)
    if len(s0) != 1:
        raise InvariantFailed('%s: %d S0 rows' % (side['window_id'], len(s0)))
    j = int(s0[0])
    out = {'trajectories': np.array(arrays['traj'][j][..., :2], copy=True), 'probabilities': np.array(arrays['probs'][j], copy=True)}
    del arrays
    return out


def assemble(window_list, matched, manifest, scene_root, cache_dir, ledger_dir):
    """window_list: rows; matched: {recording_id: vehicle_day}; manifest: {(rec, anchor): entry}."""
    _, crows = CB.cache_index(cache_dir)
    lrows = L._ledger_rows(ledger_dir)
    eval_list, excluded, hist, auth, outs = [], [], {}, {}, {}
    for r in window_list:
        if r['recording_id'] not in matched:
            excluded.append(r['recording_id'])
            continue
        vd = matched[r['recording_id']]
        if r.get('vehicle_day') and r['vehicle_day'] != vd:
            raise InvariantFailed('%s: window-list vehicle_day %s != matched %s' % (wid_of(r), r['vehicle_day'], vd))
        vehicle, date = split_vehicle_day(vd)
        eval_list.append({'recording_id': r['recording_id'], 'actual_anchor_timestamp_us': int(r['actual_anchor_timestamp_us']),
                          'model_timestamps_sha256': r['model_timestamps_sha256'], 'vehicle_id': vehicle, 'date': date,
                          'vehicle_day': vd})
    for row in eval_list:
        ident, wid = identity(row), wid_of(row)
        crow = crows.get(wid)
        if crow is None or crow['status'] != 'cached':
            continue                                              # coverage gap: kept in the list, no record
        meta, arr = CB.load_window(cache_dir, crow)
        entry = manifest[(row['recording_id'], row['actual_anchor_timestamp_us'])]
        if meta['scene_sha256'] != entry['sha256'] or str(meta['scenario_id']) != str(entry['scenario_id']):
            raise InvariantFailed('%s: cache scene differs from the manifest entry' % wid)
        if int(np.asarray(arr['w_track_index_to_predict']).reshape(())) != 0:
            raise InvariantFailed('%s: track_index_to_predict != 0' % wid)
        hist[ident] = {'history_xy': np.array(arr['s0_obj_trajs'][0, :, 0:2], copy=True),
                       'history_valid': np.array(arr['s0_obj_trajs_mask'][0], copy=True)}
        scene, _ = NR.unpickle_scene(NR.load_scene_bytes(os.path.join(scene_root, os.path.basename(entry['path'])), entry['sha256']))
        if str(scene['metadata']['sdc_id']) != str(meta['sdc_id']):
            raise InvariantFailed('%s: sdc differs' % wid)
        auth[ident] = authority_from_scene(scene, row['actual_anchor_timestamp_us'])
        del scene
        if wid not in lrows:
            raise InvariantFailed('%s: no ledger shard' % wid)
        if lrows[wid]['cache_npz_sha256'] != crow['npz_sha256']:
            raise InvariantFailed('%s: ledger shard bound to another cache shard' % wid)
        outs[ident] = s0_output(ledger_dir, lrows[wid])
    ids = [identity(r) for r in eval_list]
    return {'eval_list': eval_list, 'hist': hist, 'authority': auth, 'model_outputs': outs,
            'excluded_not_matched': len(excluded), 'excluded_recordings': sorted(set(excluded)),
            'identities_sha256': hashlib.sha256(canonical_json([list(i) for i in ids]).encode()).hexdigest()}


def rehearse(ES, E, asm):
    """A1: no truth.  Coverage, references (history only) and eligibility (scene validity only)."""
    ev = asm['eval_list']
    recs = {r['recording_id'] for r in ev}
    days = {(r['vehicle_id'], r['date']) for r in ev}
    with_rec = [identity(r) for r in ev if identity(r) in asm['hist']]
    ref_avail, ref_reasons = 0, {}
    for i in with_rec:
        ref = ES.RP.references(asm['hist'][i]['history_xy'], asm['hist'][i]['history_valid'], str(i))
        if ref['available']:
            ref_avail += 1
        else:
            ref_reasons[ref['reason']] = ref_reasons.get(ref['reason'], 0) + 1
    elig_ok, all30, anchor_ok, elig_fail = 0, 0, 0, []
    for i in with_rec:
        a = asm['authority'][i]
        anchor_ok += int(len(a['timestamps_us']) == EVAL_FRAMES and int(a['timestamps_us'][20]) == i[1])
        res = E.ego_evaluation_eligibility(a['scenario'], a['timestamps_us'])
        if res['eligible'] and res['history_valid_mask'][20]:
            elig_ok += 1
        else:
            elig_fail.append([list(i), res['reasons']])
        all30 += int(len(res['future_scoring_mask']) == 30 and all(res['future_scoring_mask']))
    finite = sum(1 for i in with_rec if np.all(np.isfinite(asm['model_outputs'][i]['trajectories'][:, :30]))
                 and np.all(np.isfinite(asm['model_outputs'][i]['probabilities'])))
    by_day = {}
    for r in ev:
        by_day.setdefault(r['vehicle_day'], set()).add(r['recording_id'])
    return {'matched_recordings_in_eval_list': len(recs), 'matched_vehicle_days_in_eval_list': len(days),
            'recordings_per_vehicle_day_max': max(len(v) for v in by_day.values()) if by_day else 0,
            'eval_windows': len(ev), 'with_record': len(with_rec), 'coverage_gap': len(ev) - len(with_rec),
            'excluded_not_matched': asm['excluded_not_matched'],
            'references_available': ref_avail, 'references_unavailable': len(with_rec) - ref_avail, 'reference_unavailable_reasons': ref_reasons,
            'eligible': elig_ok, 'eligibility_failures': elig_fail, 'all_30_scoring_frames_valid': all30,
            'timestamps_51_and_frame20_equals_anchor': anchor_ok, 'model_outputs_finite': finite,
            'identities_sha256': asm['identities_sha256']}


def run_gate(ES, asm, truth):
    """A2: truth (center_gt_trajs, center_gt_trajs_mask) joined to the assembled inputs; score() unchanged."""
    if not getattr(truth, 'gate', None):
        raise BlindRefused('truth source without a passed split gate')
    h5_records = {}
    for row in asm['eval_list']:
        i = identity(row)
        if i not in asm['hist']:
            continue
        gt, mask = truth.get(wid_of(row))
        h5_records[i] = dict(asm['hist'][i], center_gt_trajs=np.asarray(gt), center_gt_trajs_mask=np.asarray(mask))
    rows = [{k: r[k] for k in ('recording_id', 'actual_anchor_timestamp_us', 'model_timestamps_sha256', 'vehicle_id', 'date')}
            for r in asm['eval_list']]
    return ES.score(rows, h5_records, asm['authority'], asm['model_outputs']), len(h5_records)


def jsonable(o):
    """score() returns dicts keyed by (vehicle_id, date) tuples; keys become 'vehicle_id|date', values unchanged."""
    if isinstance(o, dict):
        return {('|'.join(map(str, k)) if isinstance(k, tuple) else k): jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [jsonable(v) for v in o]
    return o


def _json_default(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, tuple):
        return list(o)
    raise TypeError(type(o))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('mode', choices=('rehearse', 'gate'))
    ap.add_argument('--window-list', required=True)
    ap.add_argument('--window-list-sha256', required=True)
    ap.add_argument('--matched', required=True)
    ap.add_argument('--matched-sha256', required=True)
    ap.add_argument('--scene-manifest', required=True)
    ap.add_argument('--scene-root', required=True)
    ap.add_argument('--cache', required=True)
    ap.add_argument('--ledger', required=True)
    ap.add_argument('--ledger-header-sha256', required=True)
    ap.add_argument('--cache-header-sha256', required=True)
    ap.add_argument('--scorer-dir', required=True)
    ap.add_argument('--eligibility', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--h5')
    ap.add_argument('--unlock-json')
    ap.add_argument('--expect-identities-sha256')
    a = ap.parse_args(argv)
    if sha256_file(os.path.join(a.ledger, 'HEADER.json')) != a.ledger_header_sha256:
        raise InvariantFailed('ledger HEADER.json SHA differs')
    if sha256_file(os.path.join(a.cache, 'HEADER.json')) != a.cache_header_sha256:
        raise InvariantFailed('cache HEADER.json SHA differs')
    cheader, _ = CB.cache_index(a.cache)
    if sha256_file(a.scene_manifest) != cheader['scene_manifest_sha256'] or sha256_file(a.window_list) != cheader['window_list_sha256']:
        raise InvariantFailed('scene manifest / window list differ from the ones cache_v2 was built on')
    ES, E = load_ego_scorer(a.scorer_dir, a.eligibility)
    asm = assemble(read_window_list(a.window_list, a.window_list_sha256), read_matched(a.matched, a.matched_sha256),
                   CB.read_manifest(a.scene_manifest), a.scene_root, a.cache, a.ledger)
    if a.mode == 'rehearse':
        rep = rehearse(ES, E, asm)
        json.dump(rep, open(a.out, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=_json_default)
        print(json.dumps(rep, sort_keys=True, default=_json_default))
        return 0
    if a.expect_identities_sha256 and asm['identities_sha256'] != a.expect_identities_sha256:
        raise InvariantFailed('evaluation identities differ from the A1 rehearsal')
    from cl131.scoring import H5Truth
    unlock = json.load(open(a.unlock_json, encoding='utf-8')) if a.unlock_json else None
    truth = H5Truth('dev', a.h5, a.cache, PURPOSE, unlock)        # refuses before the H5 is opened
    result, n_truth = run_gate(ES, asm, truth)
    truth.f.close()
    out = {'purpose': PURPOSE, 'unlock': truth.gate, 'truth_windows_read': n_truth, 'truth_fields': ['center_gt_trajs', 'center_gt_trajs_mask'],
           'identities_sha256': asm['identities_sha256'], 'excluded_not_matched': asm['excluded_not_matched'], 'score': jsonable(result)}
    json.dump(out, open(a.out, 'w', encoding='utf-8'), indent=1, sort_keys=True, default=_json_default)
    print(json.dumps(result['minimum_usability_gate'], sort_keys=True, default=_json_default))
    return 0


if __name__ == '__main__':
    sys.exit(main())
