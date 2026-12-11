"""CL773 reviewer recompute of CL772 M item: from the executor's day series (s38 output, DAYS_SHA256 checked) and the local
stat_inference f102a34b, my own implementation of the range (same algorithm as check_bound_cl772.py) for all 33 per-system and
migration series; compare stored band reproduction and the executor's ranges in M_BANDS_run1.json."""
import sys, json, math, hashlib, importlib.util, numpy as np
s38, mb, sip = sys.argv[1:4]
L = open(s38, encoding='utf-8').read().split('\n')
assert hashlib.sha256((L[27] + '\n').encode()).hexdigest() == L[29].split()[1]
D = json.loads(L[27])
spec = importlib.util.spec_from_file_location('si', sip); SI = importlib.util.module_from_spec(spec); sys.modules['si'] = SI; spec.loader.exec_module(SI)
print('stat_inference', hashlib.sha256(open(sip, 'rb').read()).hexdigest()[:8])
K = math.ceil(SI.BONFERRONI_TAIL_QUANTILE * 10000) - 1
def rng_of(y, beta, city, days):
    rows = [{'city': c, 'vehicle_day': v, 'B': 1.0, 'D': float(x)} for c, v, x in zip(city, days, y)]
    e = SI.analyze_effect(rows, expected_cities=SI.EXPECTED_CITIES)
    order = sorted(range(len(y)), key=lambda i: (SI.utf8_key(city[i]), SI.utf8_key(days[i])))
    g = {}
    for i in order: g.setdefault(city[i], []).append(i)
    N = len(y); n = {c: len(v) for c, v in g.items()}; w = {c: n[c] / N for c in g}
    y = np.asarray(y, float); be = np.asarray(beta, float)
    b = sum(w[c] * be[g[c]].mean() for c in g)
    S = math.sqrt(sum(w[c] ** 2 * (be[g[c]] ** 2).sum() / (n[c] * (n[c] - 1)) for c in g))
    bun = SI.make_index_bundle(n); th, se = e['theta_hat'], e['se']
    R = 10000; ts = np.zeros(R); bs = np.zeros(R); s2 = np.zeros(R); var = np.zeros(R); sel = {}
    for c in bun.cities:
        idx = bun.indices[c]; yy = y[g[c]][idx]; bb = be[g[c]][idx]
        ts += w[c] * yy.mean(1); bs += w[c] * bb.mean(1); s2 += w[c] ** 2 * (bb ** 2).sum(1) / (n[c] * (n[c] - 1)); sel[c] = yy
    for c in bun.cities: var += w[c] ** 2 * np.var(sel[c] - ts[:, None], axis=1, ddof=1) / n[c]
    sst = np.sqrt(var); t = np.abs((ts - th) / sst); Ss = np.sqrt(s2)
    with np.errstate(divide='ignore'):
        Dl = np.where(sst > Ss, (bs + b + t * Ss) / (sst - Ss), np.inf)
    qh = np.sort(t + Dl)[K]; ql = np.sort(np.maximum(t - Dl, 0))[K]
    lo = (th - b - qh * (se + S), th + b - ql * max(se - S, 0)); hi = (th - b + ql * max(se - S, 0), th + b + qh * (se + S))
    return e, b, S, lo, hi
MB = json.load(open(mb))
rows = MB['rows']
print('M_BANDS rows', len(rows), 'keys', list(rows[0].keys())[:30])
P7 = json.load(open(sys.argv[4]))
delta = P7['delta_mm']
seeds = D['seeds']; mig = D['migration']
series = []
for s in seeds:
    for r, v in seeds[s]['series'].items(): series.append(('per_system', s, r, v))
for r in seeds['20261006']['series']:
    vs = [seeds[s]['series'][r] for s in seeds]
    assert all(v['days'] == vs[0]['days'] and v['city'] == vs[0]['city'] for v in vs)
    series.append(('three_system', None, r, {'days': vs[0]['days'], 'city': vs[0]['city'],
        'y': [sum(v['y'][i] for v in vs) / 3.0 for i in range(len(vs[0]['y']))],
        'beta': [sum(v['beta'][i] for v in vs) / 3.0 for i in range(len(vs[0]['y']))]}))
for k, v in mig.items(): series.append(('migration', None, k, v))
def find(kind, seed, r):
    for x in rows:
        if x.get('kind') != kind: continue
        if kind == 'per_system' and (x.get('seed') != seed or x.get('reading') != r): continue
        if kind == 'three_system' and x.get('reading') != r: continue
        if kind == 'migration' and x.get('reading') != r and x.get('direction') != r: continue
        return x
side = lambda x: (x > 0, x > delta)
worst = []; mism = 0; n = 0
for kind, s, r, v in series:
    if kind == 'three_system' and r == 'H':
        continue
    e, b, S, lo, hi = rng_of(v['y'], v['beta'], v['city'], v['days'])
    x = find(kind, s, r)
    if x is None: print('NO ROW', kind, s, r); mism += 1; continue
    st = x['stored']
    rep = abs(e['ci_low'] - st['low']) <= 1e-9 * max(1, abs(st['low'])) and abs(e['ci_high'] - st['high']) <= 1e-9 * max(1, abs(st['high'])) and e['bootstrap_index_sha256'] == st['sha']
    agree = all(abs(a - c) <= 1e-9 * max(1, abs(c)) for a, c in zip(list(lo) + list(hi), x['lo_range'] + x['hi_range']))
    unchanged = side(lo[0]) == side(lo[1]) == side(st['low']) and side(hi[0]) == side(hi[1]) == side(st['high']) and side(e['theta_hat'] - b) == side(e['theta_hat'] + b) == side(e['theta_hat'])
    dist = min(min(abs(z), abs(z - delta)) for z in list(lo) + list(hi))
    worst.append((dist, kind, s, r, lo, hi)); n += 1
    if not (rep and agree and unchanged): mism += 1; print('MISMATCH', kind, s, r, rep, agree, unchanged)
print('series checked', n, 'mismatch', mism)
for w in sorted(worst, key=lambda t: t[0])[:3]: print('nearest %.6f' % w[0], w[1], w[2], w[3], 'lo', [round(z, 6) for z in w[4]], 'hi', [round(z, 6) for z in w[5]])
