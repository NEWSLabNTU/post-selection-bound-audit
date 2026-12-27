# Ruler sheet (note e18a3493) table 2: groups 1-3 from the stored first-read records of NDPNet, AutoBot, Wayformer and
# DenseTNT (WOMD).  No truth, label or annotation.  DenseTNT lines only into /home/thsxw/cl1329_ruler_1225/densetnt/t2.json (0700 folder).
# Embedded program: t2_01.py sha256 003ff1d2220dc8cdf1d991cf58d08220a45e1e7c9e78ab133244d7fb6cced5fc
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1"
echo "STEP host $(hostname) $(date '+%F %T %z')"
W=/home/thsxw/cl1329_ruler_1225
AV=$(df -B1 --output=avail /home/thsxw | tail -1 | tr -d ' ')
echo "DF_HOME_AVAIL_BYTES $AV"
if [ "$AV" -lt 50000000000 ]; then echo "STOP df"; exit 3; fi
if [ -e "$W" ]; then echo "STOP exists"; exit 3; fi
mkdir -m 700 "$W" && mkdir -m 700 "$W/densetnt" || { echo "STOP mkdir"; exit 3; }
cd /home/thsxw || exit 3
nice -n 19 taskset -c 8,11,15,16,17,18,21,22 $ENVV "$PY" -I -B - run \
  /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01 /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1 /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root /home/thsxw/WF-MAIN-CL1313-a01 "$W/densetnt/t2.json" <<'PYEOF'
"""Ruler sheet, table 2 (note e18a3493 section 2; research 11, 2026-12-25).  Post-hoc description, not a registered result.
Reads only the stored first-read records of four WOMD cells; no truth, label or annotation file is opened.
  T1 (NDPNet, DenseTNT): restricted/<seed>/actions.jsonl and seed.json (gate only)
  AB (AutoBot): seed/<seed>/ARM_GAINS.csv, window_quantities.csv, SEED_AGGREGATES.json (gate, arms.acted_counts, n)
  WF (Wayformer): WF-MAIN-CL1313-<ss>-a01/private/REDUCED.bin (reduced.py format: rows, arms, b7, vars(z)['gate'])
Groups:
  G1  per arm: non-replaceable windows whose increment over calibration is not 0 (exact float compare)
  G2  main rows, the eleven arms (minus calibration) and H: all-window mean and replaceable-conditional mean
  G3  S and N6 acting rates over all windows, replaceable windows and windows with a finite decision score
  MUTANT1  one non-replaceable window's S increment set to 1.0 in memory: the G1 count must rise by exactly 1
  MUTANT2  S acting rate over all windows against replaceable windows: must differ when 0 < acted and repl < n
Prints aggregates only.  For DenseTNT every line goes into one JSON file (mode 600 in a 0700 folder); stdout carries
only the file digest, its size and MUTANT1 (a property of this code, not a DenseTNT value).
usage: python -I -B - selftest
       python -I -B - run <NDP root> <DT root> <AB root> <WF root> <DT output file>"""
import csv
import hashlib
import io
import json
import math
import os
import struct
import sys

import numpy as np

SEEDS = ('20261006', '20261007', '20261008')
VIEWS = ('F0-29', 'F0-36-weight6')
ELEVEN = ('C|F0', 'CG|F0', 'Sdonor|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6-1se', 'M1', 'M2')
THIRTEEN = ('N6|F0', 'S|F0') + ELEVEN
MAIN = ('B', 'W3', 'W4', 'N6_S0', 'W2', 'W1', 'S_S0', 'B_minus_W3')
WF_ARMS = ('C|F0', 'CG|F0', 'S|F0', 'Sdonor|F0', 'M1', 'M2', 'N6-1se') + tuple('N%d|F0' % i for i in range(1, 7))
WF_PAIRED = ('N6-M1', 'M2-Ceval', 'N6-M2', 'N6-1se-N6', 'Ceval-Ctrain')


