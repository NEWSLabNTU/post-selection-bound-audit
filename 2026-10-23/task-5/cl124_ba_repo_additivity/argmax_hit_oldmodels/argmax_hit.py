"""Exploratory, old frozen SF/WF on Val100 (ML course data). Ruling 2026-11-10 11:17 item 1.
Reconstruct each scene's K x L gain table D from outer_action_scores_v2.csv (raveled row-major, rows = outgoing o),
validate against b4_additive.csv R2, then: does the additive (row+column) fit's argmax hit the exact argmax?
No new forward passes; reads only existing CSVs."""
import csv, hashlib, sys, json
import numpy as np
SRC = sys.argv[1]; B4 = sys.argv[2]; OUT = sys.argv[3]
shape = {}; r2ref = {}
for r in csv.DictReader(open(B4)):
    k, l = [int(t) for t in r['shape'].strip('()').split(',')]
    shape[(r['model'], r['sid'])] = (k, l); r2ref[(r['model'], r['sid'])] = float(r['R2'])
vals = {}
first_method = {}
for r in csv.DictReader(open(SRC)):
    key = (r['model'], r['sid'])
    if key not in shape: continue
    fm = first_method.setdefault(key, r['method'])
    if r['method'] != fm: continue
    vals.setdefault(key, {})[int(r['action_index'])] = float(r['D'])
def addfit(D):
    return D.mean(1, keepdims=True) + D.mean(0, keepdims=True) - D.mean()
def cross_fit(D, rng):
    k, l = D.shape; ro = rng.integers(k); ci = rng.integers(l)
    # one full row ro + one full column ci (K+L-1 cells): exact identification of a_o + b_i up to constant
    a = D[:, ci] - D[ro, ci]; b = D[ro, :]
    return a[:, None] + b[None, :]
rows = []; maxdev = 0.0
for key, (k, l) in sorted(shape.items()):
    v = vals.get(key, {})
    if len(v) != k * l: rows.append(dict(model=key[0], sid=key[1], status='incomplete', n=len(v), need=k * l)); continue
    D = np.array([v[j] for j in range(k * l)]).reshape(k, l)
    F = addfit(D); sst = ((D - D.mean()) ** 2).sum()
    r2 = 1 - ((D - F) ** 2).sum() / sst; maxdev = max(maxdev, abs(r2 - r2ref[key]))
    dmax = D.max(); H = max(0.0, dmax)
    j_add = int(np.argmax(F)); hit = float(D.ravel()[j_add] >= dmax - 1e-12)
    pct = float((D.ravel() <= D.ravel()[j_add]).mean())
    share = float(D.ravel()[j_add] / H) if H > 0 else float('nan')
    seed = int.from_bytes(hashlib.sha256(f"20261110|{key[0]}|{key[1]}|cross".encode()).digest()[:8], 'little')
    rng = np.random.default_rng(seed); R = 200; hits = []; shares = []
    for _ in range(R):
        G = cross_fit(D, rng); jj = int(np.argmax(G))
        hits.append(float(D.ravel()[jj] >= dmax - 1e-12))
        shares.append(float(D.ravel()[jj] / H) if H > 0 else float('nan'))
    m = k + l - 1; nmax = int((D.ravel() >= dmax - 1e-12).sum())
    p_rand = 1 - np.prod([(k * l - nmax - t) / (k * l - t) for t in range(m)]) if m < k * l else 1.0
    rows.append(dict(model=key[0], sid=key[1], status='ok', K=k, L=l, R2=r2, H=H, add_hit=hit, add_pct=pct, add_share=share,
                     cross_hit=float(np.mean(hits)), cross_share=float(np.nanmean(shares)) if H > 0 else float('nan'),
                     rand_hit_same_budget=float(p_rand), budget=m, cells=k * l))
with open(OUT + '.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=sorted({c for r in rows for c in r})); w.writeheader(); w.writerows(rows)
summ = {'max_abs_R2_deviation_vs_b4': maxdev}
for mdl in ['SF', 'WF']:
    ok = [r for r in rows if r['model'] == mdl and r['status'] == 'ok']
    hp = [r for r in ok if r['H'] > 0]
    def md(x): return float(np.median(x)) if len(x) else None
    def mn(x): return float(np.mean(x)) if len(x) else None
    summ[mdl] = dict(n_scenes=len(ok), n_H_pos=len(hp),
        add_hit_rate=mn([r['add_hit'] for r in ok]), add_pct_median=md([r['add_pct'] for r in ok]),
        add_share_median_Hpos=md([r['add_share'] for r in hp]), add_share_mean_Hpos=mn([r['add_share'] for r in hp]),
        cross_hit_rate=mn([r['cross_hit'] for r in ok]), cross_share_median_Hpos=md([r['cross_share'] for r in hp]),
        rand_hit_same_budget_mean=mn([r['rand_hit_same_budget'] for r in ok]),
        budget_over_cells_median=md([r['budget'] / r['cells'] for r in ok]),
        add_hit_rate_R2_ge_0p9=mn([r['add_hit'] for r in ok if r['R2'] >= 0.9]),
        add_hit_rate_R2_lt_0p9=mn([r['add_hit'] for r in ok if r['R2'] < 0.9]),
        n_R2_lt_0p9=len([r for r in ok if r['R2'] < 0.9]),
        incomplete=len([r for r in rows if r['model'] == mdl and r['status'] != 'ok']))
json.dump(summ, open(OUT + '_summary.json', 'w'), indent=1)
print(json.dumps(summ, indent=1))
