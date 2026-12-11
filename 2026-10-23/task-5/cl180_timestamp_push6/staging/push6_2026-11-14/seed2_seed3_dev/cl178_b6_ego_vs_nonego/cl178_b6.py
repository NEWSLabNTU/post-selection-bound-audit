"""CL178: registered B6 - ego vs non-ego baseline ADE on the new dev H5 (S0 input, matmul highest), one seed per run.

Model loading and forward: cl131.model_adapter.load_checkpoint_model / LabelFreeAutoBot.forward (as the CL165 ledger).
Inputs: the H5 record's whitelisted fields only (cl131.cache_build.H5InputSource).  Records:
  ego      = the 2,915 groups bound to the dev windows in cache_v2 (meta h5_group, sdc_id);
  non-ego  = every other group of the H5 (expected 30,763, all center_objects_type 1 = VEHICLE).
Two forward paths, both label-free and done before any truth is opened:
  primary (ego only) : the ledger's first batch of the window is rebuilt - S0 from the H5 record (checked bit-equal to
                       cache_v2), actions[:batch] by cl131.semantics.build_actions - so the reconciliation with the
                       scoring outputs tests the input path with the batch held fixed (A4: batch composition changes
                       outputs within 1e-3 m, which T5's 1e-5 m does not cover);
  generic (all)      : all 33,678 records in sorted group order, consecutive batches of --batch-size records.
B6 values: ego from the primary path, non-ego from the generic path.  The ego generic-minus-primary difference is
reported as a check only.
Truth (run mode only): cl131.common.check_split('dev', 'scoring', unlock) before the H5 is opened for truth; only
center_gt_trajs and center_gt_trajs_mask are read.  Metrics: ego_scorer.multimodal_metrics on mask[:30] (its own ADE
over valid scoring frames); records with no valid scoring frame are counted and left out (ADE undefined).
Aggregation: ego_scorer.aggregate (window -> recording -> vehicle-day, equal day weight; for non-ego the record takes
the window's place: record -> recording -> vehicle-day).  vehicle_day from the registered development_v2_full_recordings
table via the H5 record's scenario_id -> scene manifest -> recording_id.
Outputs carry no time stamps (timing goes to stderr), so two runs can be compared byte for byte.
"""
import argparse
import csv
import importlib.util
import json
import math
import os
import sys

import numpy as np

from cl131 import cache_build as CB
from cl131 import ledger as L
from cl131 import scoring as SC
from cl131 import semantics as S
from cl131.common import (AGENT_FIELDS, WINDOW_FIELDS, A_S0, SCORE_FRAMES, H5_TRUTH_FIELDS, InvariantFailed, check_split,
                          guard_path, load_json, read_jsonl, sha256_file)

CITY_SHA = '8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df'
STAT_SHA = 'f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df'
TOL_RECON_MM = 1e-5 * 1000.0          # T5: 1e-5 m
N_RECORDS, N_EGO, N_NONEGO = 33678, 2915, 30763
VEHICLE = 1                            # UniTraj object type code (cache_build._type_code: 1 veh)


def log(msg):
    print('[cl178] ' + msg, file=sys.stderr, flush=True)