class Stop(Exception):
    pass


def need(v, msg):
    if not v:
        raise Stop(msg)


def fmt(x):
    if x is None:
        return 'NA'
    if isinstance(x, (bool, np.bool_)):
        return 'yes' if x else 'no'
    if isinstance(x, (int, np.integer)):
        return str(int(x))
    return repr(float(x))


class Rec:
    """One seed of one cell.  Arrays are per window in the record's own order."""

    def __init__(self, n):
        self.n = n
        self.gate = None
        self.repl = None
        self.menu = None
        self.inc = {}          # view -> arm -> float array (increment over calibration), or missing
        self.inc_stored = {}   # AutoBot only: the stored increment column
        self.main = {}         # row -> float array or None
        self.H = None
        self.acted = {}        # 'S' / 'N6' -> (bool array or None, kind, aggregate count or None)
        self.finite = {}       # 'S' / 'N6' -> bool array or None


# ------------------------------------------------------------------------------------------------ T1 (NDPNet, DenseTNT)
def t1_rows(lines):
    """Parse T1 actions.jsonl lines into a Rec.  Action order (policies.action_map): S0, D x n, R x n*l, O x n."""
    vals = []
    for line in lines:
        if not line.strip():
            continue
        d = json.loads(line)
        l, n = len(d['outside']), len(d['slots']) - 1
        acts, v = d['actions'], d['action_ade']
        need(len(acts) == len(v) == 1 + n + n * l + n, 'physical order')
        need(acts[0][0] == 'S0' and all(a[0] == 'D' for a in acts[1:1 + n])
             and all(a[0] == 'R' for a in acts[1 + n:1 + n + n * l])
             and all(a[0] == 'O' for a in acts[1 + n + n * l:]), 'action kinds')
        r = [float(x) for x in v[1 + n:1 + n + n * l]]
        H = max(0.0, float(v[0]) - min(r)) if l else 0.0
        row = dict(l=l, menu=1 + n + n * l, H=H)
        for view in VIEWS:
            f = d[view]
            c = float(f['C_eval'])
            tot = {'N6|F0': float(f['N6']), 'S|F0': float(f['S'])}
            for k in ELEVEN:
                tot[k] = float(f['other_totals'][k])
            row[view] = dict(c=c, tot=tot)
            if view == VIEWS[0]:
                w3 = f['W3']
                row['main'] = dict(B=c, W3=None if w3 is None else float(w3), W4=float(f['W4']), N6_S0=float(f['N6']),
                                   W2=float(f['W2']), W1=float(f['W1']), S_S0=float(f['S']),
                                   B_minus_W3=None if w3 is None else c - float(w3))
                need(type(f['S_abstain']) is bool, 'S flag')
                row['S_act'] = not f['S_abstain']
                a6 = f.get('N6_abstain', 'absent')
                row['N6_act'] = None if a6 in ('absent', None) else (not a6)
                if 'N6_projection' in f:
                    p = f['N6_projection']
                    row['N6_fin'] = (l >= 1 and type(p) is float and math.isfinite(p) and p != 0.0)
                else:
                    row['N6_fin'] = None
                if 'S_eligible' in f and f['S_eligible'] is not None:
                    need(f['S_eligible'] == (l >= 1), 'S_eligible against the menu')
        vals.append(row)
    n = len(vals)
    rec = Rec(n)
    rec.repl = np.array([x['l'] >= 1 for x in vals], dtype=bool)
    rec.menu = np.array([x['menu'] for x in vals], dtype=np.int64)
    rec.H = np.array([x['H'] for x in vals])
    for view in VIEWS:
        c = np.array([x[view]['c'] for x in vals])
        rec.inc[view] = {k: np.array([x[view]['tot'][k] for x in vals]) - c for k in THIRTEEN}
    for k in MAIN:
        col = [x['main'][k] for x in vals]
        rec.main[k] = None if any(v is None for v in col) else np.array(col)
    rec.acted['S'] = (np.array([x['S_act'] for x in vals], dtype=bool), 'exact', None)
    a6 = [x['N6_act'] for x in vals]
    if any(v is None for v in a6):
        rec.acted['N6'] = (rec.inc[VIEWS[0]]['N6|F0'] != 0.0, 'lower_bound', None)
    else:
        rec.acted['N6'] = (np.array(a6, dtype=bool), 'exact', None)
    f6 = [x['N6_fin'] for x in vals]
    rec.finite['N6'] = None if any(v is None for v in f6) else np.array(f6, dtype=bool)
    rec.finite['S'] = None
    return rec


