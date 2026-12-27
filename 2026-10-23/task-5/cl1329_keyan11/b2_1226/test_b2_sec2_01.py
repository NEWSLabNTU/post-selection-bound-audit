"""Local test of b2_sec2_01.py (research 11, 2026-12-26; PC only, synthetic data, no server file).
1. the program's selftest; 2. compute() on synthetic seeds of four models (T1-style menus, 40 windows, three seeds,
one failing Wayformer seed) with an independent recomputation of D_A, O, W2 and of the common-key pair and set values
(numpy argmax over the keys in both menus, written here separately from the program); DenseTNT lines only in the sink;
3. must-fail: a model whose S increment is nonzero where S does not act is counted, and the identity still holds.
usage: python -I -B test_b2_sec2_01.py <b2_sec2_01.py> <folder holding deep_sec4_01.py and deep_02.py>"""
import contextlib
import importlib.util
import io
import os
import re
import sys

import numpy as np

prog, wdir = sys.argv[1:3]
spec = importlib.util.spec_from_file_location('b2s2', prog)
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)
ok_all = True


def report(name, ok, info=''):
    global ok_all
    ok_all &= bool(ok)
    print('TEST', 'PASS' if ok else 'FAIL', name, '' if ok else info)


for name, ok, info in P.selftest():
    report('selftest ' + name, ok, info)
P.S4 = P.load_s4(os.path.abspath(wdir))
P.D = P.S4.load_deep(os.path.abspath(wdir))
P.S4.D = P.D
S4 = P.S4

rng = np.random.default_rng(7)
n = 40
canon = ['w%02d' % i for i in range(n)]
OBJ = ['o%d' % i for i in range(12)]
repl = {m: rng.random(n) < 0.85 for m in P.MODELS}
for m in P.MODELS:
    repl[m][:3] = True
spec_of = {}
for m in P.MODELS:
    for z, w in enumerate(canon):
        if not repl[m][z]:
            spec_of[m, w] = ('T1', ('ego', 'o0'), ())
            continue
        base = rng.permutation(12)
        if m in ('NDPNet', 'DenseTNT'):
            slots = ('ego',) + tuple(OBJ[i] for i in sorted(base[:3]))
            outs = tuple(OBJ[i] for i in sorted(base[3:7]))
        else:
            slots = ('ego',) + tuple(OBJ[i] for i in sorted(base[:4]))
            outs = tuple(OBJ[i] for i in sorted(base[2:6]))
        spec_of[m, w] = ('T1', slots, outs)
# NDPNet and DenseTNT share the roster
for z, w in enumerate(canon):
    spec_of['DenseTNT', w] = spec_of['NDPNet', w] if repl['NDPNet'][z] == repl['DenseTNT'][z] else spec_of['DenseTNT', w]


def seed(m, k, gate=True, xoff=False):
    s = S4.Seed()
    s.ids, s.gate, s.boot = list(canon), gate, 'x'
    s.repl = repl[m].copy()
    X = np.where(rng.random(n) < 0.4, rng.normal(size=n), 0.0)
    X[~s.repl] = 0.0
    Y = rng.normal(size=n)
    if xoff:
        X[np.flatnonzero(s.repl & (X == 0.0))[:2]] = 0.25
    B = rng.normal(size=n)
    s.prop_src = {'S': (X, B, X + B), 'N6': (Y, B, Y + B)}
    s.s_exact = (X != 0.0) & s.repl
    if xoff:
        s.s_exact[np.flatnonzero(X == 0.25)] = False
    s.s_lower = X != 0.0
    s.menu = {}
    for z, w in enumerate(canon):
        sp = spec_of[m, w]
        nk = (len(sp[1]) - 1) * len(sp[2])
        if nk:
            s.menu[w] = (sp, float(rng.normal() + 2), rng.normal(size=nk) + 2)
    return s


R = {m: [seed(m, k, gate=not (m == 'Wayformer' and k == 1), xoff=(m == 'AutoBot')) for k in range(3)]
     for m in P.MODELS}
for m in P.MODELS:
    for k in range(3):
        bad = [w for w in canon if (w in R[m][k].menu) != bool(repl[m][canon.index(w)])]
        assert not bad
menus_raw = {m: [s.menu for s in R[m]] for m in P.MODELS}
M = P.D.build_matrix(n)


class FakeSink(P.Sink):
    pass


sink = FakeSink('unused')
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    rc = P.compute(R, menus_raw, {}, canon, M, sink)
out = buf.getvalue().splitlines()
report('compute returns 0', rc == 0, str(rc))
report('no DenseTNT text on stdout', not any('DenseTNT' in x for x in out))
report('DenseTNT lines in the sink', len(sink.dt) > 0 and all('DenseTNT' in x for x in sink.dt), str(len(sink.dt)))


def grab(lines, prefix):
    return [x for x in lines if x.startswith(prefix)]


def kv(line):
    return dict(re.findall(r'(\w+)=(\S+)', line))