# ------------------------------------------------------------------------------------------------ records
def record_table(a):
    cheader, crows = CB.cache_index(a.cache)
    if sha256_file(a.provenance) != cheader['provenance_sha256']:
        raise InvariantFailed('provenance SHA differs from the cache_v2 header')
    if sha256_file(a.scene_manifest) != cheader['scene_manifest_sha256']:
        raise InvariantFailed('scene manifest SHA differs from the cache_v2 header')
    if sha256_file(a.city_csv) != CITY_SHA:
        raise InvariantFailed('city table SHA differs')
    prov = {}
    for line in read_jsonl(a.provenance):
        g = line['group_name']
        if g in prov:
            raise InvariantFailed('provenance: group %s twice' % g)
        prov[g] = {'group': g, 'scenario_id': str(line['scenario_id']), 'center_id': str(line['center_objects_id'])}
    scen = {}
    for s in load_json(a.scene_manifest)['scenes']:
        scen[str(s['scenario_id'])] = s
    rec2day = {}
    with open(a.city_csv, newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            rec2day[r['recording_id']] = r['vehicle_day']
    ego = {}
    for wid, row in crows.items():
        meta, _ = CB.load_window(a.cache, dict(row, npz_file=None))
        if meta['status'] != 'cached':
            raise InvariantFailed('%s: cache status %s' % (wid, meta['status']))
        ego[meta['h5_group']] = (wid, meta)
    out = []
    for g in sorted(prov):
        p = prov[g]
        s = scen[p['scenario_id']]
        rec = str(s['recording_id'])
        r = dict(p, recording_id=rec, vehicle_day=rec2day[rec], kind='ego' if g in ego else 'nonego', window_id='')
        if g in ego:
            wid, meta = ego[g]
            if meta['sdc_id'] != p['center_id'] or meta['recording_id'] != rec or meta['vehicle_day'] != r['vehicle_day'] \
                    or str(meta['scenario_id']) != p['scenario_id']:
                raise InvariantFailed('%s: ego record %s differs from the cache meta' % (wid, g))
            r['window_id'] = wid
        out.append(r)
    return out, ego, crows


def check_counts(records, source):
    n_e = sum(1 for r in records if r['kind'] == 'ego')
    n_n = len(records) - n_e
    types = {}
    for r in records:
        t = int(np.asarray(source.read(r['group'], ('center_objects_type',))['center_objects_type']).reshape(()))
        types.setdefault(r['kind'], {}).setdefault(t, 0)
        types[r['kind']][t] += 1
    res = {'records': len(records), 'ego': n_e, 'nonego': n_n, 'center_objects_type': types}
    res['ok'] = (len(records) == N_RECORDS and n_e == N_EGO and n_n == N_NONEGO
                 and set(types.get('nonego', {})) == {VEHICLE})
    return res


def per_recording_counts(records):
    c = {}
    for r in records:
        if r['kind'] == 'nonego':
            c[r['recording_id']] = c.get(r['recording_id'], 0) + 1
    v = np.array(sorted(c.values()), dtype=np.float64)
    return {'recordings_with_nonego': len(c), 'min': float(v.min()), 'median': float(np.median(v)), 'max': float(v.max())}


# ------------------------------------------------------------------------------------------------ forward
def read_inputs(source, group):
    return source.read(group, AGENT_FIELDS + WINDOW_FIELDS)


def ego_primary(adapter, source, cache, crow, meta, batch_size):
    """Ledger-identical first batch of the window; returns (traj[6,30,2], probs[6]) of its S0 row."""
    h = read_inputs(source, meta['h5_group'])
    _, arrays = CB.load_window(cache, crow)
    for f in AGENT_FIELDS:
        if not S.arrays_equal(np.asarray(h[f]), arrays['s0_' + f]):
            raise InvariantFailed('%s: H5 %s differs from cache_v2 S0' % (meta['window_id'], f))
    for f in WINDOW_FIELDS:
        if not S.arrays_equal(np.asarray(h[f]), arrays['w_' + f]):
            raise InvariantFailed('%s: H5 %s differs from cache_v2' % (meta['window_id'], f))
    s0 = {f: np.asarray(h[f]) for f in AGENT_FIELDS}
    cand = {f: arrays['cand_' + f] for f in AGENT_FIELDS}
    acts = S.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
    chunk = acts[:batch_size]
    if chunk[0][0] != A_S0:
        raise InvariantFailed('%s: first action is not S0' % meta['window_id'])
    built = S.build_actions(s0, cand, chunk)
    mp, mm = np.asarray(h['map_polylines']), np.asarray(h['map_polylines_mask'])
    b = len(chunk)
    t, p = adapter.forward(built['obj_trajs'], built['obj_trajs_mask'], np.broadcast_to(mp, (b,) + mp.shape),
                           np.broadcast_to(mm, (b,) + mm.shape), np.zeros(b, dtype=np.int64))
    return np.ascontiguousarray(t[0, :, :SCORE_FRAMES, :2]), np.array(p[0])


def generic_forward(adapter, source, groups, batch_size):
    traj = np.empty((len(groups), 6, SCORE_FRAMES, 2), dtype=np.float32)
    probs = np.empty((len(groups), 6), dtype=np.float32)
    for start in range(0, len(groups), batch_size):
        hs = [read_inputs(source, g) for g in groups[start:start + batch_size]]
        stack = {f: np.stack([np.asarray(h[f]) for h in hs]) for f in ('obj_trajs', 'obj_trajs_mask', 'map_polylines', 'map_polylines_mask')}
        ti = np.array([int(np.asarray(h['track_index_to_predict']).reshape(())) for h in hs], dtype=np.int64)
        t, p = adapter.forward(stack['obj_trajs'], stack['obj_trajs_mask'], stack['map_polylines'], stack['map_polylines_mask'], ti)
        traj[start:start + len(hs)] = t[:, :, :SCORE_FRAMES, :2]
        probs[start:start + len(hs)] = p
        if (start // batch_size) % 50 == 0:
            log('generic %d / %d' % (start + len(hs), len(groups)))
    return traj, probs


class TruthReader:
    """Split gate first, then only center_gt_trajs / center_gt_trajs_mask by group name."""

    def __init__(self, h5_path, unlock):
        self.gate = check_split('dev', 'scoring', unlock)
        import h5py
        self.f = h5py.File(guard_path(h5_path), 'r')

    def get(self, group):
        g = self.f[group]
        return np.asarray(g['center_gt_trajs'][()]), np.asarray(g['center_gt_trajs_mask'][()])


# ------------------------------------------------------------------------------------------------ summary
def agg(ES, rows, field):
    a = ES.aggregate([{'identity': r['group'], 'vehicle_id': r['vehicle_day'], 'date': r['vehicle_day'],
                       'recording_id': r['recording_id'], field: r[field]} for r in rows], field)
    return a


def band(SI, a, city):
    rows = [{'city': city[d[0]], 'vehicle_day': d[0], 'B': 1.0, 'D': v} for d, v in sorted(a['days'].items())]
    e = SI.analyze_effect(rows, expected_cities=SI.EXPECTED_CITIES)
    return {'usable': bool(e['usable']), 'theta_hat': e['theta_hat'], 'ci_low': e['ci_low'], 'ci_high': e['ci_high'],
            'q': e.get('q'), 'se': e['se'], 'interval_quantile': e['interval_quantile'], 'reasons': list(e['reasons']),
            'city_sizes': e['city_sizes']}


def load_si(path):
    if sha256_file(path) != STAT_SHA:
        raise InvariantFailed('stat_inference.py SHA differs')
    spec = importlib.util.spec_from_file_location('stat_inference_f102a34b', path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def city_of_day(path):
    c = {}
    with open(path, newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            if c.setdefault(r['vehicle_day'], r['city']) != r['city']:
                raise InvariantFailed('vehicle_day %s has two cities' % r['vehicle_day'])
    return c


def reconcile(rows, window_table):
    w = {r['window_id']: r for r in csv.DictReader(open(window_table, newline='', encoding='utf-8'))}
    d = {'top1': 0.0, 'min': 0.0}
    n = 0
    for r in rows:
        x = w[r['window_id']]
        d['top1'] = max(d['top1'], abs(float(x['S0_top1']) - r['top1_ade_mm']))
        d['min'] = max(d['min'], abs(float(x['S0_min']) - r['min_ade_mm']))
        n += 1
    return {'windows': n, 'window_table_windows': len(w), 'max_abs_diff_mm': d, 'tolerance_mm': TOL_RECON_MM,
            'ok': n == N_EGO and len(w) == N_EGO and max(d.values()) <= TOL_RECON_MM}


def fmt(v):
    return repr(v) if isinstance(v, float) else ('' if v is None else str(v))


# ------------------------------------------------------------------------------------------------ main
def load_model(a):
    from cl131.model_adapter import load_checkpoint_model
    return load_checkpoint_model(a.unitraj_root, load_json(a.bound_json), a.checkpoint, a.checkpoint_sha256, 'cuda:0', 'highest')


def preflight(a):
    """Label-free: record table, counts, ego H5 = cache, and the primary path reproducing the ledger S0 bit for bit
    on the first --check-windows windows."""
    records, ego, crows = record_table(a)
    source = CB.H5InputSource(a.h5)
    counts = check_counts(records, source)
    adapter = load_model(a)
    lrows = L._ledger_rows(a.ledger)
    lheader = load_json(os.path.join(a.ledger, 'HEADER.json'))
    if int(lheader['batch_size']) != a.batch_size:
        raise InvariantFailed('ledger batch size %s != %d' % (lheader['batch_size'], a.batch_size))
    if lheader['model']['checkpoint_sha256'] != a.checkpoint_sha256:
        raise InvariantFailed('ledger checkpoint differs')
    same = 0
    egos = sorted(ego.items(), key=lambda kv: kv[1][0])[:a.check_windows]
    for g, (wid, meta) in egos:
        t, p = ego_primary(adapter, source, a.cache, crows[wid], meta, a.batch_size)
        arrays, side = L.load_shard(a.ledger, lrows[wid])
        j = int(np.flatnonzero(arrays['a_type'] == A_S0)[0])
        same += int(np.array_equal(t, arrays['traj'][j, :, :SCORE_FRAMES, :2]) and np.array_equal(p, arrays['probs'][j]))
    out = {'counts': counts, 'per_recording_nonego': per_recording_counts(records),
           'ledger_s0_bit_equal': {'checked': len(egos), 'equal': same}, 'model': adapter.identity}
    out['ok'] = counts['ok'] and same == len(egos)
    print(json.dumps(out, indent=1, sort_keys=True))
    return 0 if out['ok'] else 3


def run(a):
    records, ego, crows = record_table(a)
    source = CB.H5InputSource(a.h5)
    counts = check_counts(records, source)
    if not counts['ok']:
        raise InvariantFailed('record counts: %s' % json.dumps(counts))
    adapter = load_model(a)
    ES = SC.load_ego_scorer(a.scorer_dir)
    SI = load_si(a.stat_inference)
    city = city_of_day(a.city_csv)
    log('primary ego forward')
    prim = {}
    for g, (wid, meta) in sorted(ego.items()):
        prim[g] = ego_primary(adapter, source, a.cache, crows[wid], meta, a.batch_size)
    groups = [r['group'] for r in records]
    log('generic forward')
    gtraj, gprobs = generic_forward(adapter, source, groups, a.batch_size)
    source.close()
    log('truth')
    truth = TruthReader(a.h5, load_json(a.unlock_json))      # split gate before the H5 is opened for truth
    rows, none_valid, partial = [], [], 0
    gen_diff = {'top1': 0.0, 'min': 0.0}
    for k, r in enumerate(records):
        gt, mask = truth.get(r['group'])
        m30 = np.asarray(mask)[:SCORE_FRAMES]
        nv = int(np.count_nonzero(m30))
        row = dict(r, n_valid_30=nv, top1_ade_mm=None, min_ade_mm=None, top1_mode=None)
        if r['kind'] == 'ego' and nv != SCORE_FRAMES:
            raise InvariantFailed('%s: ego scoring frames not all valid' % r['window_id'])
        if nv == 0:
            none_valid.append(r['group'])
            rows.append(row)
            continue
        partial += int(nv < SCORE_FRAMES)
        if r['kind'] == 'ego':
            if nv != SCORE_FRAMES:
                raise InvariantFailed('%s: ego scoring frames not all valid' % r['window_id'])
            t, p = prim[r['group']]
            mg = ES.multimodal_metrics(gtraj[k], gprobs[k], gt, m30)
        else:
            t, p = gtraj[k], gprobs[k]
        m = ES.multimodal_metrics(t, p, gt, m30)
        row.update(top1_ade_mm=float(m['top1_ade']), min_ade_mm=float(m['min_ade']), top1_mode=int(m['top1_mode']))
        if r['kind'] == 'ego':
            gen_diff['top1'] = max(gen_diff['top1'], abs(mg['top1_ade'] - row['top1_ade_mm']))
            gen_diff['min'] = max(gen_diff['min'], abs(mg['min_ade'] - row['min_ade_mm']))
        rows.append(row)
    truth.f.close()
    cols = ['group', 'kind', 'scenario_id', 'center_id', 'recording_id', 'vehicle_day', 'window_id', 'n_valid_30',
            'top1_ade_mm', 'min_ade_mm', 'top1_mode']
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, 'records.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(cols)
        for r in rows:
            w.writerow([fmt(r[c]) for c in cols])
    egorows = [r for r in rows if r['kind'] == 'ego']
    nonrows = [r for r in rows if r['kind'] == 'nonego' and r['top1_ade_mm'] is not None]
    rec = reconcile(egorows, a.window_table)
    summ = {'checkpoint_sha256': a.checkpoint_sha256, 'counts': counts, 'per_recording_nonego': per_recording_counts(records),
            'truth_gate': truth.gate, 'truth_records_read': len(records),
            'nonego_no_valid_scoring_frame': len(none_valid), 'records_partial_scoring_mask': partial,
            'ego_generic_minus_primary_max_abs_mm': gen_diff, 'reconcile_ego_vs_window_table': rec, 'b6': {}}
    for kind, rr in (('ego', egorows), ('nonego', nonrows)):
        for field in ('top1_ade_mm', 'min_ade_mm'):
            ag = agg(ES, rr, field)
            item = {'total': ag['total'], 'n_records': ag['n_windows'], 'n_recordings': ag['n_recordings'], 'n_days': ag['n_days']}
            if kind == 'ego':
                item['band'] = band(SI, ag, city)
            summ['b6']['%s|%s' % (kind, field)] = item
    for field in ('top1_ade_mm', 'min_ade_mm'):
        summ['b6']['nonego_minus_ego|%s' % field] = summ['b6']['nonego|' + field]['total'] - summ['b6']['ego|' + field]['total']
    summ['ok'] = rec['ok']
    with open(os.path.join(a.out, 'SUMMARY.json'), 'w', encoding='utf-8') as f:
        json.dump(summ, f, indent=1, sort_keys=True, ensure_ascii=False)
    log('done ok=%s' % rec['ok'])
    return 0 if rec['ok'] else 3


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL178 B6 ego vs non-ego baseline ADE (one seed)')
    ap.add_argument('mode', choices=('preflight', 'run'))
    for k in ('h5', 'provenance', 'scene-manifest', 'city-csv', 'cache', 'ledger', 'unitraj-root', 'bound-json',
              'checkpoint', 'checkpoint-sha256', 'scorer-dir', 'stat-inference'):
        ap.add_argument('--' + k, required=True)
    ap.add_argument('--batch-size', type=int, required=True)
    ap.add_argument('--window-table')
    ap.add_argument('--unlock-json')
    ap.add_argument('--out')
    ap.add_argument('--check-windows', type=int, default=20)
    a = ap.parse_args(argv)
    return preflight(a) if a.mode == 'preflight' else run(a)


if __name__ == '__main__':
    sys.exit(main())