def t1_seed(root, seed):
    d = os.path.join(root, 'restricted', seed)
    with open(os.path.join(d, 'actions.jsonl'), encoding='utf-8') as f:
        rec = t1_rows(f)
    with open(os.path.join(d, 'seed.json'), encoding='utf-8') as f:
        g = json.load(f)['gate']['pass']
    need(type(g) is bool, 'gate')
    rec.gate = g
    return rec


# ------------------------------------------------------------------------------------------------ AutoBot
def ab_from(arm_text, wq_text, agg):
    nm = lambda a: a.replace('|', '_')
    rows = list(csv.DictReader(io.StringIO(arm_text)))
    wq = {r['window_id']: r for r in csv.DictReader(io.StringIO(wq_text))}
    n = len(rows)
    need(n == int(agg['n']) == len(wq), 'AB support')
    rec = Rec(n)
    rec.gate = agg['gate']['pass']
    need(type(rec.gate) is bool, 'gate')
    g = lambda col: np.array([float(r[col]) for r in rows])
    rec.repl = np.array([int(r['replaceable']) == 1 for r in rows], dtype=bool)
    Lw = np.array([int(wq[r['scenario_id']]['L_w']) for r in rows])
    need(np.array_equal(rec.repl, Lw >= 1), 'replaceable against L_w')
    need(int(rec.repl.sum()) == int(agg['arms']['replaceable']), 'replaceable count')
    nocc = np.array([int(wq[r['scenario_id']]['n_occ']) for r in rows])
    rec.menu = 1 + nocc + 14 * Lw
    rec.H = np.array([float(wq[r['scenario_id']]['H_top1']) for r in rows])
    c = g('C_eval_minus_S0_mm')
    ctr = g('C_train_minus_S0_mm')
    tot = {k: g('%s_total_mm' % nm(k)) for k in THIRTEEN}
    rec.inc['F0'] = {k: tot[k] - c for k in THIRTEEN}
    rec.inc_stored = {k: g('%s_increment_mm' % nm(k)) for k in THIRTEEN}
    rec.main = dict(B=c, W3=ctr, W4=tot['N6|F0'] - c, N6_S0=tot['N6|F0'], W2=tot['S|F0'] - tot['N6|F0'],
                    W1=tot['S|F0'] - c, S_S0=tot['S|F0'], B_minus_W3=c - ctr)
    rec.acted['S'] = (np.array([int(r['S_F0_action_row']) >= 0 for r in rows], dtype=bool), 'exact', None)
    rec.acted['N6'] = (None, 'aggregate', int(agg['arms']['acted_counts']['N6|F0']))
    rec.finite = {'S': None, 'N6': None}
    return rec


def ab_seed(root, seed):
    d = os.path.join(root, 'seed', seed)
    with open(os.path.join(d, 'ARM_GAINS.csv'), encoding='utf-8', newline='') as f:
        a = f.read()
    with open(os.path.join(d, 'window_quantities.csv'), encoding='utf-8', newline='') as f:
        w = f.read()
    with open(os.path.join(d, 'SEED_AGGREGATES.json'), encoding='utf-8') as f:
        agg = json.load(f)
    return ab_from(a, w, agg)


