"""Check fde33 (NDPNet T1 endpoint aggregates) on the invented walks (research 11, 2026-12-23, PC only).
Plan ACCEPTANCE_PLAN_FDE_20261223.md (551457b4...), rows F1-F9, X1, X2.  Strict: every failure is listed, none excused.
Version r2: run01 stopped before the mutants with ModuleNotFoundError 'womdr', my own path defect: fde33 imports the
reader's registered womdr package, which the walk had on its path and this script had not.  r2 takes the code root as an
eighth argument and puts the reader's dev35, dev35/frozen and dev35/cl298 first on the path, as reader_r2 does.  No other
change.

usage: check_fde33_r2.py <ref out> <ref result json> <good out> <good result json> <fault out> <fault result json> <tmp>
                         <code root>
  ref   : walk r6q good01 (entry r3, no fde33), out_r6q_good01 and walk_r6q_good01.json
  good  : walk r7q good (entry r4); its <result>.fde_capture.pkl holds the caught invented inputs
  fault : walk r7q with 'fault' (fde33.native raises)
  tmp   : a folder that must not exist, for the X2 unit test

The independent recomputation uses plain Python (math.hypot, math.fsum, explicit loops and a hand-written type-7
quantile) on the caught inputs; it does not call fde33's formulas.  Invented data only: every window id starts with
'fixture'.
"""
import hashlib
import json
import math
import pickle
import sys
from math import fsum
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

HERE = Path(__file__).resolve().parent
DEV = Path(sys.argv[8]).resolve() / 'tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
assert (DEV / 'womdr/endpoints.py').is_file()
sys.path[:0] = [str(HERE / 'entry32'), str(DEV), str(DEV / 'frozen'), str(DEV / 'cl298')]
SEEDS = (20261006, 20261007, 20261008)
FIELDS = ('E_FDE', 'H_FDE', 'Hdel_FDE', 'W4_FDE', 'W2_FDE')
FOLDER = 'endpoint_aggregates'
OK = []


def say(ok, text):
    OK.append(bool(ok))
    print('%s %s' % ('OK  ' if ok else 'FAIL', text), flush=True)


def near(a, b, rel=1e-12, abs_=1e-9):
    return a is not None and b is not None and math.isclose(float(a), float(b), rel_tol=rel, abs_tol=abs_)


def files(root):
    return {p.relative_to(root).as_posix(): p for p in root.rglob('*') if p.is_file()}


def sha(b):
    return hashlib.sha256(b).hexdigest()


# ------------------------------------------------------------------ independent recomputation (plain Python)
def hyp(v):
    return 1000.0 * math.hypot(float(v[0]), float(v[1]))


def ind_native(cap, rows, frame=29):
    """(E, H, Hdel) per window, and the number of windows whose ADE winner differs from the FDE winner."""
    E, acts = cap['E'], cap['acts']
    vals, differ = [], 0
    for i, row in enumerate(rows):
        L = len(row['outside'])
        Ei = [[float(E[i][t][0]), float(E[i][t][1])] for t in range(30)]
        if i in acts:
            Y = acts[i]['Y']
            kind = [int(k) for k in acts[i]['kind']]
            T = [[float(Y[0][t][0]) - Ei[t][0], float(Y[0][t][1]) - Ei[t][1]] for t in range(30)]
            fde = [hyp((float(Y[k][frame][0]) - T[frame][0], float(Y[k][frame][1]) - T[frame][1])) for k in range(len(Y))]
        else:
            kind, fde = [0], [hyp(Ei[frame])]
        f0 = fde[0]
        swaps = [k for k in range(len(kind)) if kind[k] == 2]
        dels = [k for k in range(len(kind)) if kind[k] == 1]
        H = max([0.0] + [f0 - fde[k] for k in swaps])
        Hdel = max([0.0] + [f0 - fde[k] for k in dels]) if L >= 1 else 0.0
        if swaps:
            ade = row['action_ade']
            ka = min(swaps, key=lambda k: (ade[k], k))
            if abs(max(0.0, f0 - fde[ka]) - H) > 1e-6:      # H would change if the ADE winner were reused
                differ += 1
        vals.append([f0, H, Hdel])
    return vals, differ


