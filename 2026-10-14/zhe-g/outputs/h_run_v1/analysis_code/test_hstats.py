"""h_run_v1 tests of the frozen analysis code on synthetic data only (registration 13.3).
Reads no gain value and no forward output. The only real number used is the largest n_w of step 2
(structure_*.json: max_n_w). Usage: python test_hstats.py   (exit code 0 = all passed)"""
import sys, io, os, json, math, itertools, shutil, csv
from fractions import Fraction
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hstats as hs
import hrecords as hr
import analyze as an

RESULTS = []


def ok(name, cond, detail=''):
    RESULTS.append((name, bool(cond), detail)); print(('PASS ' if cond else 'FAIL ') + name + (('  | ' + str(detail)) if detail else ''), flush=True)


def exact_EM(values, M):
    """Independent exact value: sum_j max(0, v_(j)) C(N-j, M-1) / C(N, M) in rational arithmetic."""
    v = sorted((Fraction(float(x)) for x in values), reverse=True); N = len(v); den = math.comb(N, M)
    return sum((max(Fraction(0), v[j - 1]) * Fraction(math.comb(N - j, M - 1), den) for j in range(1, N + 1)), Fraction(0))


def brute_EM(values, M):
    """Average of max(0, max(subset)) over all M-subsets, exact."""
    v = [Fraction(float(x)) for x in values]; tot = Fraction(0); cnt = 0
    for c in itertools.combinations(range(len(v)), M):
        tot += max(Fraction(0), max(v[i] for i in c)); cnt += 1
    return tot / cnt


def recurrence_EM(values, M):
    """Second independent implementation (running weight), float64."""
    v = np.sort(np.maximum(np.asarray(values, np.float64), 0))[::-1]; n = len(v); w = M / n; out = 0.
    for i in range(n - M + 1):
        out += w * v[i]
        if i < n - M: w *= (n - i - M) / (n - i - 1)
    return out


def close(a, b, tol=1e-12):
    a = float(a); b = float(b); return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


# ------------------------------------------------------------------ (a) E_M against exhaustive enumeration
def test_a():
    rng = np.random.default_rng(1); worst = 0.; n_cases = 0
    cases = {'N=1 positive': [0.3], 'N=1 negative': [-0.3], 'N=1 zero': [0.0], 'ties': [1.0, 1.0, 0.5, 0.5, 0.5, -0.2], 'all negative': [-0.1, -0.5, -0.2, -0.9],
             'with zeros': [0.0, 0.0, 0.4, -0.3, 0.0], 'all equal': [0.25] * 5, 'mixed': [0.7, -0.1, 0.2, 0.2, -0.6, 0.05, 0.0]}
    for N in range(2, 10): cases['random N=%d' % N] = rng.normal(0, 1, N).tolist()
    good = True
    for lab, v in cases.items():
        for M in range(1, len(v) + 1):
            b = brute_EM(v, M); e = exact_EM(v, M); c = hs.E_M(v, M); n_cases += 1
            good &= (b == e) and close(c, b); worst = max(worst, abs(c - float(b)))
            if M == len(v): good &= (c == max(0.0, max(v)))                       # M = N: exactly max(0, max)
            if M == 1: good &= close(c, np.mean(np.maximum(v, 0)))                # M = 1: mean of positive parts
    good &= hs.E_M([-0.1, -0.5], 1) == 0.0 and hs.E_M([-0.1, -0.5], 2) == 0.0  # all negative -> 0
    for bad in [([1.0, 2.0], 3), ([1.0], 0)]:
        try: hs.E_M(*bad); good = False
        except ValueError: pass
    ok('(a) E_M equals the exhaustive M-subset average (N=1, M=1, M=N, ties, all negative, zeros)', good, '%d cases, max abs diff %.3g' % (n_cases, worst))