# ------------------------------------------------------------------------------------------------ Wayformer
def reduced_load(data):
    """reduced.py load(), same format: 8-byte big-endian header length, JSON header, then array blocks."""
    size = struct.unpack('>Q', data[:8])[0]
    pos = [8 + size]
    need(pos[0] <= len(data), 'header')

    def dec(x):
        if type(x) != list:
            return x
        if x[0] == 'a':
            _, dt, shape = x
            dtype = np.dtype(dt)
            k = math.prod(shape)
            end = pos[0] + dtype.itemsize * k
            need(end <= len(data), 'block')
            a = np.frombuffer(data, dtype=dtype, count=k, offset=pos[0]).reshape(shape).copy()
            pos[0] = end
            return a
        tag, items = x
        if tag == 'map':
            return {dec(k): dec(v) for k, v in items}
        need(tag in ('t', 'l'), 'tag')
        return (list if tag == 'l' else tuple)(map(dec, items))
    z = dec(json.loads(data[8:8 + size]))
    need(pos[0] == len(data), 'trailing bytes')
    return z


def wf_from(z):
    s, draw, prelog, zv, loss, pair, stats, mu, receipt, rows, arms, b7 = z
    gate = zv['gate']['pass']
    need(type(gate) is bool and (rows is not None) == gate, 'gate')
    if not gate:
        rec = Rec(0)
        rec.gate = False
        return rec
    n = len(b7)
    need(n == len(rows) and arms.shape == (n, 18), 'WF shape')
    rec = Rec(n)
    rec.gate = True
    L = np.array([int(x[1]) for x in b7])
    need(all(len(r[1]) == int(x[1]) for r, x in zip(rows, b7)), 'L against outs')
    rec.repl = L >= 1
    rec.menu = np.array([len(r[2]) for r in rows], dtype=np.int64)
    rec.H = np.array([float(x[3]) for x in b7])
    col = {k: arms[:, i].astype(np.float64) for i, k in enumerate(WF_ARMS + WF_PAIRED)}
    rec.inc['F0'] = {k: col[k] for k in THIRTEEN}
    rec.main = dict(B=None, W3=None, W4=col['N6|F0'], N6_S0=None, W2=col['S|F0'] - col['N6|F0'], W1=col['S|F0'],
                    S_S0=None, B_minus_W3=col['Ceval-Ctrain'])
    rec.acted['S'] = (col['S|F0'] != 0.0, 'lower_bound', None)
    rec.acted['N6'] = (col['N6|F0'] != 0.0, 'lower_bound', None)
    rec.finite = {'S': None, 'N6': None}
    return rec


def wf_seed(root, seed):
    p = os.path.join(root, 'WF-MAIN-CL1313-%s-a01' % seed[-2:], 'private', 'REDUCED.bin')
    with open(p, 'rb') as f:
        return wf_from(reduced_load(f.read()))


# ------------------------------------------------------------------------------------------------ groups
def mean(x, m=None):
    v = x if m is None else x[m]
    return math.fsum(v.tolist()) / len(v) if len(v) else None


def g1(rec):
    out = []
    nr = ~rec.repl
    for view, arms in rec.inc.items():
        for k in THIRTEEN:
            out.append(('G1', view, k, int(np.sum(nr & (arms[k] != 0.0)))))
    for k, v in rec.inc_stored.items():
        out.append(('G1', 'stored_increment', k, int(np.sum(nr & (v != 0.0)))))
    out.append(('G1', 'H', 'H', int(np.sum(nr & (rec.H != 0.0)))))
    return out


def g2_rows(rec):
    view = 'F0-29' if 'F0-29' in rec.inc else 'F0'
    rows = [(k, rec.main.get(k)) for k in MAIN]
    rows += [(k + ' minus C_eval', rec.inc[view][k]) for k in ELEVEN]
    rows.append(('H', rec.H))
    return rows


