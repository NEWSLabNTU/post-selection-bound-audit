"""Split a replacement policy's gain into the choice of what goes out and the choice of what comes in.
读后补充，非登记终点. Reads no label. Contains no result.

Usage: python -I -B out_in_split.py INPUT.npz BANDS_PARENT OUTPUT.json
INPUT.npz holds three things only: per-action scores, the sealed actions, and the grouping that defines the weights.
  systems (S,) int
  city, vehicle_day, vehicle, date, recording   (N,) str    weights: window in recording, recording in vehicle-day, day, system
  r_ptr (N+1,), out_slot (R,), in_cand (R,)                 window i owns replacements r_ptr[i]:r_ptr[i+1]
                                                            in_cand codes follow the UTF-8 byte order of the candidate id (tie rule)
  d_ptr (N+1,), del_slot (Q,)                               deletions, same slot codes as out_slot
  pick_<policy> (S,N) int                                   position inside the window's own replacements, -1 = abstains. pick_S is required
  base_<menu> (S,N), rep_<menu> (S,R), del_<menu> (S,Q)     error in mm of no replacement, of each replacement, of each deletion;
                                                            leave del_<menu> out when it was not stored
  stream (3,) int                                           seed, replicates, PCG64 jump
BANDS_PARENT contains the package wfr2 (day_bands, postlabel_analysis, stat_inference) of the registered run.
The number of slots and candidates is read from each window's own table; nothing is fixed to one model.
Improvement = error(no replacement in the same menu) - error(action); positive is better. Abstaining windows count as zero.
"""
import sys, json, os, hashlib
from collections import Counter
import numpy as np

LABEL = '读后补充，非登记终点'
ROWS = ('g', 'A', 'R', 'C', 'D', 'Dbar', 'g-A', 'R-A', 'g-R', 'C-A', 'g-C', 'g-R-C+A', 'R-D', 'D-Dbar')
NEED_D = ('D', 'Dbar', 'R-D', 'D-Dbar')

def need(ok, why):
    if not ok: raise SystemExit('停下：' + why)

def table(out, inn, val):
    """Full out x in table of one window. Every pair must occur exactly once."""
    uo, a = np.unique(out, return_inverse=True); ui, b = np.unique(inn, return_inverse=True)
    need(len(out) == len(uo) * len(ui), '替换表缺格或有重复（行数）')
    hit = np.zeros((len(uo), len(ui)), np.int64); np.add.at(hit, (a, b), 1)
    need((hit == 1).all(), '替换表缺格或有重复（格子）')
    t = np.empty(hit.shape); t[a, b] = val
    return uo, ui, a, b, t

def split(z, menu, policy):
    """Per-window quantities (rows, N, S) for a policy's pick and for the best pair inside the windows where it acts."""
    base, rep, pick = z['base_' + menu], z['rep_' + menu], z['pick_' + policy]; has_d = 'del_' + menu in z
    dele = z['del_' + menu] if has_d else None; n, s = base.shape[1], base.shape[0]
    q = {k: {r: np.zeros((n, s)) for r in ROWS} for k in ('pick', 'best')}; top = {k: np.zeros((n, s)) for k in ('max_out_mean', 'max_in_mean')}
    allmean = np.zeros((n, s)); info = Counter(); worst = 0.; shape = Counter()
    for i in range(n):
        lo, hi = z['r_ptr'][i], z['r_ptr'][i + 1]
        if lo == hi: need((pick[:, i] < 0).all(), '不可替换窗却有动作'); continue
        out, inn = z['out_slot'][lo:hi], z['in_cand'][lo:hi]; dl = slice(z['d_ptr'][i], z['d_ptr'][i + 1]); ds = z['del_slot'][dl]
        for j in range(s):
            uo, ui, a, b, t = table(out, inn, base[j, i] - rep[j, lo:hi])
            if j == 0: shape[len(uo)] += 1
            m = t.mean(); allmean[i, j] = m
            if pick[j, i] < 0: continue
            need(pick[j, i] < hi - lo, '动作编号越界'); info[f'acted_{j}'] += 1
            rm, cm = t.mean(1), t.mean(0); top['max_out_mean'][i, j], top['max_in_mean'][i, j] = rm.max(), cm.max()
            best = np.argwhere(t == t.max()); info['best_ties'] += len(best) > 1; k = tuple(best[0])  # smallest slot, then smallest candidate code
            p = (a[pick[j, i]], b[pick[j, i]]); info['pick_is_best'] += p == k; info['same_out'] += p[0] == k[0]; info['same_in'] += p[1] == k[1]
            if has_d:
                dv = base[j, i] - dele[j, dl]; need(len(np.unique(ds)) == len(ds) and np.isin(uo, ds).all(), '删除表缺槽位或有重复'); dbar = dv[np.isin(ds, uo)].mean()
            for name, (o, c) in (('pick', p), ('best', k)):
                g, R, C = t[o, c], rm[o], cm[c]; v = dict(g=g, A=m, R=R, C=C); v.update({'g-A': g - m, 'R-A': R - m, 'g-R': g - R, 'C-A': C - m, 'g-C': g - C, 'g-R-C+A': g - R - C + m})
                worst = max(worst, abs(v['R-A'] + v['g-R'] - v['g-A']), abs(v['R-A'] + v['C-A'] + v['g-R-C+A'] - v['g-A']))
                if has_d:
                    d = float(dv[ds == uo[o]][0]); v.update({'D': d, 'Dbar': dbar, 'R-D': R - d, 'D-Dbar': d - dbar}); worst = max(worst, abs(v['D'] + v['R-D'] + v['g-R'] - g))
                for r, x in v.items(): q[name][r][i, j] = x
    if not has_d:
        for k in q:
            for r in NEED_D: q[k][r] = None
    return q, top, allmean, {k: int(v) for k, v in info.items()}, float(worst), {int(k): v for k, v in shape.items()}