# ------------------------------------------------------------------ (b) largest n_w with M = 64, exact rational
def test_b():
    nmax = []
    for name in ('SF', 'WF'):
        p = Path('/root/autodl-tmp/h_run_v1/structure/structure_%s.json' % name)
        if p.exists(): nmax.append(int(json.loads(p.read_text())['max_n_w']))
    nmax = sorted(set(nmax)) or [1404, 1463]; rng = np.random.default_rng(2); good = True; worst = 0.
    for N in nmax + [64, 65, 100]:
        for scale, shiftv in [(0.05, 0.0), (0.05, -0.08), (1e-4, 0.0), (5.0, 1.0)]:
            v = rng.normal(shiftv, scale, N)
            for M in [64, 32, 19, 18, 16, 8, 1]:
                e = float(exact_EM(v, M)); c = hs.E_M(v, M); r = recurrence_EM(v, M)
                rel = abs(c - e) / max(abs(e), 1e-300) if e != 0 else abs(c); worst = max(worst, rel)
                good &= rel <= 1e-12 and close(r, e, 1e-9)
    w = hs.em_weights(nmax[-1], 64); good &= abs(math.fsum(w.tolist()) - 1.0) <= 1e-12 and bool(np.all(w >= 0)) and bool(np.all(np.diff(w) <= 0))
    ok('(b) E_M at the largest n_w with M = 64 equals exact integer/fraction arithmetic (relative diff <= 1e-12)', good, 'N in %s, max relative diff %.3g' % (nmax, worst))


# ------------------------------------------------------------------ (c) top-m diversity expectation
def test_c():
    good = True; worst = 0.
    structs = {'complete 3x2': [(o, i) for o in range(3) for i in range(2)], 'complete 2x4': [(o, i) for o in range(2) for i in range(4)],
               'irregular': [(0, 0), (0, 1), (0, 2), (1, 0), (2, 1)], 'single out': [(0, 0), (0, 1), (0, 2)]}
    for lab, acts in structs.items():
        n = len(acts)
        for side in (0, 1):
            ids = [a[side] for a in acts]; counts = [ids.count(u) for u in sorted(set(ids))]
            for m in range(1, n + 1):
                tot = Fraction(0); cnt = 0
                for c in itertools.combinations(range(n), m): tot += len({ids[i] for i in c}); cnt += 1
                e = hs.diversity_expectation(n, counts, m); worst = max(worst, abs(e - float(tot / cnt))); good &= close(e, tot / cnt)
    ok('(c) top-m diversity expectation equals the exhaustive m-subset average (out and in sides)', good, 'max abs diff %.3g' % worst)


# ------------------------------------------------------------------ (d) ratio of sums; empty cells; zero denominators
def test_d():
    rec = np.array([0, 1]); C = np.array([[1, 1], [2, 0], [0, 2], [1, 1]]); a = np.array([1.0, 10.0]); b = np.array([1.0, 100.0])
    c = hs.eval_cell(a, b, [True, True], rec, 2, C)
    good = close(c['point'], 11 / 101) and not close(c['point'], (1 / 1 + 10 / 100) / 2) and c['status'] == 'ok'
    good &= c['boot_replicates'] == 4 and c['ci_low'] is not None
    e = hs.eval_cell(a, b, [False, False], rec, 2, C)                            # no window in the full sample -> counts only
    good &= e['status'] == 'no_windows' and e['point'] is None and e['ci_low'] is None and e['n_windows'] == 0 and e['boot_no_windows'] == 4
    z = hs.eval_cell(a, np.zeros(2), [True, True], rec, 2, C)                   # full-sample denominator 0 -> undefined, sums reported
    good &= z['status'] == 'undefined' and z['point'] is None and z['sum_num'] == 11.0 and z['sum_den'] == 0.0 and z['ci_low'] is None
    p = hs.eval_cell(a, b, [True, False], rec, 2, C)                           # replicate 3 has no window of the cell
    good &= p['status'] == 'ok' and close(p['point'], 1.0) and p['boot_no_windows'] == 1 and p['ci_low'] is None and p['boot_replicates'] == 4
    q = hs.eval_cell(a, np.array([0.0, 100.0]), [True, True], rec, 2, C)        # replicate 2 has windows but denominator 0
    good &= q['status'] == 'ok' and q['boot_zero_denominator'] == 1 and q['boot_no_windows'] == 0 and q['ci_low'] is None and q['boot_replicates'] == 4
    good &= hs.position(0.2, 0.9, 1) == 'below' and hs.position(1.1, 1.9, 1) == 'above' and hs.position(0.9, 1.1, 1) == 'includes' and hs.position(None, None, 1) is None
    good &= hs.position(-0.2, 0.0, 0) == 'includes' and hs.position(1.0, 1.0, 1) == 'includes'
    ok('(d) ratio of sums (not mean of ratios); empty cell -> counts only; zero denominator -> undefined; flagged replicates counted, no interval, none dropped', good)