def g3(rec):
    out = []
    n, r = rec.n, int(rec.repl.sum())
    for arm in ('S', 'N6'):
        a, kind, agg = rec.acted[arm]
        k = agg if a is None else int(a.sum())
        fin = rec.finite.get(arm)
        nf = None if fin is None else int(fin.sum())
        bad_repl = None if a is None else int(np.sum(a & ~rec.repl))
        bad_fin = None if (a is None or fin is None) else int(np.sum(a & ~fin))
        out.append(dict(arm=arm, kind=kind, acted=k, all=k / n, repl=k / r if r else None,
                        finite=None if not nf else k / nf, n=n, nrepl=r, nfinite=nf,
                        acted_outside_repl=bad_repl, acted_outside_finite=bad_fin))
    return out


def g1_count(rec, view, arm):
    return [t for t in g1(rec) if t[1] == view and t[2] == arm][0][3]


def mutant1(rec):
    """Through g1 itself: one non-replaceable window's S increment set to 1.0 in memory, then restored."""
    i = np.flatnonzero(~rec.repl)
    if not len(i):
        return 'NO_NONREPLACEABLE_WINDOW'
    view = next(iter(rec.inc))
    x = rec.inc[view]['S|F0']
    if x[i[0]] != 0.0:
        return 'WINDOW_ALREADY_NONZERO'
    before = g1_count(rec, view, 'S|F0')
    x[i[0]] = 1.0
    try:
        after = g1_count(rec, view, 'S|F0')
    finally:
        x[i[0]] = 0.0
    return 'DETECTED' if after == before + 1 else 'MISSED'


def mutant2(rec):
    """Through g3 itself: the S rate over all windows against replaceable windows."""
    q = g3(rec)[0]
    if not (q['acted'] and q['nrepl'] < q['n']):
        return 'NOT_APPLICABLE'
    return 'DIFF' if q['all'] != q['repl'] else 'SAME'


def summarize(cell, recs):
    lines = []
    passing = [s for s in SEEDS if recs[s].gate]
    for s in SEEDS:
        rec = recs[s]
        lines.append('CELL %s SEED %s GATE %s N %d REPL %s' % (cell, s, fmt(rec.gate), rec.n,
                                                             'NA' if rec.repl is None else int(rec.repl.sum())))
        if not rec.gate:
            continue
        m, mr = rec.menu, rec.menu[rec.repl]
        lines.append('MENU %s %s all median %s max %d repl median %s max %d' % (
            cell, s, fmt(float(np.median(m))), int(m.max()), fmt(float(np.median(mr))), int(mr.max())))
        for t in g1(rec):
            lines.append('%s %s %s %s %s %d' % (t[0], cell, s, t[1], t[2], t[3]))
        for name, x in g2_rows(rec):
            if x is None:
                lines.append('G2 %s %s %s all NA repl NA' % (cell, s, name))
            else:
                lines.append('G2 %s %s %s all %s repl %s' % (cell, s, name, fmt(mean(x)), fmt(mean(x, rec.repl))))
        for q in g3(rec):
            lines.append('G3 %s %s %s kind %s acted %s all %s repl %s finite %s n %d nrepl %d nfinite %s '
                         'acted_outside_repl %s acted_outside_finite %s' % (
                             cell, s, q['arm'], q['kind'], fmt(q['acted']), fmt(q['all']), fmt(q['repl']),
                             fmt(q['finite']), q['n'], q['nrepl'], fmt(q['nfinite']), fmt(q['acted_outside_repl']),
                             fmt(q['acted_outside_finite'])))
    lines.append('PASSING %s %s' % (cell, ' '.join(passing) if passing else 'none'))
    if len(passing) >= 2:
        same = all(np.array_equal(recs[passing[0]].repl, recs[s].repl) for s in passing)
        lines.append('JOINT_SUPPORT %s same_replaceable_set %s' % (cell, fmt(same)))
        names = [nm for nm, _ in g2_rows(recs[passing[0]])]
        for j, name in enumerate(names):
            xs = [g2_rows(recs[s])[j][1] for s in passing]
            if any(x is None for x in xs):
                lines.append('G2 %s joint %s all NA repl NA' % (cell, name))
                continue
            a = sum(mean(x) for x in xs) / len(xs)
            b = sum(mean(x, recs[s].repl) for x, s in zip(xs, passing)) / len(xs)
            lines.append('G2 %s joint %s all %s repl %s' % (cell, name, fmt(a), fmt(b)))
        for i, arm in enumerate(('S', 'N6')):
            qs = [g3(recs[s])[i] for s in passing]
            avg = lambda key: None if any(q[key] is None for q in qs) else sum(q[key] for q in qs) / len(qs)
            lines.append('G3 %s joint %s kind %s all %s repl %s finite %s' % (
                cell, arm, qs[0]['kind'], fmt(avg('all')), fmt(avg('repl')), fmt(avg('finite'))))
    first = recs[passing[0]] if passing else None
    m1 = 'NO_PASSING_SEED' if first is None else mutant1(first)
    m2 = 'NO_PASSING_SEED' if first is None else mutant2(first)
    return lines, m1, m2


