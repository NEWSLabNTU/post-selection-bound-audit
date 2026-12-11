"""CL739 supplement 06 s2: per-recording contribution to the equivalent-sample reduction (label-free).

Same definitions as tools/coverage_stage0.py (d7acc25c...), any-two-windows identities, training weights:
  win_share(window) = 1 / (recordings of its vehicle-day x evaluation windows of its recording)   (core.Dev:117-119)
  slot entry w = share/14, candidate entry w = share/L_w, action entry w = share/(14 L_w)          (core.py:460-462)
  identity = (recording, object, role) / (recording, slot object, candidate object)
  E = sum_k W_k^2 - sum_i w_i^2 ; identity k's part W_k^2 - sum_{i in k} w_i^2 goes to its recording.
Self-checks: shares sum to 1; S^2/n_corr - S^2/n_ind from the coverage output equals E.
Inputs: the fetched eval_windows.csv, windows_index.csv, object_ids_cache.json; the coverage JSON for the cross-check.
usage: python -I -B tools/neff_by_recording.py EVAL_CSV WINDOWS_CSV OBJECT_IDS COVERAGE_JSON OUT_JSON
"""
import csv
import json
import math
import os
import statistics
import sys
from collections import Counter, defaultdict

ev_p, wi_p, ids_p, cov_p, out_p = sys.argv[1:6]
K = 14
ev = list(csv.DictReader(open(ev_p, newline='', encoding='utf-8')))
wi = list(csv.DictReader(open(wi_p, newline='', encoding='utf-8')))
obj = json.load(open(ids_p, encoding='utf-8'))
byid = {w['window_id']: w for w in obj['windows']}
cov = json.load(open(cov_p, encoding='utf-8'))

recs_of_day = defaultdict(set)
wins_of_rec = Counter()
rec_info = {}
for r in ev:
    recs_of_day[r['vehicle_day']].add(r['recording_id'])
    wins_of_rec[r['recording_id']] += 1
    rec_info[r['recording_id']] = (r['vehicle_day'], r['city_stratum'])
evrow = {r['window_id']: r for r in ev}
share = {}
for r in ev:
    share[r['window_id']] = 1.0 / (len(recs_of_day[r['vehicle_day']]) * wins_of_rec[r['recording_id']])

repl = [(r['window_id'], r['recording_id'], int(r['L_w'])) for r in wi]
n_repl_rec = Counter(rec for _, rec, _ in repl)
speeds = defaultdict(list)
for wid, rec, _ in repl:
    speeds[rec].append(float(evrow[wid]['ego_speed_t0_mps']))


def level_entries(level):
    for wid, rec, L in repl:
        s, ent = share[wid], byid[wid]
        sids, cids = ent['slot_ids'], ent['cand_ids']
        if len(sids) != K or len(cids) != L:
            raise SystemExit('object table shape differs for %s' % wid)
        if level == 'slot':
            for o in sids:
                yield rec, (rec, o), s / K
        elif level == 'cand':
            for i in cids:
                yield rec, (rec, i), s / L
        else:
            w = s / (K * L)
            for o in sids:
                for i in cids:
                    yield rec, (rec, o, i), w


out = {'inputs': {os.path.basename(p): None for p in (ev_p, wi_p, ids_p, cov_p)}, 'levels': {}}
import hashlib
for p in (ev_p, wi_p, ids_p, cov_p):
    out['inputs'][os.path.basename(p)] = hashlib.sha256(open(p, 'rb').read()).hexdigest()
for level in ('slot', 'cand', 'action'):
    W = defaultdict(float)
    W2in = defaultdict(float)
    cnt = Counter()
    S = 0.0
    sw2 = 0.0
    for rec, ident, w in level_entries(level):
        W[ident] += w
        W2in[ident] += w * w
        cnt[ident] += 1
        S += w
        sw2 += w * w
    E_rec = defaultdict(float)
    cov_entries = Counter()
    cov_ids = Counter()
    for k, Wk in W.items():
        if cnt[k] >= 2:
            E_rec[k[0]] += Wk * Wk - W2in[k]
            cov_entries[k[0]] += cnt[k]
            cov_ids[k[0]] += 1
    E = math.fsum(E_rec.values())
    sW2 = math.fsum(v * v for v in W.values())
    c = cov['levels'][level]['any_two']
    E_cov = S * S / c['n_corr_weighted'] - S * S / c['n_ind_weighted']
    shares = {r: E_rec[r] / E for r in E_rec}
    order = sorted(shares, key=lambda r: -shares[r])
    cum = {}
    acc = 0.0
    for n, r in enumerate(order, 1):
        acc += shares[r]
        if n in (1, 3, 5, 10):
            cum['top%d' % n] = acc
    rows = []
    for r in order[:10]:
        day, city = rec_info[r]
        sp = speeds[r]
        rows.append({'recording_id': r, 'vehicle_day': day, 'city_stratum': city, 'eval_windows': wins_of_rec[r],
                     'replaceable_windows': n_repl_rec[r], 'recordings_in_day': len(recs_of_day[day]),
                     'win_share': 1.0 / (len(recs_of_day[day]) * wins_of_rec[r]),
                     'slot_entry_weight': 1.0 / (len(recs_of_day[day]) * wins_of_rec[r]) / K,
                     'covered_entries': cov_entries[r], 'repeated_identities': cov_ids[r],
                     'ego_speed_t0_mps_median': statistics.median(sp), 'ego_speed_t0_mps_max': max(sp),
                     'share_of_E': shares[r]})
    out['levels'][level] = {
        'E': E, 'E_from_coverage_n_corr_n_ind': E_cov, 'E_relative_difference': abs(E - E_cov) / E_cov,
        'sum_of_shares': math.fsum(shares.values()), 'n_corr_recomputed': S * S / sW2, 'n_ind_recomputed': S * S / sw2,
        'n_corr_coverage': c['n_corr_weighted'], 'n_ind_coverage': c['n_ind_weighted'],
        'recordings_with_E': len(E_rec), 'cumulative': cum, 'top10': rows}
all_sp = [float(r['ego_speed_t0_mps']) for r in ev if r['replaceable'] == '1']
out['reference'] = {'ego_speed_t0_mps_all_replaceable_median': statistics.median(all_sp),
                    'recordings': len(wins_of_rec), 'vehicle_days': len(recs_of_day)}
if os.path.exists(out_p):
    raise SystemExit('output exists')
json.dump(out, open(out_p, 'w', encoding='utf-8'), indent=1)
print(json.dumps(out, indent=1))