# ------------------------------------------------------------------ (e) bootstrap keeps multiplicity; (f) percentile rule
def test_e_f():
    rec = np.array([0, 0, 1, 2, 2, 2]); a = np.array([1., 2., 3., 4., 5., 6.]); b = np.array([2., 1., 4., 3., 6., 5.])
    draws = np.array([[0, 0, 1], [2, 2, 2], [0, 1, 2]]); C = hs.draw_counts(draws, 3)
    good = C.tolist() == [[2, 1, 0], [0, 0, 3], [1, 1, 1]]
    reps = []
    for d in draws:
        idx = np.concatenate([np.flatnonzero(rec == r) for r in d]); reps.append(a[idx].sum() / b[idx].sum())      # windows repeated explicitly
    good &= close(reps[0], (2 * (1 + 2) + 3) / (2 * (2 + 1) + 4))                                                 # recording 0 counted twice in both sums
    c = hs.eval_cell(a, b, np.ones(6, bool), rec, 3, C); lo, hi = np.quantile(reps, [0.025, 0.975], method='linear')
    good &= close(c['ci_low'], lo) and close(c['ci_high'], hi)
    d1 = hs.bootstrap_draws(7, 50); d2 = hs.bootstrap_draws(7, 50); ch = np.random.SeedSequence(20261013).spawn(3)
    good &= np.array_equal(d1, d2) and np.array_equal(d1, np.random.Generator(np.random.PCG64(ch[2])).integers(0, 7, size=(50, 7))) and d1.min() >= 0 and d1.max() < 7
    ok('(e) bootstrap keeps multiplicity: a recording drawn twice counts all its windows twice in numerator and denominator; third stream reproducible', good)
    x = np.arange(101.0); q = np.quantile(x, hs.CI_PROBS, method=hs.QUANTILE_METHOD)
    ok('(f) percentile rule: numpy.quantile(reps, [0.025, 0.975], method=\'linear\'), B = 10000', hs.QUANTILE_METHOD == 'linear' and hs.CI_PROBS == (0.025, 0.975) and hs.B == 10000 and q.tolist() == [2.5, 97.5])