# ------------------------------------------------------------------------------------------------ self-test
def _dump(value):
    blocks = []

    def enc(x):
        if x is None or type(x) in (bool, int, str, float):
            return x
        if type(x) is dict:
            return ['map', [[enc(k), enc(v)] for k, v in x.items()]]
        if type(x) in (tuple, list):
            return ['t' if type(x) == tuple else 'l', [enc(y) for y in x]]
        blocks.append(x.tobytes(order='C'))
        return ['a', x.dtype.str, list(x.shape)]
    b = json.dumps(enc(value), separators=(',', ':')).encode()
    return b''.join([struct.pack('>Q', len(b)), b] + blocks)


def t1_fixture(n6_flags=True):
    rows = []
    for idx, (l, n) in enumerate(((2, 2), (0, 1), (1, 2), (0, 2))):
        acts = [['S0', -1, -1]] + [['D', i, -1] for i in range(1, n + 1)] + \
               [['R', i, j] for i in range(1, n + 1) for j in range(l)] + [['O', i, -1] for i in range(1, n + 1)]
        ade = [10.0] + [11.0] * n + [10.0 - 0.5 * (j + 1) for j in range(n * l)] + [12.0] * n
        repl = l >= 1
        view = {}
        for v in VIEWS:
            c = 1.0 + idx
            n6 = c + (0.25 if repl else 0.0)
            s = c + (0.5 if (repl and idx == 0) else 0.0)
            f = dict(C_eval=c, N6=n6, S=s, W4=n6 - c, W2=s - n6, W1=s - c, W3=0.75 if v == VIEWS[0] else None,
                     S_action=['R', 1, 0] if (repl and idx == 0) else None, S_abstain=not (repl and idx == 0),
                     other_totals={k: c + (0.125 if repl else 0.0) for k in ELEVEN})
            if v == VIEWS[0] and n6_flags:
                f.update(N6_abstain=not repl, S_eligible=repl, N6_projection=0.5 if repl else None)
            view[v] = f
        rows.append(json.dumps(dict(id='w%d' % idx, slots=list(range(n + 1)), outside=list(range(l)), actions=acts,
                                    action_ade=ade, **view)))
    return rows