class Bands:
    """The registered run's own two bands on vehicle-day values, one shared draw."""
    def __init__(self, z, parent):
        sys.path.insert(0, parent)
        from wfr2 import day_bands as day, postlabel_analysis as pa, stat_inference as stat
        self.day, self.pa, self.stat, self.z = day, pa, stat, z; seed, reps, jump = (int(v) for v in z['stream'])
        need((seed, reps) == (day.SEED, day.REPLICATES), '随机流与带程序不符')
        self.groups = {}; self.meta = {}
        for i, k in enumerate(zip(z['city'].tolist(), z['vehicle_day'].tolist())):
            m = (str(z['vehicle'][i]), str(z['date'][i])); need(self.meta.setdefault(k, m) == m, '车日信息冲突'); self.groups.setdefault(k, {}).setdefault(str(z['recording'][i]), []).append(i)
        sig = day.signature(self.daily(np.zeros(len(z['city'])))); bg = np.random.PCG64(seed); rng = np.random.Generator(bg.jumped(jump) if jump else bg)
        self.binding = day.Binding(sig, stat.make_index_bundle(dict(Counter(c for c, _ in sig)), reps, seed, rng=rng)); self.systems = [str(s) for s in z['systems']]
    def daily(self, x):
        mean = self.pa.mean; return self.day.validated([self.day.Day(*k, *self.meta[k], mean([mean([float(x[i]) for i in ix]) for ix in r.values()])) for k, r in self.groups.items()])
    def average(self, rows):
        if len(rows) == 3: return self.day.shared_mean(rows)
        from math import fsum
        return [self.day.Day(d[0].city, d[0].identity, d[0].vehicle, d[0].date, fsum(x.value for x in d) / len(d)) for d in zip(*rows)]
    def __call__(self, x, bands=True):
        rows = {s: self.daily(x[:, j]) for j, s in enumerate(self.systems)}; rows['average'] = self.average(list(rows.values())); out = {}
        for k, d in rows.items():
            out[k] = dict(point=self.pa.mean([r.value for r in d]))
            if bands:
                a, b = self.day.call(d, self.stat, self.binding), self.pa.two_way(d); out[k].update(day=a, cluster=b)
                if a['usable'] and b['usable']: out[k]['zero'] = dict(zip(('case', 'position'), self.pa.positions(0., a, b)))
        return out

def run(z, parent):
    B = Bands(z, parent); menus = sorted(k[5:] for k in z if k.startswith('base_')); res = dict(label=LABEL, unit='mm, positive = smaller error than no replacement in the same menu', stream=dict(seed=int(z['stream'][0]), replicates=int(z['stream'][1]), jump=int(z['stream'][2]), index_sha256=B.binding.bundle.sha256), menus={})
    for m in menus:
        q, top, allmean, info, worst, shape = split(z, m, 'S'); acted = (z['pick_S'] >= 0).T.astype(float)
        r = dict(windows_by_slot_count=shape, identity_max_abs=worst, counts=info, acted_rate_raw={s: float(acted[:, j].mean()) for j, s in enumerate(B.systems)}, acted_rate_day={k: v['point'] for k, v in B(acted, False).items()}, uniform_all_windows=B(allmean))
        for name, key in (('S', 'pick'), ('best_in_S_windows', 'best')): r[name] = {k: ('未存' if v is None else B(v)) for k, v in q[key].items()}
        r['bounds_in_S_windows'] = {k: B(v) for k, v in top.items()}; r['bounds_in_S_windows'].update({k + '-A': B(v - q['pick']['A']) for k, v in top.items()}); res['menus'][m] = r
    return res, B

if __name__ == '__main__':
    with np.load(sys.argv[1]) as f: z = {k: f[k] for k in f.files}
    res, _ = run(z, sys.argv[2]); res['script_sha256'] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
    with os.fdopen(os.open(sys.argv[3], os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w') as f: json.dump(res, f, indent=1, ensure_ascii=False)
    for m, r in res['menus'].items(): print(m, 'slots', r['windows_by_slot_count'], 'identity', r['identity_max_abs'])
