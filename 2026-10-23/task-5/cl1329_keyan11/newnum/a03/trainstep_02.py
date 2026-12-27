"""Synthetic only. Seconds per training step of the three network policies that a02's controls trained, at a02's table
size (3,013,758 rows x 111 and 100,657 rows x 43), with the study's own train() and its default 8 threads.
Usage: python -I -B trainstep_01.py <core.py> <steps>"""
import importlib.util, json, resource, sys, time
from types import SimpleNamespace
import numpy as np
spec = importlib.util.spec_from_file_location('core', sys.argv[1])
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)
S = int(sys.argv[2])
rng = np.random.default_rng(1329)
N, NE, SL = 5858, 3247, 97218
L = np.clip(np.rint(rng.gamma(4.0, SL / NE / 4.0, NE)), 1, None).astype(int)
while L.sum() != SL:
    i = rng.integers(NE)
    if L.sum() > SL and L[i] > 1:
        L[i] -= 1
    elif L.sum() < SL:
        L[i] += 1
counts = 31 * L
fold = rng.integers(0, 5, N)
el = np.sort(rng.permutation(N)[:NE])
widx = np.full(N, -1)
widx[el] = np.arange(NE)
repl = widx >= 0
ii = np.arange(N)
t0 = time.time()
block = rng.standard_normal((20000, 111))
x = np.tile(block, (counts.sum() // 20000 + 1, 1))[:counts.sum()]
d = SimpleNamespace(n=N, repl=repl, fold=fold, widx=widx, repl_eval=el, win_share=np.ones(N), day_names=list(map(str, ii)), n_rows=counts,
                    row_off=counts.cumsum() - counts, n_oi=int(counts.sum()), x_oi=x, x_o=rng.standard_normal((31 * NE, 43)),
                    days_mask=lambda days: np.isin(ii, sorted(days)), fold_days=lambda a: set(ii[fold == a]))


class B:
    def __init__(self, v): self.v = v
    def __getitem__(self, k): return self.v[k[2:]]


lab = {'D': B(rng.normal(-5, 25, d.n_oi)), 'Gdel': B(rng.normal(0, 15, 31 * NE))}
days = set(ii) - d.fold_days(0) - d.fold_days(1)
print(json.dumps(dict(rows=d.n_oi, build_s=round(time.time() - t0, 1), load=open('/proc/loadavg').read().split()[:3])), flush=True)
cpu = lambda: sum(resource.getrusage(resource.RUSAGE_SELF)[:2])
tot = 0.0
core.train(d, lab, 0, 'P_del', days, 7, core.Config(budgets=(5,)), 5, [])  # warm-up: torch import and first-call costs
for pol in ('G_direct', 'P_del', 'G_rank'):
    r = {}
    for steps in (1, S):
        cfg = core.Config(budgets=(steps,))
        w, c = time.perf_counter(), cpu()
        core.train(d, lab, 0, pol, days, 7, cfg, steps, [])
        r[steps] = time.perf_counter() - w, cpu() - c
    step, scpu = (r[S][0] - r[1][0]) / (S - 1), (r[S][1] - r[1][1]) / (S - 1)
    lo, hi = 3 * (20 * 10000 + 5 * 1000) * step + 75 * r[1][0], 3 * (25 * 10000) * step + 75 * r[1][0]
    print(json.dumps(dict(policy=pol, fixed_s=round(r[1][0], 2), step_ms=round(1000 * step, 2), cores=round(scpu / step, 2),
                          group_seconds_low=round(lo), group_seconds_high=round(hi))), flush=True)
    tot = tot + np.array([lo, hi])
print(json.dumps(dict(all_three_policies_per_group=[round(float(v)) for v in tot], note='3 seeds x (5 outer x 4 inner x 10000 steps + 5 outer refits of 1000..10000 steps)',
                      peak_gb=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**20, 1))))