def ab_fixture():
    nm = lambda a: a.replace('|', '_')
    cols = ['scenario_id', 'compact_ordinal', 'fold', 'replaceable', 'S0_ADE_mm', 'C_train_minus_S0_mm',
            'C_eval_minus_S0_mm'] + sum([['%s_total_mm' % nm(a), '%s_increment_mm' % nm(a)] for a in THIRTEEN], []) + \
           ['S_F0_action_row']
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(cols)
    wq = io.StringIO()
    w2 = csv.writer(wq, lineterminator='\n')
    w2.writerow(['window_id', 'L_w', 'n_occ', 'H_top1', 'S0_top1', 'S0_pw', 'S0_min'])
    for i, L in enumerate((3, 0, 1)):
        c = 2.0
        r = ['x%d' % i, i, 0, int(L >= 1), 5.0, 1.0, c]
        for a in THIRTEEN:
            inc = 0.5 if (L >= 1 and a == 'S|F0' and i == 0) else 0.0
            r += [c + inc, inc]
        r.append(4 if (L >= 1 and i == 0) else -1)
        w.writerow(r)
        w2.writerow(['x%d' % i, L, 2, 1.5 if L else 0.0, 5.0, 5.0, 5.0])
    agg = {'n': 3, 'gate': {'pass': True}, 'arms': {'replaceable': 2, 'acted_counts': {'N6|F0': 1}}}
    return buf.getvalue(), wq.getvalue(), agg


def wf_fixture():
    arms = np.zeros((3, 18))
    arms[0, WF_ARMS.index('S|F0')] = 0.5
    arms[2, WF_ARMS.index('N6|F0')] = 0.25
    rows_w = [((0, 1), ['a', 'b'], np.ones(1 + 1 + 62), np.ones(64), np.ones(64), np.zeros(64, 'u1')),
              ((0, 1), [], np.ones(2), np.ones(2), np.ones(2), np.zeros(2, 'u1')),
              ((0, 1), ['c'], np.ones(33), np.ones(33), np.ones(33), np.zeros(33, 'u1'))]
    b7 = [('x0', 2, 9.0, 1.0, 0.0, None), ('x1', 0, 9.0, 0.0, 0.0, None), ('x2', 1, 9.0, 0.5, 0.0, None)]
    z = (1, 2, 3, {'gate': {'pass': True}}, None, None, None, None, None, rows_w, arms, b7)
    return _dump(z)


def selftest():
    res = []
    # T1: two replaceable windows (0, 2), two not (1, 3); H = 10 - min(R)
    rec = t1_rows(t1_fixture())
    rec.gate = True
    res.append(('T1 replaceable', rec.repl.tolist() == [True, False, True, False]))
    res.append(('T1 H', rec.H.tolist() == [2.0, 0.0, 1.0, 0.0]))
    res.append(('T1 menu', rec.menu.tolist() == [1 + 2 + 4, 1 + 1, 1 + 2 + 2, 1 + 2]))
    res.append(('T1 G1 clean', all(t[3] == 0 for t in g1(rec))))
    rows = dict(g2_rows(rec))
    res.append(('T1 G2 W4', mean(rows['W4']) == 0.125 and mean(rows['W4'], rec.repl) == 0.25))
    q = g3(rec)
    res.append(('T1 G3 S', q[0]['acted'] == 1 and q[0]['all'] == 0.25 and q[0]['repl'] == 0.5))
    res.append(('T1 G3 N6 finite', q[1]['kind'] == 'exact' and q[1]['nfinite'] == 2 and q[1]['finite'] == 1.0))
    res.append(('MUTANT1', mutant1(rec) == 'DETECTED'))
    res.append(('MUTANT2', mutant2(rec) == 'DIFF'))
    bad = t1_rows(t1_fixture())
    bad.inc[VIEWS[0]]['M1'][1] = 1e-12
    res.append(('G1 must fail', [t for t in g1(bad) if t[1] == VIEWS[0] and t[2] == 'M1'][0][3] == 1))
    dt = t1_rows(t1_fixture(n6_flags=False))
    res.append(('T1 without flags', dt.acted['N6'][1] == 'lower_bound' and dt.finite['N6'] is None))
    # AutoBot
    ab = ab_from(*ab_fixture())
    res.append(('AB menu', ab.menu.tolist() == [1 + 2 + 42, 3, 1 + 2 + 14]))
    res.append(('AB G1 clean', all(t[3] == 0 for t in g1(ab))))
    qa = g3(ab)
    res.append(('AB G3', qa[0]['acted'] == 1 and qa[1]['kind'] == 'aggregate' and qa[1]['acted'] == 1
                and qa[1]['repl'] == 0.5))
    res.append(('AB W1', mean(ab.main['W1']) == 0.5 / 3))
    # Wayformer, through the binary format
    wf = wf_from(reduced_load(wf_fixture()))
    res.append(('WF repl', wf.repl.tolist() == [True, False, True] and wf.menu.tolist() == [64, 2, 33]))
    res.append(('WF G3', g3(wf)[0]['acted'] == 1 and g3(wf)[1]['kind'] == 'lower_bound'))
    res.append(('WF H', mean(wf.H, wf.repl) == 0.75))
    return res


