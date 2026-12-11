"""CL314: coverage of the 95% percentile bootstrap interval for a scenario-equal mean, using the nuPlan dev
per-window contrasts of CL259 as the population (label-free: reads delivered per-window totals only).
Criterion written in the ledger at 2026-11-19 11:23 before this was run: switch to BCa if any one-sided tail
error exceeds 4% (nominal 2.5%) for any of the three contrasts; otherwise keep the percentile interval."""
import csv, json, hashlib, sys
import numpy as np
R9 = 'cl259_direction_prior_selection_controls/results/real/out'
SEEDS = ('20261006', '20261007', '20261008')
COLS = ('total|baseline', 'total|N6|F0', 'total|S|F0')
N, B, REPS = 5858, 2000, 2000
def sha(p):
    h = hashlib.sha256(); h.update(open(p, 'rb').read()); return h.hexdigest()
tabs, shas = [], {}
for s in SEEDS:
    p = '%s/PER_WINDOW_s%s.csv' % (R9, s); shas[p] = sha(p)
    with open(p, newline='') as f:
        r = list(csv.reader(f))
    h = r[0]; ix = [h.index(c) for c in COLS]
    tabs.append({row[0]: [float(row[i]) for i in ix] for row in r[1:]})
ids = sorted(tabs[0]); assert all(sorted(t) == ids for t in tabs)
A = np.mean([[t[w] for w in ids] for t in tabs], axis=0)          # (2915, 3) three-seed mean per window
pop = np.stack([A[:, 1] - A[:, 0], A[:, 2] - A[:, 1], A[:, 2] - A[:, 0]], axis=1)   # N6-base, S-N6, S-base
names = ('N6 - baseline', 'S - N6', 'S - baseline')
mu = pop.mean(axis=0)
idx = np.random.Generator(np.random.PCG64(20261115)).integers(0, N, size=(B, N))
C = np.zeros((B, N)); 
for b in range(B):
    C[b] = np.bincount(idx[b], minlength=N)
del idx
rng = np.random.Generator(np.random.PCG64(20261119))
below = np.zeros(3, int); above = np.zeros(3, int); width = np.zeros(3)
for rep in range(REPS):
    X = pop[rng.integers(0, len(pop), size=N)]                      # one synthetic dataset of N windows
    boot = (C @ X) / N                                              # (B, 3) bootstrap means, shared draws
    lo, hi = np.quantile(boot, [0.025, 0.975], axis=0)
    below += (mu < lo); above += (mu > hi); width += hi - lo
out = {'n_population_windows': int(len(pop)), 'N': N, 'B': B, 'reps': REPS, 'level': 0.95,
       'inputs_sha256': shas, 'mc_se_of_tail_rate_at_2.5pct': float(np.sqrt(.025 * .975 / REPS)), 'contrasts': {}}
for j, nm in enumerate(names):
    x = pop[:, j]; k = max(1, int(round(0.03 * len(x)))); top = np.sort(x)[::-1][:k].sum() / x.sum()
    sd = x.std(ddof=1); skew = float(((x - x.mean()) ** 3).mean() / x.std() ** 3)
    out['contrasts'][nm] = {'population_mean_mm': float(mu[j]), 'population_sd_mm': float(sd), 'skewness': skew,
        'share_of_sum_in_top_3pct_windows': float(top),
        'rate_truth_below_interval': below[j] / REPS, 'rate_truth_above_interval': above[j] / REPS,
        'coverage': 1 - (below[j] + above[j]) / REPS, 'mean_interval_width_mm': float(width[j] / REPS)}
out['criterion'] = 'switch to BCa if any one-sided rate > 0.04'
out['triggered'] = bool(max(max(below), max(above)) / REPS > 0.04)
json.dump(out, open('cl314_interval_coverage_check/COVERAGE_CHECK.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
