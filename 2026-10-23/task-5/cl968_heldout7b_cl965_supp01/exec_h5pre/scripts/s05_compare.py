"""CL968 supplement 05 item 5 and acceptance check P3: compare the rehearsal scenes with the existing dev scenes.
usage: python -I -B s05_compare.py --rows ROWS.json --out OUT_DIR --dev DEV_DIR --report REPORT.json
OUT_DIR / DEV_DIR: dataset roots holding scenarios/<name>.pkl (and dataset_summary.pkl).
Main comparison: for every scene file the rehearsal wrote, the dev file of the same name is compared by sha256;
if the digests differ, both pickles are decoded and compared field by field (dict keys, list lengths, array
shape/dtype/values with NaN == NaN, scalars). Differing leaves are counted per field path; dict keys that look like
ids (hex or digit strings) are replaced by '*' so paths aggregate across objects. A file name is also predicted per
row as sd_nuplan_v1.1_<start_token>.pkl (informational; used to map files to recording indices and for P3 pairs).
P3 control (run every time, independent of the main result):
  A same-anchor pair: DEV/scenarios/N1 compared with itself, read twice -> expected SAME;
  B mismatched pair: OUT/scenarios/N1 (DEV/scenarios/N1 if the rehearsal file is absent) compared with
    DEV/scenarios/N2 -> expected DIFFERENT with at least one differing field;
  N1, N2 = predicted names of the first two rows that exist in DEV.
  'P3 VERDICT: PASS' iff A is SAME and B is DIFFERENT.
Prints counts, verdicts and field paths; never a recording name (names here are scene tokens).
"""
import argparse, collections, hashlib, json, math, os, pickle, re, sys, time
import numpy as np

ap = argparse.ArgumentParser()
for a in ('--rows', '--out', '--dev', '--report'):
    ap.add_argument(a, required=True)
A = ap.parse_args()
IDKEY = re.compile(r'^(?:[0-9a-fA-F]{6,}|\d+|[0-9a-fA-F-]{8,})$')


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def nk(k):
    if isinstance(k, str):
        return '*' if IDKEY.match(k) else k
    return '<%s>' % type(k).__name__


def diff(a, b, path, acc, mx):
    if isinstance(a, np.generic) and isinstance(b, np.generic) and type(a) is type(b):
        a, b = a.item(), b.item()
    if type(a) is not type(b):
        acc[path + ' <type>'] += 1
        return
    if isinstance(a, dict):
        ka, kb = set(a), set(b)
        if ka != kb:
            acc[path + ' <keys>'] += len(ka ^ kb)
        for k in ka & kb:
            diff(a[k], b[k], path + '/' + nk(k), acc, mx)
    elif isinstance(a, (list, tuple)):
        if len(a) != len(b):
            acc[path + ' <len>'] += 1
        for x, y in zip(a, b):
            diff(x, y, path + '[]', acc, mx)
    elif isinstance(a, np.ndarray):
        if a.shape != b.shape or a.dtype != b.dtype:
            acc[path + ' <shape/dtype>'] += 1
            return
        if a.dtype.kind == 'O':
            for x, y in zip(a.ravel().tolist(), b.ravel().tolist()):
                diff(x, y, path + '[o]', acc, mx)
            return
        if a.dtype.kind in 'fc':
            ne = ~((a == b) | (np.isnan(a) & np.isnan(b)))
        else:
            ne = a != b
        n = int(np.count_nonzero(ne))
        if n:
            acc[path] += n
            if a.dtype.kind in 'fiu':
                d = np.abs(a[ne].astype(np.float64) - b[ne].astype(np.float64))
                d = d[np.isfinite(d)]
                if d.size:
                    mx[path] = max(mx.get(path, 0.0), float(d.max()))
    elif isinstance(a, float):
        if not (a == b or (math.isnan(a) and math.isnan(b))):
            acc[path] += 1
            if math.isfinite(a) and math.isfinite(b):
                mx[path] = max(mx.get(path, 0.0), abs(a - b))
    else:
        try:
            eq = bool(a == b)
        except Exception:
            eq = repr(a) == repr(b)
        if not eq:
            acc[path] += 1


def load(p):
    with open(p, 'rb') as f:
        return pickle.load(f)


def compare_pair(pa, pb):
    sa, sb = sha(pa), sha(pb)
    res = {'sha_equal': sa == sb, 'size_a': os.path.getsize(pa), 'size_b': os.path.getsize(pb)}
    if sa == sb:
        res.update(verdict='SAME', leaves=0, paths={}, maxabs={})
        return res
    acc, mx = collections.Counter(), {}
    diff(load(pa), load(pb), '', acc, mx)
    res.update(verdict='DIFFERENT' if acc else 'DIFFERENT_BYTES_SAME_FIELDS', leaves=sum(acc.values()),
               paths=dict(acc), maxabs=mx)
    return res


t0 = time.time()
rows = json.load(open(A.rows, encoding='utf-8'))['rows']
rec_idx = {}
for r in rows:
    rec_idx.setdefault(r['recording_id'], len(rec_idx) + 1)