ALLOWED = {'actions.jsonl', 'seed.json', 'ARM_GAINS.csv', 'window_quantities.csv', 'SEED_AGGREGATES.json',
           'REDUCED.bin'}
OPENED = []


def audit(event, args):
    if event == 'open' and args and isinstance(args[0], (str, bytes, os.PathLike)):
        p = os.fsdecode(args[0])
        if not p.startswith((sys.prefix, sys.base_prefix)) and not p.endswith(('.py', '.pyc', '.so')):
            OPENED.append(p)


def open_check(dt_out):
    bad = sorted({os.path.basename(p) for p in OPENED if os.path.basename(p) not in ALLOWED and p != dt_out})
    print('OPEN_CHECK %s opened %d distinct %d%s' % ('PASS' if not bad else 'FAIL', len(OPENED), len(set(OPENED)),
                                                     '' if not bad else ' other ' + ' '.join(bad)))
    return not bad


def main(argv):
    sys.addaudithook(audit)
    res = selftest()
    ok = all(v for _, v in res)
    print('SELFTEST %s %d/%d' % ('PASS' if ok else 'FAIL', sum(v for _, v in res), len(res)))
    if not ok:
        for name, v in res:
            if not v:
                print('SELFTEST_FAILED ' + name)
        return 2
    if argv[:1] == ['selftest']:
        return 0
    need(len(argv) == 6 and argv[0] == 'run', 'usage')
    ndp, dt, ab, wf, dt_out = argv[1:]
    for cell, root, reader in (('NDP', ndp, t1_seed), ('AB', ab, ab_seed), ('WF', wf, wf_seed)):
        recs = {s: reader(root, s) for s in SEEDS}
        lines, m1, m2 = summarize(cell, recs)
        for x in lines:
            print(x)
        print('MUTANT1 %s %s' % (cell, m1))
        print('MUTANT2 %s %s' % (cell, m2))
        sys.stdout.flush()
    recs = {s: t1_seed(dt, s) for s in SEEDS}
    lines, m1, m2 = summarize('DT', recs)
    body = json.dumps({'model': 'DenseTNT', 'seeds': {s: {'gate': recs[s].gate} for s in SEEDS},
                       'lines': lines, 'mutant1': m1, 'mutant2': m2}, ensure_ascii=True, indent=0).encode('ascii')
    fd = os.open(dt_out, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, 'wb') as f:
        f.write(body)
        f.flush()
        os.fsync(f.fileno())
    print('DT_FILE %s bytes %d' % (hashlib.sha256(body).hexdigest(), len(body)))
    print('MUTANT1 DT %s' % m1)
    ok = open_check(dt_out)
    print('END')
    return 0 if ok else 4


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except Stop as e:
        print('STOP %s' % e)
        sys.exit(3)
PYEOF
echo "RC $?"
stat -c 'DT_STAT %a %U %s' "$W/densetnt/t2.json"
stat -c 'DIR_STAT %a %U' "$W" "$W/densetnt"
date '+DATE %F %T %z'