def ind_pairs(cap, rows, frame=29):
    E, R, c6, res, acts = cap['E'], cap['Rout'], cap['c6'], cap['result'], cap['acts']
    out = []
    for i in range(len(rows)):
        eC = (float(R[i][frame][0]), float(R[i][frame][1]))
        if bool(res.acted['N6|F0'][i]):
            eN = (eC[0] - float(c6[i][frame][0]), eC[1] - float(c6[i][frame][1]))
        else:
            eN = eC
        if bool(res.acted['S|F0'][i]):
            Y, kind = acts[i]['Y'], [int(k) for k in acts[i]['kind']]
            sw = [k for k in range(len(kind)) if kind[k] == 2][int(res.s_choice[i])]
            eS = (eC[0] + float(Y[sw][frame][0]) - float(Y[0][frame][0]), eC[1] + float(Y[sw][frame][1]) - float(Y[0][frame][1]))
        else:
            eS = eC
        out.append([hyp(eC) - hyp(eN), hyp(eN) - hyp(eS)])
    return out


def ind_cell(v):
    n = len(v)
    p = fsum(v) / n
    return dict(point=p, support=n, se_mm=math.sqrt(fsum((x - p) ** 2 for x in v) / (n * (n - 1))))


def ind_reps(cols, M, start=0):
    n = len(cols[0])
    out = []
    for r in range(start, start + 2000):
        counts = [0] * n
        for j in M[r]:
            counts[int(j)] += 1
        out.append([fsum(counts[i] * c[i] for i in range(n)) / n for c in cols])
    return out


def q7(x, p):
    s = sorted(x)
    h = (len(s) - 1) * p
    lo = math.floor(h)
    hi = min(lo + 1, len(s) - 1)
    return s[lo] + (h - lo) * (s[hi] - s[lo])


def ind_seed(c, frame=29):
    rows, cap, M = c['rows'], c['cap'], c['M']
    nat, differ = ind_native(cap, rows, frame)
    cols = [[v[j] for v in nat] for j in range(3)]
    if c['gate']['pass']:
        pr = ind_pairs(cap, rows, frame)
        cols += [[v[j] for v in pr] for j in range(2)]
    return dict(cells={FIELDS[j]: ind_cell(cols[j]) for j in range(len(cols))}, reps=ind_reps(cols, M), differ=differ,
                n=len(rows))


def cells_match(doc_cells, ind_cells):
    if set(doc_cells) != set(ind_cells):
        return False
    for k, ic in ind_cells.items():
        dc = doc_cells[k]
        if set(dc) != {'point', 'unit', 'support', 'se_mm'} or dc['unit'] != 'mm' or dc['support'] != ic['support']:
            return False
        if not (near(dc['point'], ic['point']) and near(dc['se_mm'], ic['se_mm'])):
            return False
    return True


def reps_match(doc_reps, ind_reps_):
    if len(doc_reps) != len(ind_reps_):
        return False
    return all(len(a) == len(b) and all(near(x, y) for x, y in zip(a, b)) for a, b in zip(doc_reps, ind_reps_))


def shape_clean(x, n):
    """No replicate key and no list longer than three in a joint document; never a list of n per-window values."""
    if isinstance(x, dict):
        return 'replicates' not in x and all(shape_clean(v, n) for v in x.values())
    if isinstance(x, list):
        return len(x) <= 3 and all(shape_clean(v, n) for v in x)
    return True


def product_of(c, number):
    rows = [dict(id=r['id'], outside=r['outside'], action_ade=r['action_ade'], **{'F0-29': r['view']}) for r in c['rows']]
    return dict(seed=number, scenes=rows, gate=c['gate'], bootstrap=c['bootstrap'], ordered_ids_sha256=c['order'])


