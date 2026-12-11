"""CL183 §2: cross-seed J difference (frozen registration 9bc95cf8 B2 item 4), three seeds.

Per window w (same window id in all three seeds' cl131.scoring windows.csv; same S0 input):
  jd_w = mean of |J_w^a(S0) - J_w^b(S0)| over the three seed pairs (1,2), (1,3), (2,3);
  sd_w = standard deviation (ddof = 1) of the three values J_w^1(S0), J_w^2(S0), J_w^3(S0).
Both are summarised by the three-level aggregation (window -> recording -> vehicle-day, day-equal; ego_scorer.aggregate
through the unchanged cl152_desc.agg).  General rules (B part) + addendum 1 item 3: jd is a window-level scalar's
day-equal mean -> nominal band (cl152_desc.band: stat_inference.analyze_effect, B = 1, city-stratified, the registered
five cities, 98.75 %); sd is a standard deviation -> point value only.
J_w(S0) is the windows.csv column J_S0_mm of each seed.  Nothing else is read.

usage: python -B cl183_jdiff.py --cl152 cl152_desc.py --scorer-dir DIR --stat-inference stat_inference.py --city-csv CSV
                                --windows-1 W1 --windows-2 W2 --windows-3 W3 --expect-1 SHA --expect-2 SHA --expect-3 SHA --out OUT.json
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import math
import os
import sys

CL152_SHA = '072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59'


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def load_cl152(path):
    if sha256_file(path) != CL152_SHA:
        raise SystemExit('cl152_desc.py SHA mismatch')
    sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
    spec = importlib.util.spec_from_file_location('cl152_desc', path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules['cl152_desc'] = mod
    spec.loader.exec_module(mod)
    return mod


def read(path, want):
    got = sha256_file(path)
    if got != want:
        raise SystemExit('%s SHA %s != %s' % (path, got, want))
    with open(path, newline='', encoding='utf-8') as f:
        return {r['window_id']: r for r in csv.DictReader(f)}, got


def main(argv=None):
    ap = argparse.ArgumentParser()
    for k in ('cl152', 'scorer-dir', 'stat-inference', 'city-csv', 'windows-1', 'windows-2', 'windows-3',
              'expect-1', 'expect-2', 'expect-3', 'out'):
        ap.add_argument('--' + k, required=True)
    a = ap.parse_args(argv)
    D = load_cl152(a.cl152)
    from cl131 import scoring as SC
    ES = SC.load_ego_scorer(a.scorer_dir)
    SI = D.load_stat_inference(a.stat_inference)
    city = D.load_city_map(a.city_csv)
    W, shas = {}, {}
    for s in ('1', '2', '3'):
        W[s], shas[s] = read(getattr(a, 'windows_' + s), getattr(a, 'expect_' + s))
    ids = sorted(W['1'])
    if not (set(W['1']) == set(W['2']) == set(W['3'])) or len(ids) != 2915:
        raise SystemExit('window sets differ or not 2915')
    rows, meta_bad = [], 0
    for w in ids:
        r1, r2, r3 = W['1'][w], W['2'][w], W['3'][w]
        if not (r1['vehicle_day'] == r2['vehicle_day'] == r3['vehicle_day'] and r1['recording_id'] == r2['recording_id'] == r3['recording_id']):
            meta_bad += 1
        j = [float(r1['J_S0_mm']), float(r2['J_S0_mm']), float(r3['J_S0_mm'])]
        jd = (abs(j[0] - j[1]) + abs(j[0] - j[2]) + abs(j[1] - j[2])) / 3.0
        m = sum(j) / 3.0
        sd = math.sqrt(sum((x - m) ** 2 for x in j) / 2.0)
        rows.append({'window_id': w, 'vehicle_day': r1['vehicle_day'], 'recording_id': r1['recording_id'], 'jd': jd, 'sd': sd})
    if meta_bad:
        raise SystemExit('%d windows: vehicle_day / recording differ across seeds' % meta_bad)
    out = {'definition': 'frozen registration B2 item 4; J_w(S0) = windows.csv J_S0_mm of each seed',
           'inputs': {'windows_seed1': [a.windows_1, shas['1']], 'windows_seed2': [a.windows_2, shas['2']],
                      'windows_seed3': [a.windows_3, shas['3']]},
           'code': {'cl183_jdiff_sha256': sha256_file(os.path.abspath(__file__)), 'cl152_desc_sha256': CL152_SHA,
                    'stat_inference_sha256': sha256_file(a.stat_inference), 'city_csv_sha256': sha256_file(a.city_csv)}}
    for f, lab, with_band in (('jd', 'mean over the three pairs of |J_w^s(S0) - J_w^s\'(S0)|', True),
                              ('sd', 'standard deviation (ddof = 1) of the three J_w(S0)', False)):
        g = D.agg(ES, rows, f)
        rec = {'label': lab, 'day_equal_mean': g['total'], 'n_windows': g['n_windows'], 'n_days': g['n_days'],
               'n_recordings': g['n_recordings']}
        if with_band:
            rec['band'] = D.band(SI, g, city)
        out[f] = rec
    with open(a.out, 'w', encoding='utf-8') as fo:
        json.dump(out, fo, indent=1, sort_keys=True)
    print(json.dumps({k: (v['day_equal_mean'] if isinstance(v, dict) and 'day_equal_mean' in v else None) for k, v in out.items()}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
