"""Local test of b2_k115_01.py (research 11, 2026-12-26; PC only, synthetic data, no server file).
1. the program's selftest; 2. nd_lists on a synthetic actions.jsonl (fields id, slots, outside plus filler fields) and
wf_lists on a synthetic REDUCED structure (31 roster slots plus empty slots), against the lists written here;
3. analyse on 60 synthetic windows against an independent brute-force key product written here (itertools), with
windows built to have no common key by a disjoint outside list, a disjoint roster, or a different slot 0 with
disjoint rosters; 4. must-fail: one window changed to share one roster and one outside object leaves the empty set.
usage: python -I -B test_b2_k115_01.py <b2_k115_01.py> <folder with deep_02.py> <folder with deep_sec4_01.py> <tmp>"""
import importlib.util
import itertools
import json
import os
import sys

prog, d02, s4dir, tmp = sys.argv[1:5]
spec = importlib.util.spec_from_file_location('k115', prog)
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)
P.D = P.load(os.path.abspath(d02), 'deep_02.py', P.DEEP_SHA, 'deep02')
P.S4 = P.load(os.path.abspath(s4dir), 'deep_sec4_01.py', P.S4_SHA, 's4')
P.S4.D = P.D
ok_all = True


def report(name, ok, info=''):
    global ok_all
    ok_all &= bool(ok)
    print('TEST', 'PASS' if ok else 'FAIL', name, '' if ok else info)


for name, ok, info in P.selftest():
    report('selftest ' + name, ok, info)

# synthetic windows
wins, ND, WF = [], {}, {}
for i in range(60):
    w = 'scn%02d_%d' % (i, 1000 + i)
    s0 = 1000 + i
    roster = [s0 * 10 + k for k in range(1, 32)]
    outs = [s0 * 100 + k for k in range(1 + i % 5)]
    wr, wo, ws0 = list(roster), list(outs), s0
    kind = i % 6
    if kind == 1:
        wo = [x + 7 for x in outs]                 # outside lists disjoint
    elif kind == 2:
        wr = [x + 50000 for x in roster]           # rosters disjoint
    elif kind == 3:
        ws0, wr = s0 + 1, [x + 90000 for x in roster]   # other slot 0, rosters disjoint
    elif kind == 4:
        wr = roster[:-1] + [outs[0]]               # one object moved between lists
    wins.append(w)
    ND[w] = ([s0] + roster, outs if i % 10 != 9 else [])
    WF[w] = ([ws0] + wr, wo)

path = os.path.join(tmp, 'actions.jsonl')
with open(path, 'x', encoding='utf-8') as f:
    for w in wins:
        sl, ou = ND[w]
        f.write(json.dumps(dict(id=w, index=0, slots=sl, outside=ou, actions=[['S0']], action_ade=[1.5])) + '\n')
ndm = P.nd_lists(path)
want_nd = {w: (tuple(ND[w][0]), tuple(ND[w][1])) for w in wins if ND[w][1]}
report('nd_lists keeps id, slots, outside of windows with an outside list', ndm == want_nd, str(len(ndm)))

rows, b7 = [], []
for w in wins:
    sl, ou = WF[w]
    rows.append((list(sl), list(ou), [0.0], None, None, None))
    b7.append((w, 1, 0.0, 0.0))
z = (None,) * 9 + (rows, None, b7)
wfm = P.wf_lists(z)
report('wf_lists keeps slots and outs', wfm == {w: (tuple(WF[w][0]), tuple(WF[w][1]), 0) for w in wins}, str(len(wfm)))
rows_pad = [(r[0] + [None], r[1]) + r[2:] for r in rows]
wfp = P.wf_lists((None,) * 9 + (rows_pad, None, b7))
report('wf_lists drops a trailing empty slot and counts it', all(v[2] == 1 for v in wfp.values()) and
       {w: v[:2] for w, v in wfp.items()} == {w: v[:2] for w, v in wfm.items()}, str(len(wfp)))
rows_short = [(r[0][:-1], r[1]) + r[2:] for r in rows]
try:
    P.wf_lists((None,) * 9 + (rows_short, None, b7))
    report('wf_lists refuses a 30-slot roster with outs through wf_expected', False)
except Exception as e:    # deep_02's own Stop class
    report('wf_lists refuses a 30-slot roster with outs through wf_expected',
           type(e).__name__ == 'Stop' and str(e) == 'WF slots', repr(e))


def brute(nd, wf):
    a = {(str(r), str(o)) for r, o in itertools.product(nd[0][1:], nd[1])}
    b = {(str(r), str(o)) for r, o in itertools.product(wf[0][1:], wf[1])}
    return not (a & b)


common, empty, viol = P.analyse(ndm, wfm, wins)
want_common = [w for w in wins if w in ndm]
want_empty = [w for w in want_common if brute(ndm[w], wfm[w])]
report('analyse: common windows in the given order', common == want_common, str(len(common)))
report('analyse: no-common-key windows equal the brute-force product', [w for w, _ in empty] == want_empty,
       str((len(empty), len(want_empty))))
report('analyse: property holds, no violation', viol == 0, str(viol))
kinds = {}
for w, x in empty:
    k = int(w[3:5]) % 6
    kinds[k] = kinds.get(k, 0) + 1
report('the empty windows are kinds 1, 2, 3 only', set(kinds) == {1, 2, 3}, str(kinds))
lines = P.summary(empty)
c = dict(kv.split('=') for kv in lines[0].split()[1:])
want_ro = sum(1 for w in want_empty if not set(map(str, ndm[w][0][1:])) & set(map(str, wfm[w][0][1:])))
want_oo = sum(1 for w in want_empty if not set(map(str, ndm[w][1])) & set(map(str, wfm[w][1])))
report('summary counts against the brute force', int(c['windows']) == len(want_empty) and
       int(c['roster_overlap_zero']) == want_ro and int(c['outside_overlap_zero']) == want_oo, lines[0])
flags = dict(kv.split('=') for kv in lines[1].split()[1:])
want_s0 = sum(1 for w in want_empty if str(ndm[w][0][0]) == str(wfm[w][0][0]))
report('summary slot-0 equal count', int(flags['s0_equal']) == want_s0, lines[1])
report('window id token check: every synthetic id holds slot 0 on the NDPNet side',
       int(flags['wid_has_s0_nd']) == len(want_empty), lines[1])
sh = P.show_line(empty[0][0], ndm[empty[0][0]], wfm[empty[0][0]])
report('show line lists the identifiers', sh.startswith('K115_SHOW ' + empty[0][0]) and 'nd_outside=' in sh, sh[:120])

# must fail: share one roster and one outside object in the first empty window
w0 = empty[0][0]
nd0 = ndm[w0]
wf2 = dict(wfm)
wf2[w0] = ((wfm[w0][0][0], nd0[0][1]) + wfm[w0][0][2:], (nd0[1][0],) + wfm[w0][1][1:], 0)
_, empty2, viol2 = P.analyse(ndm, wf2, wins)
report('must fail: a window sharing one roster and one outside object leaves the empty set',
       w0 not in [w for w, _ in empty2] and len(empty2) == len(empty) - 1 and viol2 == 0, str(len(empty2)))
print('RESULT', 'PASS' if ok_all else 'FAIL')