# ------------------------------------------------------------------ main
def main():
    ref, ref_json, good, good_json, fault, fault_json, tmp = [Path(a) for a in sys.argv[1:8]]
    assert not tmp.exists()
    import fde33
    print('fde33', sha(Path(fde33.__file__).read_bytes()))
    rj, gj, fj = [json.loads(p.read_bytes()) for p in (ref_json, good_json, fault_json)]
    cap = pickle.loads((Path(str(good_json) + '.fde_capture.pkl')).read_bytes())
    say(set(cap) == set(SEEDS), 'capture holds the three seeds')
    say(all(str(r['id']).startswith('fixture') for c in cap.values() for r in c['rows']), 'invented windows only')

    # F9 / F8: every file of the reference out tree is byte-identical; only the four endpoint files are new.
    rf = files(ref)
    extra = {FOLDER + '/%d.json' % s for s in SEEDS} | {FOLDER + '/joint.json'}
    for name, folder, res in (('good', good, gj), ('fault', fault, fj)):
        nf = files(folder)
        say(set(nf) == set(rf) | extra, '%s: file set = reference + the four endpoint files' % name)
        same = [k for k in rf if k in nf and rf[k].read_bytes() == nf[k].read_bytes()]
        say(len(same) == len(rf), '%s: %d of %d reference files byte-identical (rows, components, seed, joint, summary)'
            % (name, len(same), len(rf)))
        say(res.get('stage') == 'ended' and res.get('result') == 'PASS', '%s: walk ended and t1_judge accepted' % name)
        say(res.get('handoff') == rj.get('handoff') and res.get('consumers') == rj.get('consumers'),
            '%s: primary and supplement handoff equal to the reference' % name)
        say(res.get('flags_log') == rj.get('flags_log'), '%s: flags31 log equal to the reference' % name)
        say(res.get('judge') == rj.get('judge'), '%s: t1_judge lines equal to the reference' % name)
    fdocs = {s: json.loads((fault / FOLDER / ('%d.json' % s)).read_bytes()) for s in SEEDS}
    say(all(d['status'] == 'failed' and d['failure'] == dict(stage='compute', category='unexpected_RuntimeError')
            and 'cells' not in d for d in fdocs.values()), 'fault: each seed record failed at compute, no cells')
    fjoint = json.loads((fault / FOLDER / 'joint.json').read_bytes())
    say(fjoint['status'] == 'failed' and fjoint['pooled'] is None, 'fault: joint record failed, no pooled value')

    # F1-F6 on the good walk: records against the independent recomputation.
    docs = {s: json.loads((good / FOLDER / ('%d.json' % s)).read_bytes()) for s in SEEDS}
    joint = json.loads((good / FOLDER / 'joint.json').read_bytes())
    ind = {}
    for s in SEEDS:
        c, d = cap[s], docs[s]
        ind[s] = i = ind_seed(c)
        passed = bool(c['gate']['pass'])
        say(d['status'] == 'complete' and d['frame'] == 30 and d['unit'] == 'mm' and d['arm'] == 'F0-29',
            '%d: record complete, frame 30, mm, F0-29' % s)
        say(set(d['cells']) == set(FIELDS if passed else FIELDS[:3]), '%d: fields %s (gate %s)'
            % (s, 'all five' if passed else 'E, H, Hdel', 'passed' if passed else 'failed'))
        say(cells_match(d['cells'], i['cells']), '%d: F1 cells equal the independent recomputation' % s)
        say(reps_match(d['replicates'], i['reps']), '%d: F5 2,000 replicate means equal the independent ones' % s)
        ids = [r['id'] for r in c['rows']]
        dig = sha(json.dumps(ids, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))
        say(d['windows'] == len(ids) and d['order_sha256'] == dig == c['order'], '%d: window count and ordered list' % s)
        say(i['differ'] >= 1, '%d: F2 exercised: %d windows whose ADE winner differs from the FDE winner'
            % (s, i['differ']))
    passers = [s for s in SEEDS if cap[s]['gate']['pass']]
    say(joint['passing'] == passers and joint['status'] == 'complete', 'F6 joint complete, passing %s' % passers)
    if len(passers) >= 2:
        n = ind[passers[0]]['n']
        for j, k in enumerate(FIELDS):
            p = fsum(ind[s]['cells'][k]['point'] for s in passers) / len(passers)
            mean = [fsum(ind[s]['reps'][r][j] for s in passers) / len(passers) for r in range(2000)]
            band = [q7(mean, .025), q7(mean, .975)]
            pk = joint['pooled'][k]
            say(near(pk['point'], p) and pk['support'] == n and all(near(a, b) for a, b in zip(pk['ci95'], band)),
                'F6 pooled %s: point and band equal the independent ones' % k)

    # F7: shapes.
    say(shape_clean(joint, None), 'F7 joint: no replicate key, no list longer than three')
    for s in SEEDS:
        d = docs[s]
        keys = {'analysis', 'arm', 'status', 'failure', 'seed', 'unit', 'frame', 'gate', 'adapter_sha256', 'windows',
                'order_sha256', 'cells', 'columns', 'replicates'}
        w = len(d['cells'])
        say(set(d) == keys and len(d['replicates']) == 2000 and all(len(r) == w for r in d['replicates'])
            and d['columns'] == list(FIELDS[:w]), '%d: F7 record keys and replicate shape (2,000 x %d) exact' % (s, w))
    bad = []
    for k, p in files(good).items():
        if k.startswith(FOLDER + '/'):
            continue
        b = p.read_bytes()
        if any(f.encode() in b for f in FIELDS + (FOLDER,)):
            bad.append(k)
    say(not bad, 'F7 no FDE field in any other output file %s' % bad)
    neg = dict(joint, pooled=dict(joint['pooled'] or {}, replicates=[[0.0] * 5] * 2000))
    say(not shape_clean(neg, None), 'F7 negative: the shape check catches replicates in a joint document')

    # Mutants on the caught inputs: each must be rejected.
    s = passers[0] if passers else SEEDS[0]
    c = cap[s]
    prod = product_of(c, s)
    good_doc = fde33.seed(s, prod, c['cap'], c['M'])
    say(good_doc['status'] == 'complete' and cells_match(good_doc['cells'], ind[s]['cells']),
        'baseline: fde33.seed on the caught inputs reproduces the record')
    m1 = fde33.seed(s, prod, c['cap'], c['M'], frame=28)
    say(m1['status'] != 'complete' or not cells_match(m1['cells'], ind[s]['cells']), 'F1 negative: frame 29 rejected')
    orig_native = fde33.native

    def native_ade(cap_, rows, frame=29):
        X = orig_native(cap_, rows, frame)
        E, acts = cap_['E'], cap_['acts']
        for i, row in enumerate(rows):
            if i in acts:
                Y, kind = np.asarray(acts[i]['Y'], float), np.asarray(acts[i]['kind'])
                J = 1000.0 * np.linalg.norm((Y - Y[0] + E[i])[:, frame], axis=-1)
                sw = np.flatnonzero(kind == 2)
                ade = np.asarray(row['action_ade'][:len(Y)])
                k = sw[np.argmin(ade[sw])]
                X[i, 1] = max(0.0, J[0] - J[k])
        return X
    fde33.native = native_ade
    try:
        m2 = fde33.seed(s, prod, c['cap'], c['M'])
    finally:
        fde33.native = orig_native
    say(m2['status'] != 'complete' or not cells_match(m2['cells'], ind[s]['cells']),
        'F2 negative: the ADE winner reused for H rejected')
    m3 = fde33.seed(s, prod, c['cap'], c['M'], rows_from=2000)
    say(m3['status'] == 'complete' and not reps_match(m3['replicates'], ind[s]['reps']),
        'F5 negative: rows 2,000-3,999 give other replicate means')
    M2 = c['M'].copy()
    M2[0, 0] = (M2[0, 0] + 1) % M2.shape[1]
    m4 = fde33.seed(s, prod, c['cap'], M2)
    say(m4['status'] == 'failed' and m4['failure']['category'] == 'fde_matrix', 'F5 negative: altered matrix refused (%s)'
        % m4.get('failure'))
    if passers:
        m5 = fde33.seed(s, prod, dict(c['cap'], Rout=c['cap']['E']), c['M'])
        say(m5['status'] == 'failed' and m5['failure']['category'] == 'fde_rebuild',
            'F3 negative: C without the calibration refused (%s)' % m5.get('failure'))
    m6 = fde33.seed(s, prod, dict(c['cap'], E=c['cap']['E'] + 1e-9), c['M'])
    say(m6['status'] == 'failed' and m6['failure']['category'] == 'fde_native',
        'F4 negative: truth moved by 1e-6 mm refused (%s)' % m6.get('failure'))
    rows_x = [dict(r) for r in prod['scenes']]
    rows_x[0] = dict(rows_x[0], **{'F0-29': dict(rows_x[0]['F0-29'], C_eval=rows_x[0]['F0-29']['C_eval'] + 1e-9)})
    m7 = fde33.seed(s, dict(prod, scenes=rows_x), c['cap'], c['M'])
    say(m7['status'] == 'failed' and m7['failure']['category'] == 'fde_view', 'X1 negative: another fit refused (%s)'
        % m7.get('failure'))
    ref_list = (docs[SEEDS[0]]['windows'], docs[SEEDS[0]]['order_sha256'])
    again = fde33.together(docs, ref_list)
    say(again.get('pooled') == joint.get('pooled') and again['status'] == joint['status'],
        'baseline: together() on the records read back reproduces the joint record')
    if len(passers) >= 2:
        dx = dict(docs)
        dx[passers[1]] = dict(docs[passers[1]], order_sha256='0' * 64)
        m8 = fde33.together(dx, ref_list)
        say(m8['pooled'] is None and m8['failure']['category'] == 'window_lists_differ',
            'F6 negative: another window list gives no pooled value')
        orig_pooled = fde33.pooled
        fde33.pooled = lambda d_, p_, n_: dict(orig_pooled(d_, p_, n_), replicates=[[0.0] * 5] * 2000)
        try:
            m9 = fde33.together(docs, ref_list)
        finally:
            fde33.pooled = orig_pooled
        say(m9['pooled'] is None and m9['failure']['category'] == 'fde_joint_shape',
            'F7 negative: a joint carrying replicates is refused by fde33 itself')

    # X2: restore after the first call and at exit (unit test with stand-in objects).
    calls = []

    class Kernel:
        pass
    kernel = Kernel()

    def score_ext(dev, X, Y0, E, acts, **k):
        calls.append('_debug' in k)
        if '_debug' in k:
            k['_debug'].update(Rout=np.zeros((1, 30, 2)), c6_out=np.zeros((1, 30, 2)))
        return NS()
    kernel.score_ext = score_ext
    g = {'cl298_core': kernel}
    fit = eval(compile('lambda: None', 'x2', 'eval'), g)
    dr = NS(build_matrix=lambda n: np.zeros((1, n), dtype=int))
    seen = []

    def scoring(*a, **k):
        seen.append(kernel.score_ext is not score_ext)
        dev = NS(L=[0])
        kernel.score_ext(dev, None, np.zeros((1, 30, 2)), np.zeros((1, 30, 2)), {})
        kernel.score_ext(dev, None, np.zeros((1, 30, 2)), np.zeros((1, 30, 2)), {})
        return [dict(seed=1)]
    fake = NS(scoring=scoring, r=NS(fit=fit), draws=dr)
    orig_build = dr.build_matrix
    tmp.mkdir()
    with fde33.attached(fake, tmp):
        fake.scoring()
        inside = fake.scoring is not scoring and kernel.score_ext is score_ext and dr.build_matrix is orig_build
    say(calls == [True, False] and seen == [True], 'X2 only the first score_ext call of a scoring call gets _debug')
    say(inside and fake.scoring is scoring and kernel.score_ext is score_ext and dr.build_matrix is orig_build,
        'X2 score_ext and build_matrix restored after the scoring call, scoring restored at exit')
    rec = json.loads((tmp / FOLDER / '1.json').read_bytes())
    say(rec['status'] == 'failed' and rec['failure']['stage'] == 'compute', 'X2 a broken product is a failed record, '
        'not an exception (%s)' % rec.get('failure'))

    print('RESULT: %s (%d checks, %d failed)' % ('PASS' if all(OK) else 'FAIL', len(OK), OK.count(False)))
    sys.exit(0 if all(OK) else 1)


main()