# independent D_A, O, W2
common = np.logical_and.reduce([repl[m] for m in P.MODELS])
for m in ('NDPNet', 'AutoBot', 'Wayformer'):
    use = [s for s in R[m] if s.gate]
    for sup, U in (('repl', repl[m]), ('all', np.ones(n, dtype=bool))):
        da, o, w2 = [], [], []
        for s in use:
            X, Y = s.prop_src['S'][0], s.prop_src['N6'][0]
            A = (X != 0.0) if m == 'Wayformer' else s.s_exact
            da.append(np.where(A, X - Y, 0.0))
            o.append(np.where(A, 0.0, -Y))
            w2.append(X - Y)
        ref = [float(np.mean(np.stack(v), axis=0)[U].mean()) for v in (da, o, w2)]
        line = [x for x in grab(out, 'DA %s %s ' % (m, sup))]
        got = kv(line[0]) if line else {}
        okv = line and all(abs(float(got[k]) - r) <= 1e-12 for k, r in zip(('D_A', 'O', 'W2'), ref))
        report('D_A O W2 against independent %s %s' % (m, sup), okv, '%s %s' % (got, ref))
ab = [kv(x) for x in grab(out, 'DA_CHECK AutoBot ')]
report('must fail: X nonzero off A counted (AutoBot)', len(ab) == 3 and all(int(x['offact_X_nonzero']) == 2 for x in ab),
       str(ab))
ndp = [kv(x) for x in grab(out, 'DA_CHECK NDPNet ')]
report('no off-A X for NDPNet', all(int(x['offact_X_nonzero']) == 0 for x in ndp))
rline = kv(grab(out, 'DA AutoBot repl ')[0])
report('R carries the off-A increment (AutoBot)', float(rline['R']) > 0 and abs(float(rline['W2_minus_sum'])) <= 1e-12,
       str(rline))
wf = [kv(x) for x in grab(out, 'DA Wayformer ')]
report('Wayformer uses two passing seeds', all(x['seeds_used'] == '2' for x in wf), str(wf))


# independent common-key pair values
def smenu(m, w):
    use = [s for s in R[m] if s.gate]
    sp = use[0].menu[w][0]
    keys = [('R', P.S4.oid(sp[1][i]), P.S4.oid(sp[2][j])) for i in range(1, len(sp[1])) for j in range(len(sp[2]))]
    g = np.mean([s.menu[w][1] for s in use]) - np.mean(np.stack([s.menu[w][2] for s in use]), axis=0)
    return keys, g


def best(keys, g, K):
    idx = [j for j, k in enumerate(keys) if k in K]
    if not idx:
        return 0.0, None
    j = idx[int(np.argmax(g[idx]))]
    return max(0.0, float(g[j])), (keys[j] if g[j] > 0 else None)


cw = [canon[z] for z in np.flatnonzero(common)]
for a, b in (('NDPNet', 'AutoBot'), ('AutoBot', 'Wayformer'), ('Wayformer', 'NDPNet')):
    gs = hb = 0.0
    both = same = 0
    for w in cw:
        ka, ga = smenu(a, w)
        kb, gb = smenu(b, w)
        K = set(ka) & set(kb)
        _, wa = best(ka, ga, K)
        h, wb = best(kb, gb, K)
        hb += h
        if wa is not None:
            gs += float(gb[kb.index(wa)])
            if wb is not None:
                both += 1
                same += int(wa == wb)
    got = kv(grab(out, 'CK_PAIR %s %s ' % (a, b))[0])
    okp = abs(float(got['retained_K']) - gs / hb) <= 1e-12 and int(got['same_winner_K']) == same and \
        int(got['both_winners_K']) == both and got['used_keys_outside_K'] == '0'
    report('common-key pair against independent %s %s' % (a, b), okp, '%s %s %s %s' % (got, gs / hb, same, both))
    full = kv(grab(out, 'CK_PAIR_FULL %s %s ' % (a, b))[0])
    report('must fail: full-menu winners outside K counted %s %s' % (a, b),
           int(full['mustfail_full_winner_outside_K']) > 0 and full['mustfail_injected'] == 'DETECTED', str(full))
# independent three-model set
st = ('NDPNet', 'AutoBot', 'Wayformer')
cs = sk = 0.0
for w in cw:
    mg = {m: dict(zip(*smenu(m, w))) for m in st}
    sh = set.intersection(*[set(mg[m]) for m in st])
    if sh:
        cs += max(0.0, max(float(np.mean([mg[m][k] for m in st])) for k in sh))
        sk += float(np.mean([max(0.0, max(mg[m][k] for k in sh)) for m in st]))
got = kv(grab(out, 'CK_SET NDPNet_AutoBot_Wayformer ')[0])
report('common-key set against independent', abs(float(got['ratio_K']) - cs / sk) <= 1e-12 and
       got['used_keys_outside_shared'] == '0' and int(got['mustfail_full_maximiser_outside_shared']) > 0,
       '%s %s' % (got, cs / sk))
ks = [kv(x) for x in grab(out, 'KS_PAIR NDPNet AutoBot ')]
report('key structure classes add up', ks and int(ks[0]['A_keys_not_in_B']) == sum(
    int(ks[0][k]) for k in ('out_not_in_B_roster_only', 'in_not_in_B_candidates_only', 'both', 'neither')), str(ks))
km = grab(out, 'KS_DIST NDPNet own roster_out_objects ')
report('per-model roster distribution printed', km and 'min=3.0' in km[0] and 'max=3.0' in km[0], str(km))
print('ALL PASS' if ok_all else 'SOME FAIL')