pred = ['sd_nuplan_v1.1_%s.pkl' % r['start_token'] for r in rows]
name_to_sub = {n: rec_idx[r['recording_id']] for n, r in zip(pred, rows)}
osc, dsc = os.path.join(A.out, 'scenarios'), os.path.join(A.dev, 'scenarios')
out_names = sorted(n for n in os.listdir(osc) if n.endswith('.pkl')) if os.path.isdir(osc) else []
print('rows %d (subset recordings %d); predicted names present: in rehearsal output %d, in dev scenes %d'
      % (len(rows), len(rec_idx), sum(os.path.isfile(os.path.join(osc, n)) for n in pred),
         sum(os.path.isfile(os.path.join(dsc, n)) for n in pred)))
print('rehearsal scene files: %d; not among the predicted names: %d' % (len(out_names), len(set(out_names) - set(pred))))
REPORT = {'schema': 'cl968-s05-compare-report-v1', 'rows': len(rows), 'files': [], 'p3': {}}
verdicts = collections.Counter()
agg, agg_files, agg_max = collections.Counter(), collections.Counter(), {}
for i, n in enumerate(out_names, 1):
    d = os.path.join(dsc, n)
    if not os.path.isfile(d):
        verdicts['MISSING_IN_DEV'] += 1
        REPORT['files'].append({'i': i, 'name': n, 'verdict': 'MISSING_IN_DEV'})
        print('file %d (subset recording %s): MISSING_IN_DEV' % (i, name_to_sub.get(n, '?')))
        continue
    res = compare_pair(os.path.join(osc, n), d)
    verdicts[res['verdict']] += 1
    for p, c in res['paths'].items():
        agg[p] += c
        agg_files[p] += 1
    for p, v in res['maxabs'].items():
        agg_max[p] = max(agg_max.get(p, 0.0), v)
    REPORT['files'].append(dict(res, i=i, name=n, subset_recording=name_to_sub.get(n)))
    print('file %d (subset recording %s): %s, sizes %d / %d, differing leaves %d'
          % (i, name_to_sub.get(n, '?'), res['verdict'], res['size_a'], res['size_b'], res['leaves']))
print('main comparison: %s' % dict(sorted(verdicts.items())))
if agg:
    print('differing field paths (path: leaves over all files, files affected, max abs diff):')
    for p, c in agg.most_common(80):
        print('  %s: %d, %d files, %s' % (p or '<root>', c, agg_files[p], ('%.6g' % agg_max[p]) if p in agg_max else '-'))
    print('distinct differing paths: %d' % len(agg))
# dataset summary entries for the same names (informational)
try:
    so, sd_ = load(os.path.join(A.out, 'dataset_summary.pkl')), load(os.path.join(A.dev, 'dataset_summary.pkl'))
    sacc, smx, sn = collections.Counter(), {}, 0
    for n in out_names:
        if n in so and n in sd_:
            sn += 1
            diff(so[n], sd_[n], '', sacc, smx)
    print('dataset_summary entries compared: %d; differing leaves %d over %d paths' % (sn, sum(sacc.values()), len(sacc)))
    for p, c in sacc.most_common(20):
        print('  summary %s: %d' % (p or '<root>', c))
    REPORT['summary_compare'] = {'entries': sn, 'paths': dict(sacc)}
except Exception as e:
    print('dataset_summary comparison not done: %s' % type(e).__name__)
# P3 control
in_dev = [n for n in pred if os.path.isfile(os.path.join(dsc, n))]
if len(in_dev) >= 2:
    n1, n2 = in_dev[0], in_dev[1]
    ca = compare_pair(os.path.join(dsc, n1), os.path.join(dsc, n1))
    b_left = os.path.join(osc, n1) if os.path.isfile(os.path.join(osc, n1)) else os.path.join(dsc, n1)
    cb = compare_pair(b_left, os.path.join(dsc, n2))
    p3 = ca['verdict'] == 'SAME' and cb['verdict'] == 'DIFFERENT' and cb['leaves'] > 0
    print('P3 control A (same anchor, dev file read twice): %s' % ca['verdict'])
    print('P3 control B (mismatched anchors, %s file vs dev file of another anchor): %s, differing leaves %d, paths %d'
          % ('rehearsal' if b_left.startswith(osc) else 'dev', cb['verdict'], cb['leaves'], len(cb['paths'])))
    REPORT['p3'] = {'A': ca['verdict'], 'B': cb['verdict'], 'B_leaves': cb['leaves'], 'B_paths': len(cb['paths']),
                    'B_left': 'rehearsal' if b_left.startswith(osc) else 'dev'}
else:
    p3 = False
    print('P3 control not possible: fewer than 2 predicted names in dev scenes')
print('P3 VERDICT: %s' % ('PASS' if p3 else 'FAIL'))
REPORT['verdicts'] = dict(verdicts)
REPORT['paths'] = dict(agg)
REPORT['seconds'] = round(time.time() - t0, 3)
with open(A.report, 'x', encoding='utf-8') as f:
    json.dump(REPORT, f, indent=1, sort_keys=True, default=str)
print('compare seconds %.1f' % (time.time() - t0))