# ------------------------------------------------------------------ end-to-end on a synthetic data set in the real file formats
def make_synth(root, name, K, seed):
    rng = np.random.default_rng(seed); wf = (name == 'WF'); root = Path(root); (root / 'data').mkdir(parents=True)
    cands = [2, 2, 6, 6, 12, 17, 30, 30, 25, 40, 7, 3]; groups = ['rec%02d' % g for g in [0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 4]]
    sids = sorted('w%03d__0' % rng.integers(0, 999999) for _ in cands); W = len(sids); raw = []
    A = dict(o=[], j=[], inr=[], dec=[], off=[0], lo=[], lof=[0], toks=[], toff=[0]); T = dict(obj=[], th=[], off=[0]); recs = []; tm = dict(n=[], m=[], off=[0], flat=[])
    for w, (sid, c, g) in enumerate(zip(sids, cands, groups)):
        n = K * c; N = K + c; M = min(64, n); o = np.repeat(np.arange(K), c); j = np.tile(np.arange(c), K)
        A['o'].append(o); A['j'].append(j); A['inr'].append(K + j); A['dec'].append((10 * j) // c + 1); A['off'].append(A['off'][-1] + n); A['lo'] += list(range(K)); A['lof'].append(A['lof'][-1] + K)
        A['toks'] += ['t%d_%d' % (w, r) for r in range(N)]; A['toff'].append(A['toff'][-1] + N)
        obj = rng.integers(0, K, size=M); th = rng.uniform(0, 2 * np.pi, size=M); T['obj'].append(obj); T['th'].append(th); T['off'].append(T['off'][-1] + M)
        jb = {'top1': float(rng.uniform(0.5, 2.0))}; jst0 = {'top1': jb['top1'] + float(rng.normal(0, 1e-6))}
        j1 = {'top1': jst0['top1'] + rng.normal(0.01, 0.05, n)}
        if n <= 15: j1['top1'] = jst0['top1'] + np.abs(rng.normal(0.01, 0.05, n))           # every D <= 0 in the smallest stratum -> zero denominator
        jsh = {'top1': jb['top1'] + rng.normal(0, 0.01, (5, M))}; jdl = {'top1': jb['top1'] + rng.normal(0, 0.03, K)}
        if wf:
            jb['minADE6'] = jb['top1'] * 0.6; jst0['minADE6'] = jb['minADE6'] + float(rng.normal(0, 1e-6)); j1['minADE6'] = jst0['minADE6'] + rng.normal(0.0, 0.03, n)
            if n <= 15: j1['minADE6'] = jst0['minADE6'] + np.abs(rng.normal(0.0, 0.03, n))
            jsh['minADE6'] = jb['minADE6'] + rng.normal(0, 0.006, (5, M)); jdl['minADE6'] = jb['minADE6'] + rng.normal(0, 0.02, K)
        folder = root / 'data' / sid; folder.mkdir()
        np.savez_compressed(folder / 'gains.npz', D=jst0['top1'] - j1['top1'], J1=j1['top1'], minADE=j1.get('minADE6', j1['top1']))
        (folder / 'complete.json').write_text(json.dumps(dict(scene_id=sid, group=g, N=N, K=K, actions=n, J0=jst0['top1'], baseline_metrics=dict(minADE=jst0.get('minADE6', jst0['top1'])))))
        recs.append(hr.base_row(name, sid, g, jb['top1'], jb['minADE6'] if wf else None))
        for d, dl in enumerate(hs.DELTAS):
            for s in range(M): recs.append(hr.shift_row(name, sid, g, s + 1, int(obj[s]) + 1, th[s], dl, jsh['top1'][d, s], jsh['minADE6'][d, s] if wf else None))
        for p in range(K): recs.append(hr.delete_row(name, sid, g, p + 1, p + 1, jdl['top1'][p], jdl['minADE6'][p] if wf else None))
        m = max(1, (5 * n + 99) // 100); tm['n'].append(n); tm['m'].append(m); tops = []
        for s in range(3):
            top = rng.choice(n, size=m, replace=False).astype(np.int32); tm['flat'].append(top); tm['off'].append(tm['off'][-1] + m); tops.append(top)
        raw.append(dict(sid=sid, group=g, n=n, c=c, K=K, M=M, o=o, j=j, obj=obj, jb=jb, jst0=jst0, j1=j1, jsh=jsh, jdl=jdl, m=m, tops=tops))
    np.savez(root / 'action_map.npz', model=np.array(name), K=np.array(K, np.int64), scene_ids=np.array(sids), groups=np.array(groups), N=np.array([K + c for c in cands], np.int64),
             n_w=np.array([K * c for c in cands], np.int64), k_w=np.full(W, K, np.int64), c_w=np.array(cands, np.int64), M_w=np.array([min(64, K * c) for c in cands], np.int64), offsets=np.array(A['off'], np.int64),
             out_rank0=np.concatenate(A['o']).astype(np.int16), cand0=np.concatenate(A['j']).astype(np.int16), in_rank0=np.concatenate(A['inr']).astype(np.int16), in_decile=np.concatenate(A['dec']).astype(np.int8),
             legal_out_offsets=np.array(A['lof'], np.int64), legal_out_rank0=np.array(A['lo'], np.int16), token_offsets=np.array(A['toff'], np.int64), tokens=np.array(A['toks']))
    np.savez(root / 'shift_table.npz', model=np.array(name), scene_ids=np.array(sids), offsets=np.array(T['off'], np.int64), obj_index=np.concatenate(T['obj']), theta=np.concatenate(T['th']))
    np.savez(root / 'shuffle_table.npz', model=np.array(name), scene_ids=np.array(sids), perm=np.stack([rng.permutation(K) for _ in sids]))
    np.savez(root / 'topm.npz', scene_ids=np.array(sids), seeds=np.array([1, 2, 3], np.int64), n=np.array(tm['n'], np.int64), m=np.array(tm['m'], np.int64), fold=np.zeros(W, np.int64), top_offsets=np.array(tm['off'], np.int64), top_flat=np.concatenate(tm['flat']))
    with (root / 'records.csv').open('w', newline='', encoding='utf-8') as fh:
        wr = csv.writer(fh); wr.writerow(an.REC_FIELDS); wr.writerows(recs)
    (root / 'plan.json').write_text(json.dumps(dict(groups=sorted(set(groups)), queue=[dict(scene_id=s, group=g) for s, g in zip(sids, groups)])))
    (root / 'partition.json').write_text(json.dumps(dict(sealed_confirmation_groups=['held_out_A', 'held_out_B'])))
    cfg = dict(name=name, records=root / 'records.csv', action_map=root / 'action_map.npz', shift_table=root / 'shift_table.npz', shuffle_table=root / 'shuffle_table.npz', data_root=root / 'data',
               topm=root / 'topm.npz', out_dir=root / 'analysis', plan=root / 'plan.json', sealed_list=root / 'partition.json', B=300)
    return cfg, raw


def brute_cells(raw, metric, draws, recs):
    """Independent recomputation: exact rational E_M per window, explicit window replication per replicate."""
    W = len(raw); rix = {g: i for i, g in enumerate(recs)}; rec = [rix[x['group']] for x in raw]; q = []
    for x in raw:
        Jb = x['jb'][metric]; D = x['jst0'][metric] - x['j1'][metric]; Dp = Jb - x['jsh'][metric]; Dr = Jb - x['jdl'][metric]; I = x['jdl'][metric][x['o']] - x['j1'][metric]
        ident = float(np.max(np.abs((D - Dr[x['o']] - I) - (x['jst0'][metric] - Jb))))            # D - D_rem - I = J_st(S0) - J_1(S0)
        q.append(dict(Jb=Jb, S=float(exact_EM(D, x['M'])), G1=max(0., float(D.max())), P=[float(exact_EM(Dp[d], x['M'])) for d in range(5)], R=max(0., float(Dr.max())), SR=float(exact_EM(D, x['K'])),
                      PF={M: [float(exact_EM(Dp[d], M)) for d in range(5)] for M in hs.FIXED_M if x['n'] >= M}, SFd={M: float(exact_EM(D, M)) for M in hs.FIXED_M if x['n'] >= M},
                      shm=[float(Dp[d].mean()) for d in range(5)], sha=[float(np.abs(Dp[d]).mean()) for d in range(5)], dlm=float(Dr.mean()), dla=float(np.abs(Dr).mean()),
                      swm=float(D.mean()), swa=float(np.abs(D).mean()), im=float(I.mean()), ia=float(np.abs(I).mean()), n=x['n'], M=x['M'], ident=ident))
    def cell(num, den, mask):
        idx = [w for w in range(W) if mask(w)]; A = math.fsum(num(w) for w in idx); Bv = math.fsum(den(w) for w in idx); reps = []; bad = 0
        for d in draws:
            ii = [w for r in d for w in idx if rec[w] == r]; a = math.fsum(num(w) for w in ii); b = math.fsum(den(w) for w in ii)
            if not ii or b == 0: bad += 1
            else: reps.append(a / b)
        pt = (A / Bv) if (idx and Bv != 0) else None
        ci = tuple(np.quantile(reps, [0.025, 0.975], method='linear')) if (pt is not None and bad == 0) else (None, None)
        return dict(point=pt, lo=ci[0], hi=ci[1], n=len(idx), bad=bad)
    allw = lambda w: True; one = lambda w: 1.0; out = {}
    for d, dl in enumerate(hs.DELTAS):
        out[('main', 'rho', 'ratio', dl, None, None, None)] = cell(lambda w: q[w]['P'][d], lambda w: q[w]['S'], allw)
        out[('main', 'num', 'm', dl, None, None, None)] = cell(lambda w: q[w]['P'][d], one, allw)
        out[('main', 'num', 'rel', dl, None, None, None)] = cell(lambda w: q[w]['P'][d], lambda w: q[w]['Jb'], allw)
        out[('M1', 'signed', 'm', dl, None, None, 'shift')] = cell(lambda w: q[w]['shm'][d], one, allw)
        out[('M1', 'pct_abs', 'rel', dl, None, None, 'shift')] = cell(lambda w: q[w]['sha'][d], lambda w: q[w]['Jb'], allw)
        for M in hs.FIXED_M:
            out[('fixedM', 'rho', 'ratio', dl, M, None, None)] = cell(lambda w: q[w]['PF'][M][d], lambda w: q[w]['SFd'][M], lambda w: q[w]['n'] >= M)
        for lo, hi in hs.STRATA:
            lab = '%d-%d' % (lo, hi) if lo != hi else str(lo)
            out[('strata', 'rho', 'ratio', dl, None, lab, None)] = cell(lambda w: q[w]['P'][d], lambda w: q[w]['S'], lambda w: lo <= q[w]['M'] <= hi)
    out[('main', 'S_over_G1', 'ratio', None, None, None, None)] = cell(lambda w: q[w]['S'], lambda w: q[w]['G1'], allw)
    out[('main', 'S', 'm', None, None, None, None)] = cell(lambda w: q[w]['S'], one, allw)
    out[('main', 'G1', 'rel', None, None, None, None)] = cell(lambda w: q[w]['G1'], lambda w: q[w]['Jb'], allw)
    out[('deletion', 'rho_rem', 'ratio', None, None, None, None)] = cell(lambda w: q[w]['R'], lambda w: q[w]['SR'], allw)
    out[('deletion', 'num', 'm', None, None, None, None)] = cell(lambda w: q[w]['R'], one, allw)
    out[('baseline', 'J1_S0', 'm', None, None, None, None)] = cell(lambda w: q[w]['Jb'], one, allw)
    for src, km, ka in [('delete', 'dlm', 'dla'), ('swap', 'swm', 'swa'), ('increment', 'im', 'ia')]:
        out[('M1', 'signed', 'm', None, None, None, src)] = cell(lambda w: q[w][km], one, allw)
        out[('M1', 'signed', 'rel', None, None, None, src)] = cell(lambda w: q[w][km], lambda w: q[w]['Jb'], allw)
        out[('M1', 'abs', 'm', None, None, None, src)] = cell(lambda w: q[w][ka], one, allw)
        out[('M1', 'pct_abs', 'rel', None, None, None, src)] = cell(lambda w: q[w][ka], lambda w: q[w]['Jb'], allw)
    return out, max(x['ident'] for x in q), cell


def test_end_to_end():
    tmp = HERE / 'test_tmp'
    if tmp.exists(): shutil.rmtree(tmp)
    banned = ['同量级', '可忽略', '没有影响', '伪信号', '被解释的比例', '能学到', '学不到']
    for name, K, seed in [('SF', 3, 11), ('WF', 4, 12)]:
        cfg, raw = make_synth(tmp / name, name, K, seed); meta, cells, tables = an.run(cfg)
        idx = {(c['metric'], c['family'], c['quantity'], c['unit'], c['delta'], c['M'], c['stratum'], c['source']): c for c in cells}
        with np.load(cfg['out_dir'] / ('bootstrap_table_%s.npz' % name)) as f: draws = f['draws'].astype(np.int64); recs = [str(r) for r in f['recordings']]
        good = draws.shape == (300, len(recs)) and np.array_equal(draws, hs.bootstrap_draws(len(recs), 300)) and recs == sorted({x['group'] for x in raw}); ncmp = 0; worst = 0.
        for metric in an.METRICS[name]:
            ref, ident, cellf = brute_cells(raw, metric, draws, recs); good &= ident <= 1e-12
            for key, r in ref.items():
                c = idx[(metric,) + key]; ncmp += 1; good &= c['n_windows'] == r['n']
                if r['point'] is None: good &= c['point'] is None and c['ci_low'] is None
                else:
                    good &= close(c['point'], r['point']); worst = max(worst, abs(c['point'] - r['point']))
                    if r['lo'] is None: good &= c['ci_low'] is None and (c['boot_no_windows'] + c['boot_zero_denominator'] == r['bad'])
                    else: good &= close(c['ci_low'], r['lo']) and close(c['ci_high'], r['hi']) and c['boot_no_windows'] == 0 and c['boot_zero_denominator'] == 0
            # rank tables against a direct recount
            D = np.concatenate([x['jst0'][metric] - x['j1'][metric] for x in raw]); o = np.concatenate([x['o'] for x in raw]); dc = np.concatenate([(10 * x['j']) // x['c'] + 1 for x in raw])
            for r in tables[metric]['swap']:
                mk = (np.ones(len(D), bool) if r['out_rank'] == 'all' else o == r['out_rank'] - 1) & (np.ones(len(D), bool) if r['in_decile'] == 'all' else dc == r['in_decile'])
                good &= r['n'] == int(mk.sum()) and ((r['mean'] is None and not mk.any()) or (mk.any() and close(r['mean'], D[mk].mean()) and close(r['P_pos'], (D[mk] > 0).mean())))
            for r in tables[metric]['delete']:
                v = np.array([x['jb'][metric] - x['jdl'][metric][r['rank'] - 1] for x in raw]); good &= r['n'] == len(raw) and close(r['mean'], v.mean()) and close(r['P_pos'], (v > 0).mean())
            for r in tables[metric]['shift']:
                d = hs.DELTAS.index(r['delta']); v = np.concatenate([np.abs(x['jb'][metric] - x['jsh'][metric][d])[x['obj'] == r['rank'] - 1] for x in raw])
                good &= r['n'] == len(v) and (len(v) == 0 or close(r['abs_mean'], v.mean()))
        # diversity against a direct recount with the exhaustive-tested expectation
        for side, key in (('out', 'o'), ('in', 'j')):
            vals = []; obs = []
            for x in raw:
                if x['m'] < 2: continue
                ids = x[key]; counts = np.bincount(ids); counts = counts[counts > 0]; e = hs.diversity_expectation(x['n'], counts.tolist(), x['m'])
                u = [len(set(ids[t].tolist())) for t in x['tops']]; vals.append(np.mean([v - e for v in u])); obs.append(np.mean(u))
            c = idx[(None, 'diversity', 'excess', 'count', None, None, None, side)]; good &= c['n_windows'] == len(vals) and close(c['point'], np.mean(vals))
            good &= close(idx[(None, 'diversity', 'observed', 'count', None, None, None, side)]['point'], np.mean(obs))
        md = (cfg['out_dir'] / ('section12_%s.md' % name)).read_text(encoding='utf-8')
        und = [c for c in cells if c['status'] == 'undefined']; noci = [c for c in cells if c['status'] == 'ok' and c['ci_low'] is None]; empty = [c for c in cells if c['status'] == 'no_windows']
        good &= len(und) > 0 and len(noci) > 0 and ('未定义' in md) and ('无区间' in md) and not any(b in md for b in banned)
        good &= all(c['position'] in ('below', 'above', 'includes') for c in cells if c['ref'] is not None and c['ci_low'] is not None)
        n_expected = len(an.METRICS[name]) * (1 + 5 + 15 + 4 * (2 + 15) + 5 * (2 + 15) + 5 + 8 * 4) + 6
        good &= len(cells) == n_expected
        ok('end-to-end %s: synthetic files in the real formats; %d cells recomputed independently (exact E_M, explicit replication); rank tables; diversity; rendering rules' % (name, ncmp),
           good, 'max abs diff of points %.3g; undefined cells %d, cells without interval %d, cells total %d' % (worst, len(und), len(noci), len(cells)))
        # tampering with one record must stop the analysis
        bad = dict(cfg, records=tmp / name / 'records_bad.csv', out_dir=tmp / name / 'analysis_bad'); lines = Path(cfg['records']).read_text().splitlines()
        k_ = next(i for i, l in enumerate(lines) if ',shift,' in l); parts = lines[k_].split(','); parts[6] = repr(float(parts[6]) + 1e-9); lines[k_] = ','.join(parts)
        Path(bad['records']).write_text('\n'.join(lines) + '\n')
        try: an.run(bad); stopped = False
        except RuntimeError: stopped = True
        short = dict(cfg, records=tmp / name / 'records_short.csv', out_dir=tmp / name / 'analysis_short'); Path(short['records']).write_text('\n'.join(Path(cfg['records']).read_text().splitlines()[:-1]) + '\n')
        try: an.run(short); stopped2 = False
        except RuntimeError: stopped2 = True
        ok('end-to-end %s: a record that disagrees with the frozen table, or a missing record, stops the analysis' % name, stopped and stopped2)
    shutil.rmtree(tmp)


if __name__ == '__main__':
    assert sys.dont_write_bytecode, 'start with PYTHONDONTWRITEBYTECODE=1'
    test_a(); test_b(); test_c(); test_d(); test_e_f(); test_end_to_end()
    n_fail = sum(1 for _, c, _ in RESULTS if not c)
    print('TESTS %d  PASSED %d  FAILED %d' % (len(RESULTS), len(RESULTS) - n_fail, n_fail))
    sys.exit(1 if n_fail else 0)
