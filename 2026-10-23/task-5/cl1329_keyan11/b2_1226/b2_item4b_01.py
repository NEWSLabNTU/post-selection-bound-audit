"""Batch 2 item 4, part B (research 11, 2026-12-26), program b01.  Post-hoc description, not registered results.

Built on b2_item4_03.py (890ca0de..., part A, run #12663 rc 0; kept): everything of part A is recomputed unchanged and
printed again (a reproduction check against #12664), and part B is added under the coordinator's order of 11:59 (note
c3340fe4... sections 2 and 5):
  - speed: NDPNet and DenseTNT take the stored field 'speed' of the fit's own input k31_a.jsonl (digest bound by both
    first reads: 74e26624...); AutoBot takes the column the deployed fit hands to its window table, ALL_NAMES[4] of the
    deployed features module, from the history table bound in its first-read configuration (2decaf62...); only
    scenario_id and that column are kept.  Wayformer: no first-read item depends on the speed without truth (condition
    4 of question 2), so no Wayformer speed is read and no Wayformer layer row is made;
  - the ten registered layers: per outer fold a, cut points = cl243_core.decile_cuts of the speeds of the replaceable
    windows outside fold a, layer = cl243_core.stratum_p10 (search right); the modules are imported from each cell's
    own deployed tree, as its fit does (cl298_core.py line 168 calls build_prior(..., elig[K], 'P10') with
    elig[{a}] = replaceable and fold != a);
  - checks: NDPNet and DenseTNT P3 tier counts (cl240_core.speed_tier of the speeds) against the stored first-read
    profiles top1_10_p0/p1/p2 n (DenseTNT: a mismatch stops, nothing printed); AutoBot: the record holds no window
    count per layer ('not checked'; the stored N6_layers_per_exclusion_set is printed); layers recombine to the whole
    by window counts (a dropped layer must fail);
  - per layer and cell: windows, native error mean, calibration gain, increments over calibration of C(F0), CG(F0),
    N6, M1, S, and S minus CG(F0), paired A95 on the registered draw table;
  - S and S_donor menus: action counts of the window's own menu and of its donor's menu (donor = cl259_core.first_donor
    with the fit's arguments: P3 tier, day = row index, 1 + |v0|, record order; T1 cells);
  - table G: combination minus S, combination minus the correction, and (AutoBot) the two combinations' difference;
  - table H: S action rate per tercile; AutoBot other replaceable windows against each tercile, window by window;
  - AutoBot store npz member names.
DenseTNT numbers go only to the restricted file, as before.

Part A docstring follows.

Batch 2 item 4, part A (research 11, 2026-12-26): records-only items of the supplement note (470048...) section 3
and the second note (3c907ee3...) section 3.  Post-hoc description, not registered results.

Version 03, supersedes b2_item4_02.py (cb578362..., kept; its run #12658 stopped with rc 1 at the first simultaneous
band: the per-window differences S minus each arm, M1 minus N6 and DenseTNT C/CG minus H were put into the draw table
but not into the point table, so the point read None).  Change: those differences are stored in the point table too,
and before any output every column of the draw table is checked to have its point (a missing one stops).

Version 02, superseded b2_item4_01.py (28f19751..., kept; its run #12636 stopped with rc 1 at the DenseTNT rows, which
carry no N6_abstain key: key-name run #12653, readback #12657).  Changes, nothing else:
  - T1 rows without N6_abstain (all rows of a cell, never mixed): N6 acting = nonzero N6 increment, marked
    nact_kind=increment_nonzero, as for AutoBot and Wayformer; a cell with the key on some rows only stops;
  - AutoBot strongest direct correction per seed and outer fold by the coordinator's rule (note cd49a828... section 3
    item 2, condition 2): candidates C(F0), CG(F0), N1-N6(F0) with their own inner utility; highest stored utility; ties
    by that order; M1 and N6-1se are not candidates and keep their own rows; tie counts printed;
  - Wayformer: the full key-name list of REDUCED.stats is printed (names only).

Reads the stored first-read records of the four WOMD cells, three seeds each, exactly as deep_sec4_01 (e441bec0...)
did: NDPNet and DenseTNT T1 restricted/<seed>/actions.jsonl and seed.json; AutoBot ARM_GAINS, window_quantities,
SEED_AGGREGATES, store npz and ACTION_IDENTITIES; Wayformer REDUCED.bin.  No truth, label, annotation, stream or
ledger file is opened (audit hook); no model is run.  DenseTNT numbers go only to <out>/densetnt/item4_densetnt.txt
(mode 0600); stdout gets its size and SHA-256.

Per window, per seed, then the mean over the gate-passing seeds (window-equal weights, the registered draw table,
paired 95% bands A95 = 2.5%/97.5% draw quantiles; simultaneous bands by deep_02.ding):
  item 1 (second note): gains over native of S, Sdonor, M2 and the ten direct corrections; S minus each of the ten
          (paired A95, simultaneous band over the ten), S minus M2;
  item 2 (second note): S minus Sdonor (the donor-menu action counts need the speed field: part B);
  item 3 (second note): M1 minus N6;
  item 5 (second note): AutoBot chosen parameters per seed and outer fold for S, CG, C, N6, Sdonor; pairs with the
          same ridge strength in S and CG.  Wayformer REDUCED.bin key tree printed (names, types, shapes; no values);
  item 7 (second note): names of per-window fields that hold a score or a fitted correction size (presence only);
  item 8 (second note, restricted): DenseTNT C(F0) and CG(F0) gain over native minus H;
  changed item 3 (supplement): AutoBot, per outer fold the direct correction with the highest stored selection
          utility of that fold, its gain on that fold's windows, paired with S;
  item 2 (supplement): in S-acting windows the chosen pair's raw menu gain, the mean over incoming objects with the
          same outgoing object, the mean over all replacements; 0 elsewhere; mean over replaceable windows;
  item 3 (supplement, part): expected upper bound of a uniformly random m-subset of the replacements, m = 1, 3, 7, 15,
          from each window's positive parts sorted in descending order; one random replacement: mean gain, share of
          positive gains, floored mean (the representative curves and the median-displacement action need the
          streams: part B);
  item 4 (supplement): AutoBot common 3,247 windows and its other replaceable windows; terciles of the replacement
          count in each cell; H, W4, W2, W1;
  item 5 (supplement): share of post-hoc winners and of S-chosen actions whose top-score mode differs from the native
          one; H and S's raw menu gain split into changed and unchanged parts;
  item 6 (supplement): fallback combination, the correction where it acts and S where it does not;
  item 7 (supplement): main table numbers: native error mean, replacement count, extra forward passes, S action rate.
W1 = S increment over calibration, W4 = N6 increment, W2 = W1 - W4 (batch 1: W2 = D_A + O with X = 0 off A).

Properties checked at run time (a violation stops): T1 W1 + B = S and W4 + B = N6 within 1e-3 mm, stored W2 = W1 - W4
within 1e-3 mm; chosen raw gain <= H; random-m weights sum to 1 and m = N gives H; floored single-action mean equals
the m = 1 value; strata recombine to the whole by window counts; menus and replaceable sets equal across seeds.
Selftest covers each computation with a case that must fail.
usage: python -I -B b2_item4b_01.py selftest|run <W> [<out>]"""
import ast
import csv
import hashlib
import importlib.util
import itertools
import json
import math
import os
import sys
import time

import numpy as np

DEEP_SHA = '72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2'
S4_SHA = 'e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0'
SEEDS = ('20261006', '20261007', '20261008')
MODELS = ('NDPNet', 'DenseTNT', 'AutoBot', 'Wayformer')
TEN = ('N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6|F0', 'N6-1se', 'C|F0', 'CG|F0', 'M1')
ALL = ('S|F0', 'Sdonor|F0', 'M2') + TEN
PARAM_ARMS = ('S|F0', 'CG|F0', 'C|F0', 'N6|F0', 'Sdonor|F0')
CAND = ('C|F0', 'CG|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6|F0')
MS = (1, 3, 7, 15)
TOL = 1e-3
TRUTH_WORDS = ('truth', 'converted', 'heldout', 'held_out', 'groundtruth', 'ground_truth', 'label', 'annotation')
D = None
S4 = None
K31 = '/mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl'
K31_SHA = '74e266244df5e42b5fa10d1b4eca13f2cda39b37f23d7682f9bb2ae2a9609855'
AB_HIST = '/mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FEATURES_WOMD_HISTORY.csv'
AB_HIST_SHA = '2decaf62a49f8b8423cf1df393949c3eba86bec21c39a814a0d86eb8a7dff792'
_DEV = '/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298'
MOD_DIRS = {'NDPNet': '/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01' + _DEV,
            'DenseTNT': '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1' + _DEV.replace('/code/tree/', '/code/'),
            'AutoBot': '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/cl298'}
CL243_SHA = '5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8'
CL259_SHA = '1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68'
CL240_SHA = {'NDPNet': 'beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138',
             'DenseTNT': 'beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138',
             'AutoBot': '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40'}
AB_FEATURES = MOD_DIRS['AutoBot'] + '/features.py'
AB_FEATURES_SHA = '3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3'
P3_CELLS = (('P3=static', 0), ('P3=mid', 1), ('P3=high', 2))
SPEED_CELLS = ('NDPNet', 'DenseTNT', 'AutoBot')
LAYER_Q = ('E', 'B', 'inc:C|F0', 'inc:CG|F0', 'inc:N6|F0', 'inc:M1', 'inc:S|F0', 'S-CG|F0')
P3_KEYS = ('top1_10_all', 'top1_10_p0', 'top1_10_p1', 'top1_10_p2')


class Stop(Exception):
    pass


def need(v, msg):
    if not v:
        raise Stop(msg)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def fmt(x):
    if x is None:
        return 'NA'
    if isinstance(x, (bool, np.bool_)):
        return 'yes' if x else 'no'
    if isinstance(x, (int, np.integer)):
        return str(int(x))
    x = float(x)
    return 'NA' if not math.isfinite(x) else repr(x)


def load(W, name, want, alias):
    p = os.path.join(W, name)
    with open(p, 'rb') as f:
        b = f.read()
    need(sha(b) == want, name + ' digest')
    spec = importlib.util.spec_from_file_location(alias, p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[alias] = mod
    spec.loader.exec_module(mod)
    return mod


# ------------------------------------------------------------------------------------------------ window computations
def rand_m(g, m):
    """E[max(0, max over a uniformly random m-subset of g)]: positive parts sorted descending, weights
    C(N-k, m-1)/C(N, m) for k = 1..N-m+1.  Returns (value, weight sum)."""
    p = np.sort(np.maximum(np.asarray(g, dtype=np.float64), 0.0))[::-1]
    N = len(p)
    if N == 0:
        return 0.0, 1.0
    if m >= N:
        return float(p[0]), 1.0
    k = np.arange(1, N - m + 1, dtype=np.float64)            # ratios for k = 1..N-m
    w = (m / N) * np.concatenate(([1.0], np.cumprod((N - k - m + 1) / (N - k))))
    return float(np.dot(p[:N - m + 1], w)), float(w.sum())


def rand_m_rev(g, m):
    """Must-fail variant: ascending sort."""
    p = np.sort(np.maximum(np.asarray(g, dtype=np.float64), 0.0))
    N = len(p)
    if m >= N:
        return float(p[0])
    k = np.arange(1, N - m + 1, dtype=np.float64)
    w = (m / N) * np.concatenate(([1.0], np.cumprod((N - k - m + 1) / (N - k))))
    return float(np.dot(p[:N - m + 1], w))


def window_stats(g, tops, top0, p, same_out):
    """g: raw menu gains of the replacements (e0 - e); tops: their top-score modes (None if not stored); top0: native
    top-score mode; p: S's chosen position in g or -1; same_out: positions with the chosen outgoing object."""
    g = np.asarray(g, dtype=np.float64)
    j = int(np.argmax(g))
    H = max(0.0, float(g[j]))
    o = dict(H=H, nR=len(g))
    o['win_ch'] = None if tops is None or H <= 0 else bool(tops[j] != top0)
    for m in MS:
        v, ws = rand_m(g, m)
        need(abs(ws - 1.0) <= 1e-9, 'random-m weights')
        o['rm%d' % m] = v
    o['r1m'] = float(g.mean())
    o['r1f'] = float((g > 0).mean())
    o['r1fl'] = float(np.maximum(g, 0.0).mean())
    need(abs(o['r1fl'] - o['rm1']) <= 1e-9 * max(1.0, abs(o['r1fl'])), 'floored single action against m = 1')
    need(abs(rand_m(g, len(g))[0] - H) <= 1e-12, 'm = N gives H')
    if p is None:
        o.update(sel=None, sel_ch=None, io_c=None, io_o=None, io_a=None)
    elif p < 0:
        o.update(sel=0.0, sel_ch=None, io_c=0.0, io_o=0.0, io_a=0.0)
    else:
        o.update(sel=float(g[p]), sel_ch=None if tops is None else bool(tops[p] != top0),
                 io_c=float(g[p]), io_o=float(np.mean(g[same_out])), io_a=float(g.mean()))
        need(o['sel'] <= H + 1e-9, 'chosen raw gain above H')
    return o


WKEYS = ('H', 'nR', 'rm1', 'rm3', 'rm7', 'rm15', 'r1m', 'r1f', 'r1fl', 'sel', 'io_c', 'io_o', 'io_a')


class Cell:
    def __init__(self):
        self.ids, self.gate, self.boot = [], None, None
        self.a = {}             # per-window arrays (record order, then canonical order)
        self.flags = {}         # win_ch / sel_ch: arrays with -1 where undefined
        self.notes = []
        self.menu_sig = {}      # window id -> menu signature (for the across-seed check)
        self.extra = {}

    def finish(self, rows, flags):
        n = len(self.ids)
        for k in rows:
            self.a[k] = np.array(rows[k], dtype=np.float64)
            need(len(self.a[k]) == n, 'column length ' + k)
        for k in flags:
            self.flags[k] = np.array(flags[k], dtype=np.int64)

    def align(self, canon):
        pos = {w: i for i, w in enumerate(self.ids)}
        need(set(pos) == set(canon) and len(pos) == len(self.ids), 'window set')
        perm = np.array([pos[w] for w in canon], dtype=np.int64)
        self.ids = list(canon)
        self.a = {k: v[perm] for k, v in self.a.items()}
        self.flags = {k: v[perm] for k, v in self.flags.items()}
        return self


def put_window(rows, flags, o, repl):
    for k in WKEYS:
        v = o.get(k) if repl else 0.0
        rows.setdefault(k, []).append(np.nan if v is None else float(v))
    for k in ('win_ch', 'sel_ch'):
        v = o.get(k) if repl else None
        flags.setdefault(k, []).append(-1 if v is None else int(v))


# ------------------------------------------------------------------------------------------------ readers
def t1_cell(root, seed):
    c = Cell()
    with open(os.path.join(root, 'restricted', seed, 'seed.json'), encoding='utf-8') as f:
        sj = json.load(f)
    need(type(sj['gate']['pass']) is bool, 'T1 gate')
    c.gate, c.boot = sj['gate']['pass'], sj.get('bootstrap', {}).get('sha')
    prof = sj.get('profiles')
    c.extra['p3n'] = None if not isinstance(prof, dict) else {
        k: (int(prof[k]['n']) if isinstance(prof.get(k), dict) and type(prof[k].get('n')) is int else None)
        for k in P3_KEYS}
    del sj, prof
    rows, flags, idx = {}, {}, []
    f0keys = None
    n6seen = set()
    with open(os.path.join(root, 'restricted', seed, 'actions.jsonl'), 'rb') as f:
        for line in f:
            if not line.strip():
                continue
            d = json.loads(line)
            l, n = len(d['outside']), len(d['slots']) - 1
            acts, v, tops = d['actions'], d['action_ade'], d['top1']
            need(len(acts) == len(v) == len(tops) == 1 + n + n * l + n, 'T1 physical order')
            need(acts[0][0] == 'S0' and all(a[0] == 'D' for a in acts[1:1 + n]), 'T1 action kinds')
            rb = acts[1 + n:1 + n + n * l]
            need(all(a[0] == 'R' and a[1] == 1 + q // l and a[2] == q % l for q, a in enumerate(rb)), 'T1 R order')
            need(all(a[0] == 'O' for a in acts[1 + n + n * l:]), 'T1 O block')
            f0 = d['F0-29']
            if f0keys is None:
                f0keys = sorted(f0)
                c.extra['f0keys'] = f0keys
                c.extra['f36keys'] = sorted(d['F0-36-weight6'])
            e0 = float(v[0])
            c.ids.append(d['id'])
            idx.append(int(d['index']))
            B = float(f0['C_eval'])
            G = {'S|F0': float(f0['S']), 'N6|F0': float(f0['N6'])}
            for k in ALL:
                if k not in G:
                    G[k] = float(f0['other_totals'][k])
            W1, W2, W4 = float(f0['W1']), float(f0['W2']), float(f0['W4'])
            has_n6 = 'N6_abstain' in f0
            n6seen.add(has_n6)
            need(len(n6seen) == 1, 'T1 N6_abstain on some rows only')
            need(type(f0['S_abstain']) is bool and (not has_n6 or type(f0['N6_abstain']) is bool), 'T1 flags')
            sact = not f0['S_abstain']
            nact = (not f0['N6_abstain']) if has_n6 else (float(f0['N6']) - B != 0.0)
            for k, x in (('fold', int(d['fold'])), ('repl', float(l >= 1)), ('E', e0), ('B', B), ('W1s', W1),
                         ('W2s', W2), ('W4s', W4), ('sact', float(sact)), ('nact', float(nact)),
                         ('ntot', float(len(acts))), ('extra', float(len(acts) - 1))):
                rows.setdefault(k, []).append(x)
            for k in ALL:
                rows.setdefault('G:' + k, []).append(G[k])
            p = -1
            if l:
                g = e0 - np.array([float(x) for x in v[1 + n:1 + n + n * l]])
                tR = tops[1 + n:1 + n + n * l]
                sa = f0.get('S_action')
                if sact:
                    need(type(sa) is list and len(sa) == 3 and sa[0] == 'R', 'T1 S_action')
                    p = (int(sa[1]) - 1) * l + int(sa[2])
                    need(0 <= p < n * l and list(rb[p]) == list(sa), 'T1 S_action in the menu')
                    i = p // l
                    same = np.arange(i * l, (i + 1) * l)
                else:
                    need(sa is None, 'T1 S_action where S did not act')
                    same = None
                o = window_stats(g, tR, tops[0], p, same)
                c.menu_sig[d['id']] = (tuple(d['slots']), tuple(d['outside']))
            else:
                need(not sact, 'T1 S acted without replacements')
                o = {}
            put_window(rows, flags, o, l >= 1)
    need(all(a < b for a, b in zip(idx, idx[1:])), 'T1 record order')
    c.finish(rows, flags)
    a = c.a
    a['W1'] = a['G:S|F0'] - a['B']
    a['W4'] = a['G:N6|F0'] - a['B']
    a['W2'] = a['W1'] - a['W4']
    for k in ('W1', 'W2', 'W4'):
        dev = float(np.max(np.abs(a[k] - a[k + 's'])))
        c.notes.append('stored_%s_max_abs_diff=%s' % (k, fmt(dev)))
        need(dev <= TOL, 'T1 stored %s against the totals' % k)
    c.extra['sact_kind'] = 'record_flag'
    c.extra['nact_kind'] = 'record_flag' if n6seen == {True} else 'increment_nonzero'
    if n6seen == {False}:
        c.notes.append('N6_abstain_not_in_rows')
    return c


def ab_cell(seed, ident):
    pa, pw, pg, ps = D.ab_files(D.CFG['AB_ROOT'], seed)
    with open(pa, encoding='utf-8', newline='') as f:
        rd = csv.DictReader(f)
        hdr = list(rd.fieldnames)
        recs = list(rd)
    with open(pw, encoding='utf-8', newline='') as f:
        wq = {r['window_id']: r for r in csv.DictReader(f)}
    with open(pg, encoding='utf-8') as f:
        agg = json.load(f)
    need(len(recs) == len(wq) == int(agg['n']), 'AB support')
    c = Cell()
    c.gate = agg['gate']['pass']
    need(type(c.gate) is bool, 'AB gate')
    c.extra['header'] = hdr
    c.extra['per_fold'] = agg['arms']['per_fold']
    c.extra['acted_counts'] = agg['arms']['acted_counts']
    c.extra['n6layers'] = find_key(agg, 'N6_layers_per_exclusion_set', 'SEED_AGGREGATES')
    del agg
    nm = lambda k: k.replace('|', '_')
    with np.load(ps, allow_pickle=False) as z:
        top1_ade = z['top1_ade'].astype(np.float64)
        top1_mode = z['top1_mode'].astype(np.int64)
        offsets = z['offsets'].astype(np.int64)
        wids = json.loads(bytes(z['window_ids_json']).decode('utf-8'))
        c.extra['store_keys'] = sorted(z.files)
    need(len(offsets) == len(wids) + 1 and len(top1_mode) == len(top1_ade), 'AB store shape')
    spos = {w: i for i, w in enumerate(wids)}
    rows, flags = {}, {}
    for r in recs:
        w = r['scenario_id']
        c.ids.append(w)
        x = ident[w]
        acts = x['action_ids']
        o0, o1 = offsets[spos[w]], offsets[spos[w] + 1]
        e, md = top1_ade[o0:o1], top1_mode[o0:o1]
        need(len(e) == len(acts) and acts[0][0] == 0, 'AB store length or S0 first')
        repl = int(r['replaceable']) == 1
        need(repl == (int(wq[w]['L_w']) >= 1), 'AB replaceable')
        B = float(r['C_eval_minus_S0_mm'])
        srow = int(r['S_F0_action_row'])
        R = [j for j, a in enumerate(acts) if a[0] == 2]
        need(bool(R) == repl, 'AB R rows against replaceable')
        for k, v in (('fold', int(r['fold'])), ('repl', float(repl)), ('E', float(e[0])), ('B', B),
                     ('W1', float(r['S_F0_increment_mm'])), ('W4', float(r['N6_F0_increment_mm'])),
                     ('sact', float(srow >= 0)), ('ntot', float(len(acts))), ('extra', float(len(acts) - 1))):
            rows.setdefault(k, []).append(v)
        for k in ALL:
            rows.setdefault('G:' + k, []).append(float(r['%s_total_mm' % nm(k)]))
        if repl:
            g = float(e[0]) - e[R]
            p, same = -1, None
            if srow >= 0:
                need(srow in R, 'AB S row is a replacement')
                p = R.index(srow)
                same = np.array([q for q, j in enumerate(R) if acts[j][1] == acts[srow][1]])
            o = window_stats(g, md[R], int(md[0]), p, same)
            need(abs(o['H'] - float(wq[w]['H_top1'])) <= TOL, 'AB H_top1 against the store')
            c.menu_sig[w] = (len(acts), len(R))    # identities themselves are one file for all seeds (S4.ab_ident)
        else:
            need(srow < 0, 'AB S acted without replacements')
            o = {}
        put_window(rows, flags, o, repl)
    c.finish(rows, flags)
    a = c.a
    a['W2'] = a['W1'] - a['W4']
    for k, tk in (('W1', 'S|F0'), ('W4', 'N6|F0')):
        dev = float(np.max(np.abs(a[k] + a['B'] - a['G:' + tk])))
        c.notes.append('%s_plus_B_vs_total_max_abs_diff=%s' % (k, fmt(dev)))
        need(dev <= TOL, 'AB %s + B against the total' % k)
    a['nact'] = (a['W4'] != 0.0).astype(np.float64)
    c.extra['sact_kind'] = 'record_row'
    c.extra['nact_kind'] = 'increment_nonzero'
    return c


def tree(x, name, depth, out):
    if isinstance(x, dict):
        if len(x) > 40:
            k0 = sorted(x, key=str)[0]
            out.append('%s dict[%d] (more than 40 keys: one sample key followed)' % (name, len(x)))
            if depth > 0:
                tree(x[k0], '%s.<one of %d keys>' % (name, len(x)), depth - 1, out)
            return
        out.append('%s dict[%d]' % (name, len(x)))
        if depth > 0:
            for k in sorted(x, key=str):
                tree(x[k], '%s.%s' % (name, k), depth - 1, out)
    elif isinstance(x, (list, tuple)):
        out.append('%s %s[%d]' % (name, type(x).__name__, len(x)))
        if depth > 0 and len(x) and len(x) <= 12:
            for i, v in enumerate(x):
                tree(v, '%s[%d]' % (name, i), depth - 1, out)
        elif depth > 0 and len(x):
            tree(x[0], '%s[0]' % name, depth - 1, out)
    elif isinstance(x, np.ndarray):
        out.append('%s ndarray%s %s' % (name, list(x.shape), x.dtype))
    else:
        out.append('%s %s' % (name, type(x).__name__))


def wf_cell(seed, keytree):
    z = D.wf_reduced(D.CFG['WF_ROOT'], seed)
    names = ('s', 'draw', 'prelog', 'zv', 'loss', 'pair', 'stats', 'mu', 'receipt', 'rows', 'arms', 'b7')
    need(type(z) in (tuple, list) and len(z) == len(names), 'WF top level')
    if keytree is not None:
        for nm_, x in zip(names, z):
            if nm_ in ('rows', 'b7'):
                tree(x, 'REDUCED.' + nm_, 2, keytree)
            else:
                tree(x, 'REDUCED.' + nm_, 4, keytree)
            if nm_ == 'stats' and isinstance(x, dict):
                keytree.append('REDUCED.stats key names %s' % ','.join(sorted(map(str, x))))
    _, _, _, zv, _, _, _, _, _, wrows, arms, b7 = z
    c = Cell()
    c.gate = zv['gate']['pass']
    need(type(c.gate) is bool and (wrows is not None) == c.gate, 'WF gate')
    n = len(b7)
    need(arms.shape == (n, 18) and len(wrows) == n, 'WF shape')
    col = {k: arms[:, i].astype(np.float64) for i, k in enumerate(D.WF_ARMS + D.WF_PAIRED)}
    main = np.asarray(zv['duals'][0], dtype=np.float64)
    need(main.shape == (n, 8), 'WF duals')
    B = main[:, 0]
    rows, flags = {}, {}
    mode_note = None
    for i, ((slots, outs, J, _pw, _mn, mode), x) in enumerate(zip(wrows, b7)):
        c.ids.append(x[0])
        keys = D.wf_expected(slots, outs)
        J = np.asarray(J, dtype=np.float64)
        need(len(J) == len(keys) and abs(float(J[0]) - float(x[2])) <= 1e-9 * max(1.0, abs(float(x[2]))), 'WF J')
        if mode_note is None:
            mv = np.asarray(mode)
            mode_note = 'mode_type=%s mode_shape=%s mode_dtype=%s len_J=%d' % (type(mode).__name__, list(mv.shape),
                                                                                mv.dtype, len(J))
        R = [j for j, k in enumerate(keys) if k[0] == 'R']
        repl = int(x[1]) >= 1
        need(bool(R) == repl, 'WF R against L')
        for k, v in (('fold', S4.fold_of(x[0])), ('repl', float(repl)), ('E', float(J[0])), ('B', float(B[i])),
                     ('ntot', float(len(J))), ('extra', float(len(J) - 1))):
            rows.setdefault(k, []).append(v)
        if repl:
            o = window_stats(float(J[0]) - J[R], None, None, None, None)
            need(abs(o['H'] - float(x[3])) <= TOL, 'WF H against b7')
            c.menu_sig[x[0]] = (tuple(slots), tuple(outs))
        else:
            o = {}
        put_window(rows, flags, o, repl)
    c.finish(rows, flags)
    a = c.a
    for k in ALL:
        a['G:' + k] = col[k] + B
    a['W1'], a['W4'] = col['S|F0'], col['N6|F0']
    a['W2'] = a['W1'] - a['W4']
    a['sact'] = (a['W1'] != 0.0).astype(np.float64)
    a['nact'] = (a['W4'] != 0.0).astype(np.float64)
    c.extra['sact_kind'] = c.extra['nact_kind'] = 'increment_nonzero'
    c.extra['zv_keys'] = sorted(map(str, zv))
    c.notes.append(mode_note)
    return c


# ------------------------------------------------------------------------------------------------ selection (AutoBot)
def utilities(per_fold):
    """arm -> {outer fold: stored utility at the chosen parameter}; arms without one -> None."""
    out = {}
    for arm in TEN:
        ent = per_fold.get(arm)
        if ent is None:
            out[arm] = None
            continue
        need(type(ent) is list and len(ent) == 5, 'AB per_fold entries ' + arm)
        u = {}
        for e in ent:
            ch = e['chosen']
            v = ch.get('U', ch.get('inner_U'))
            u[int(e['outer_fold'])] = None if v is None else float(v)
        need(set(u) == set(range(5)), 'AB per_fold outer folds ' + arm)
        out[arm] = None if any(v is None for v in u.values()) else u
    return out


def pick_by_util(util, f):
    """Coordinator's rule (note cd49a828... section 3 item 2, condition 2): among C(F0), CG(F0), N1-N6(F0) with a stored
    inner utility, the highest one of outer fold f; ties go to the earlier arm in that order."""
    arms = [a for a in CAND if util.get(a) is not None]
    need(arms, 'no candidate arm with a stored utility')
    vals = [util[a][f] for a in arms]
    return arms[int(np.argmax(vals))]


def ties_at(util, f):
    arms = [a for a in CAND if util.get(a) is not None]
    vals = [util[a][f] for a in arms]
    return sum(1 for v in vals if v == max(vals))


def pick_by_util_ten_order(util, f):
    """Must-fail variant: version 01's rule (all arms of TEN with a utility, ties by TEN order)."""
    arms = [a for a in TEN if util.get(a) is not None]
    vals = [util[a][f] for a in arms]
    return arms[int(np.argmax(vals))]


def pick_by_all_gains(G, fold, f):
    """Must-fail variant: the mean outer-fold gain over all five folds (it uses fold f)."""
    return TEN[int(np.argmax([G[a].mean() for a in TEN]))]


# ------------------------------------------------------------------------------------------------ part B: speed
def find_key(x, key, path):
    """First occurrence of a dict key anywhere in a JSON tree: (path, value) or None."""
    if isinstance(x, dict):
        if key in x:
            return (path + '.' + key, x[key])
        for k in sorted(x, key=str):
            r = find_key(x[k], key, path + '.' + str(k))
            if r is not None:
                return r
    elif isinstance(x, list):
        for i, v in enumerate(x[:50]):
            r = find_key(v, key, '%s[%d]' % (path, i))
            if r is not None:
                return r
    return None


def file_digest(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def read_k31(path, want):
    """id -> (speed, fold) from the T1 fits' input; the digest is checked before and after."""
    d0 = file_digest(path)
    need(d0 == want, 'k31_a digest before reading')
    out = {}
    with open(path, 'rb') as f:
        for line in f:
            if not line.strip():
                continue
            x = json.loads(line)
            v = x['speed']
            need(isinstance(v, (int, float)) and math.isfinite(v) and v >= 0, 'k31_a speed field')
            need(x['id'] not in out, 'k31_a duplicate id')
            out[x['id']] = (float(v), int(x['fold']))
            del x
    need(file_digest(path) == d0, 'k31_a digest after reading')
    return out


def read_ab_hist(path, want, col):
    """scenario_id -> speed column of the AutoBot history table; other columns are split but not kept."""
    d0 = file_digest(path)
    need(d0 == want, 'AutoBot history digest before reading')
    out = {}
    with open(path, encoding='utf-8', newline='') as f:
        rd = csv.reader(f)
        hdr = next(rd)
        need(hdr.count('scenario_id') == 1 and hdr.count(col) == 1, 'AutoBot history header')
        i, j = hdr.index('scenario_id'), hdr.index(col)
        for r in rd:
            need(r[i] not in out, 'AutoBot history duplicate scenario_id')
            out[r[i]] = float(r[j])
    need(file_digest(path) == d0, 'AutoBot history digest after reading')
    return out, i, j


def import_cell(model, names):
    """Import the named modules from the cell's own deployed tree, as its fit does (that directory first on sys.path),
    without reusing a module of another cell.  Returns {name: module} and {name: (file, sha256)}."""
    d = MOD_DIRS[model]
    dirs = tuple(os.path.abspath(x) + os.sep for x in MOD_DIRS.values())

    def from_trees(k):
        f = getattr(sys.modules.get(k), '__file__', None)
        return k in names or (isinstance(f, str) and os.path.abspath(f).startswith(dirs))
    saved = {k: sys.modules.pop(k) for k in list(sys.modules) if from_trees(k)}
    sys.path.insert(0, d)
    try:
        mods = {}
        for k in names:
            try:
                mods[k] = importlib.import_module(k)
            except ImportError as e:
                raise Stop('import %s of %s: %s' % (k, model, e))
        files = {}
        for k, m in mods.items():
            fp = os.path.abspath(m.__file__)
            need(os.path.dirname(fp) == os.path.abspath(d), 'module %s of %s from its own tree' % (k, model))
            with open(fp, 'rb') as f:
                files[k] = (fp, sha(f.read()))
    finally:
        sys.path.remove(d)
        for k in list(sys.modules):
            if from_trees(k):
                sys.modules.pop(k)
        sys.modules.update(saved)
    return mods, files


def static_names(path, want, name='ALL_NAMES', upto=5):
    """The first `upto` entries of a module-level tuple of string literals, read from the source text without running
    it (the deployed features module imports other packages).  Starred names are expanded from module-level literal
    tuples; anything else before entry `upto` stops.  Returns (entries, line of the assignment)."""
    with open(path, 'rb') as f:
        src = f.read()
    need(sha(src) == want, 'features.py digest')
    tree = ast.parse(src, filename=path)
    lits, target = {}, None
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            nm = node.targets[0].id
            if nm == name:
                target = node
                break
            if isinstance(node.value, ast.Tuple) and all(isinstance(e, ast.Constant) and isinstance(e.value, str)
                                                         for e in node.value.elts):
                lits[nm] = [e.value for e in node.value.elts]
    need(target is not None and isinstance(target.value, ast.Tuple), name + ' assignment')
    out = []
    for e in target.value.elts:
        if len(out) >= upto:
            break
        if isinstance(e, ast.Constant) and isinstance(e.value, str):
            out.append(e.value)
        elif isinstance(e, ast.Starred) and isinstance(e.value, ast.Name) and e.value.id in lits:
            out.extend(lits[e.value.id])
        else:
            raise Stop('%s entry before %d is not a literal' % (name, upto))
    need(len(out) >= upto, name + ' too short')
    return out[:upto], target.lineno


def ab_profile_p3(path):
    """Stored window counts of the AutoBot profile table: side -> {tier: n} for predictor top1, time t10, stat n,
    cells P3=static/mid/high.  Only the rows with stat n are kept."""
    out = {}
    with open(path, encoding='utf-8', newline='') as f:
        rd = csv.DictReader(f)
        need(rd.fieldnames == ['side', 'predictor', 'cell', 'time', 'stat', 'value', 'suppressed_small_cell'],
             'profile columns')
        cells = dict(P3_CELLS)
        for r in rd:
            if r['predictor'] == 'top1' and r['time'] == 't10' and r['stat'] == 'n' and r['cell'] in cells:
                d = out.setdefault(r['side'], {})
                need(cells[r['cell']] not in d, 'profile duplicate row')
                v = float(r['value'])
                need(v == int(v), 'profile n integer')
                d[cells[r['cell']]] = int(v)
    return out


def speed_layers(P243, v0, fold, repl):
    """Per outer fold a: cuts from the replaceable windows outside fold a; layer of each window of fold a."""
    lay = np.full(len(v0), -1, dtype=np.int64)
    cuts = {}
    for a in range(5):
        el = repl & (fold != a)
        cuts[a] = np.asarray(P243.decile_cuts(v0[el]), dtype=np.float64)
        need(cuts[a].shape == (9,), 'nine cut points')
        w = fold == a
        lay[w] = P243.stratum_p10(v0[w], cuts[a])
    need((lay >= 0).all() and (lay <= 9).all(), 'layer range')
    return cuts, lay


def speed_layers_all_windows(P243, v0, fold, repl):
    """Must-fail variant: cuts from all replaceable windows, the outer fold included."""
    c = np.asarray(P243.decile_cuts(v0[repl]), dtype=np.float64)
    return P243.stratum_p10(v0, c)


# ------------------------------------------------------------------------------------------------ strata
def terciles(x, U):
    c1, c2 = np.quantile(x[U], [1.0 / 3.0, 2.0 / 3.0])
    lay = (x > c1).astype(np.int64) + (x > c2).astype(np.int64)
    return (float(c1), float(c2)), lay


def recombine(vals, masks):
    """Window-count-weighted mean of stratum means."""
    tot = sum(int(m.sum()) for m in masks)
    return sum(float(vals[m].mean()) * int(m.sum()) for m in masks if m.any()) / tot


# ------------------------------------------------------------------------------------------------ selftest
def selftest():
    res = []
    rng = np.random.default_rng(7)
    ok = True
    for N in (1, 2, 5, 8):
        g = rng.normal(0, 3, N)
        for m in (1, 2, 3, 7):
            mm = min(m, N)
            brute = np.mean([max(0.0, max(g[list(s)])) for s in itertools.combinations(range(N), mm)])
            ok &= abs(rand_m(g, m)[0] - brute) <= 1e-9 and abs(rand_m(g, m)[1] - 1.0) <= 1e-9
    res.append(('random m-subset against enumeration', ok, ''))
    g = np.array([5.0, 1.0, 3.0, -2.0])
    res.append(('m = N gives H', rand_m(g, 4)[0] == 5.0, ''))
    res.append(('reversed sort detected (must fail)', abs(rand_m_rev(g, 2) - rand_m(g, 2)[0]) > 1e-6, ''))
    o = window_stats(g, [0, 1, 0, 2], 0, 2, np.array([2, 3]))
    ok = (o['H'] == 5.0 and o['win_ch'] is False and o['sel'] == 3.0 and o['sel_ch'] is False and o['io_c'] == 3.0
          and o['io_o'] == 0.5 and o['io_a'] == 1.75 and o['r1f'] == 0.75 and o['r1fl'] == 2.25)
    res.append(('window stats: winner, choice, same-out mean, all mean, single action', ok, ''))
    o2 = window_stats(g, [2, 1, 0, 2], 0, 1, np.array([0, 1]))
    res.append(('mode change flags', o2['win_ch'] is True and o2['sel_ch'] is True and o2['io_o'] == 3.0, ''))
    o3 = window_stats(g, None, None, -1, None)
    res.append(('not acting counts zero', o3['sel'] == 0.0 and o3['io_a'] == 0.0 and o3['win_ch'] is None, ''))
    try:
        window_stats(np.array([1.0, 2.0]), None, None, 5, np.array([0]))
        res.append(('chosen outside the menu refused', False, ''))
    except (Stop, IndexError):
        res.append(('chosen outside the menu refused', True, ''))
    util = {a: {f: float(i == 2) + 0.01 * f for f in range(5)} for i, a in enumerate(TEN)}
    util['M1'] = None
    fold = np.repeat(np.arange(5), 4)
    G = {a: rng.normal(0, 1, 20) for a in TEN}
    before = [pick_by_util(util, f) for f in range(5)]
    flips = 0
    for f in range(5):
        for a in TEN:
            G2 = {k: v.copy() for k, v in G.items()}
            G2[a][fold == f] += 1000.0
            flips += int(pick_by_util(util, f) != before[f])
    res.append(('utility pick unchanged when the evaluated fold gains change', flips == 0 and before[0] == TEN[2], ''))
    ut = {a: {f: 1.0 for f in range(5)} for a in TEN}
    ut['N6-1se'] = {f: 9.0 for f in range(5)}
    ut['M1'] = None
    res.append(('condition 2: tie goes to C(F0), N6-1se never picked, tie count 8',
                pick_by_util(ut, 0) == 'C|F0' and ties_at(ut, 0) == 8, ''))
    ut2 = {a: {f: 1.0 for f in range(5)} for a in TEN}
    ut2['M1'] = None
    res.append(('version 01 order picks N1 on the same tie (must fail)', pick_by_util_ten_order(ut2, 0) != pick_by_util(ut2, 0), ''))
    a0 = pick_by_all_gains(G, fold, 0)
    other = [a for a in TEN if a != a0][0]
    G2 = {k: v.copy() for k, v in G.items()}
    G2[other][fold == 0] += 1000.0
    res.append(('all-fold gain pick moves with the evaluated fold (must fail)',
                pick_by_all_gains(G2, fold, 0) == other != a0, ''))
    x = np.array([1, 1, 1, 2, 2, 3, 5, 8, 9.0])
    U = np.ones(9, dtype=bool)
    _, lay = terciles(x, U)
    v = rng.normal(0, 1, 9)
    masks = [lay == k for k in range(3)]
    res.append(('strata recombine', abs(recombine(v, masks) - v.mean()) <= 1e-12, ''))
    res.append(('one stratum dropped detected (must fail)', abs(recombine(v, masks[:2]) - v.mean()) > 1e-9, ''))

    class Stub:
        decile_cuts = staticmethod(lambda x: np.quantile(np.asarray(x, dtype=np.float64), [k / 10.0 for k in range(1, 10)]))
        stratum_p10 = staticmethod(lambda x, c: np.searchsorted(np.asarray(c), np.asarray(x, dtype=np.float64),
                                                                side='right').astype(np.int64))
    fo = np.repeat(np.arange(5), 40)
    vv = rng.gamma(2.0, 3.0, 200) + 30.0 * (fo == 0)
    rp = np.ones(200, dtype=bool)
    rp[::7] = False
    cuts, lay = speed_layers(Stub, vv, fo, rp)
    c1 = np.quantile(vv[rp & (fo != 1)], [k / 10.0 for k in range(1, 10)])
    ok = np.allclose(cuts[1], c1) and np.array_equal(lay[fo == 1], np.searchsorted(c1, vv[fo == 1], side='right'))
    res.append(('layers: fold a uses cuts of the replaceable windows outside fold a, search right', ok, ''))
    res.append(('cuts with the outer fold included detected (must fail)',
                not np.array_equal(lay, speed_layers_all_windows(Stub, vv, fo, rp)), ''))
    res.append(('value on a cut goes up (search right)', int(Stub.stratum_p10([c1[3]], c1)[0]) == 4, ''))
    vals = rng.normal(0, 1, 200)
    lm = [lay == k for k in range(10)]
    res.append(('ten layers recombine; one dropped detected (must fail)',
                abs(recombine(vals, lm) - vals.mean()) <= 1e-12 and abs(recombine(vals, lm[1:]) - vals.mean()) > 1e-9, ''))
    tree_ = {'a': {'b': [{'N6_layers_per_exclusion_set': {'min': 10}}]}}
    res.append(('key found in a nested record', find_key(tree_, 'N6_layers_per_exclusion_set', 'R') ==
                ('R.a.b[0].N6_layers_per_exclusion_set', {'min': 10}), ''))
    return res


# ------------------------------------------------------------------------------------------------ run
class Sink:
    def __init__(self, out):
        self.out, self.dt = out, []

    def put(self, model, text):
        if 'DenseTNT' in model:
            self.dt.append(text)
        else:
            print(text, flush=True)

    def close(self):
        d = os.path.join(self.out, 'densetnt')
        os.makedirs(d, mode=0o700, exist_ok=True)
        p = os.path.join(d, 'item4_densetnt.txt')
        b = ('\n'.join(self.dt) + '\n').encode('utf-8')
        fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'wb') as f:
            f.write(b)
        print('DT_FILE item4_densetnt.txt bytes', len(b), 'sha256', sha(b), flush=True)


def run(out):
    t0 = time.perf_counter()
    sink = Sink(out)
    raw = {}
    ident = S4.ab_ident(D.CFG)
    raw['AutoBot'] = [ab_cell(s, ident) for s in SEEDS]
    del ident
    print('LOADED AutoBot seconds', round(time.perf_counter() - t0, 1), flush=True)
    keytree = []
    raw['Wayformer'] = [wf_cell(s, keytree if i == 0 else None) for i, s in enumerate(SEEDS)]
    print('LOADED Wayformer seconds', round(time.perf_counter() - t0, 1), flush=True)
    for line in keytree:
        print('WF_KEYS', line, flush=True)
    for m in ('NDPNet', 'DenseTNT'):
        root = D.CFG['NDP_ROOT'] if m == 'NDPNet' else D.CFG['DT_ROOT']
        raw[m] = [t1_cell(root, s) for s in SEEDS]
        print('LOADED', m, 'seconds', round(time.perf_counter() - t0, 1), flush=True)
    canon = raw['NDPNet'][0].ids
    n = len(canon)
    need(n == 5858, 'window count')
    for m in MODELS:
        sig = raw[m][0].menu_sig
        for c in raw[m][1:]:
            need(c.menu_sig == sig, 'menus differ across seeds ' + m)
        for c in raw[m]:
            c.menu_sig = None
            c.align(canon)
        need(all(np.array_equal(c.a['repl'], raw[m][0].a['repl']) for c in raw[m]), 'replaceable across seeds ' + m)
    fold = np.array([S4.fold_of(w) for w in canon], dtype=np.int64)
    for m in MODELS:
        need(all(np.array_equal(c.a['fold'].astype(np.int64), fold) for c in raw[m]), 'fold ' + m)
    M = D.build_matrix(n)
    dig = D.matrix_digest(M)
    need(all(c.boot == dig for c in raw['NDPNet']), 'registered draw table digest')
    print('MATRIX rows=%d sha256=%s' % (M.shape[0], dig), flush=True)
    common = np.logical_and.reduce([raw[m][0].a['repl'] > 0 for m in MODELS])
    allw = np.ones(n, dtype=bool)
    print('COMMON n=%d' % int(common.sum()), flush=True)
    cols, pos = [], {}

    def addcol(key, x, U):
        need(key not in pos, 'column twice ' + str(key))
        pos[key] = len(cols)
        cols.append(np.where(U, x, np.nan))

    P = {}
    for m in MODELS:
        cs = raw[m]
        use = [c for c in cs if c.gate]
        need(use, 'no passing seed ' + m)
        own = cs[0].a['repl'] > 0
        mean = lambda k: np.mean(np.stack([c.a[k] for c in use]), axis=0)
        sink.put(m, 'I4_CELL %s gates=%s own=%d common=%d sact_kind=%s nact_kind=%s notes=%s' % (
            m, ''.join('1' if c.gate else '0' for c in cs), int(own.sum()), int(common.sum()), cs[0].extra['sact_kind'],
            cs[0].extra['nact_kind'], ';'.join(cs[0].notes)))
        p = {k: mean(k) for k in ('E', 'B', 'W1', 'W2', 'W4', 'H', 'nR', 'ntot', 'extra', 'rm1', 'rm3', 'rm7', 'rm15',
                                  'r1m', 'r1f', 'r1fl', 'sact', 'nact')}
        for k in ALL:
            p['G:' + k] = mean('G:' + k)
        has_sel = np.isfinite(cs[0].a['sel'][own]).all()
        if has_sel:
            for k in ('sel', 'io_c', 'io_o', 'io_a'):
                p[k] = mean(k)
        need(all(np.array_equal(c.a['nR'], cs[0].a['nR']) for c in cs), 'replacement count across seeds ' + m)
        # mode split, per seed then mean
        has_mode = (cs[0].flags['win_ch'][own & (cs[0].a['H'] > 0)] >= 0).all() and own.any()
        if has_mode:
            hc, sc = [], []
            for c, sd in zip(cs, SEEDS):
                wch = c.flags['win_ch']
                pos_h = own & (c.a['H'] > 0)
                hc.append(np.where(wch == 1, c.a['H'], 0.0))
                line = 'I4_MODE_SEED %s %s winners=%d winners_mode_changed=%d' % (m, sd, int(pos_h.sum()),
                                                                                    int((wch[pos_h] == 1).sum()))
                if has_sel:
                    sch = c.flags['sel_ch']
                    act = own & (c.a['sact'] > 0)
                    need((sch[act] >= 0).all(), 'S choice mode flag ' + m)
                    sc.append(np.where(sch == 1, c.a['sel'], 0.0))
                    line += ' s_acting=%d s_mode_changed=%d' % (int(act.sum()), int((sch[act] == 1).sum()))
                sink.put(m, line)
            p['H_ch'] = np.mean(np.stack([hc[i] for i, c in enumerate(cs) if c.gate]), axis=0)
            p['H_no'] = p['H'] - p['H_ch']
            if has_sel:
                p['sel_ch'] = np.mean(np.stack([sc[i] for i, c in enumerate(cs) if c.gate]), axis=0)
                p['sel_no'] = p['sel'] - p['sel_ch']
        else:
            sink.put(m, 'I4_MODE %s NA no_per_action_top_mode_with_an_established_meaning %s' % (m, cs[0].notes[-1]))
        # fallback with N6: per seed N6's increment where N6 acts (record flag, or nonzero increment where the record
        # holds no flag), S's increment elsewhere; then the seed mean
        p['fb_N6'] = np.mean(np.stack([np.where(c.a['nact'] > 0.5, c.a['W4'], c.a['W1']) for c in use]), axis=0)
        if cs[0].extra['nact_kind'] == 'record_flag':
            for c, sd in zip(cs, SEEDS):
                sink.put(m, 'I4_N6FLAG %s %s acting_flag_vs_nonzero_increment_mismatch=%d acting=%d' % (
                    m, sd, int(np.sum((c.a['nact'] > 0.5) != (c.a['W4'] != 0.0))), int(np.sum(c.a['nact'] > 0.5))))
        # AutoBot changed item 3 and parameters
        if m == 'AutoBot':
            ds, fbs, cinc = [], [], []
            same_lam = 0
            for c, sd in zip(cs, SEEDS):
                pf = c.extra['per_fold']
                sink.put(m, 'I4_PF_KEYS %s %s %s' % (m, sd, ','.join(sorted(pf))))
                util = utilities(pf)
                sink.put(m, 'I4_UTIL_ARMS %s %s with=%s without=%s' % (
                    m, sd, ','.join(a for a in TEN if util[a] is not None), ','.join(a for a in TEN if util[a] is None)))
                d = np.full(n, np.nan)
                ci = np.full(n, np.nan)
                picks = []
                for f in range(5):
                    a = pick_by_util(util, f)
                    picks.append(a)
                    w = fold == f
                    d[w] = c.a['G:S|F0'][w] - c.a['G:' + a][w]
                    ci[w] = c.a['G:' + a][w] - c.a['B'][w]
                sink.put(m, 'I4_STRONG_PICK %s %s rule=CAND_highest_inner_U_ties_by_order folds=%s ties=%s utilities=%s' % (
                    m, sd, ','.join(picks), ','.join(str(ties_at(util, f)) for f in range(5)), ';'.join(
                    '%d:%s' % (f, ','.join('%s=%s' % (a, fmt(util[a][f])) for a in TEN if util[a] is not None))
                    for f in range(5))))
                ds.append(d)
                cinc.append(ci)
                fbs.append(np.where(ci != 0.0, ci, c.a['W1']))
                for f in range(5):
                    ch = {}
                    for arm in PARAM_ARMS:
                        ent = [e for e in pf.get(arm, []) if int(e['outer_fold']) == f]
                        ch[arm] = ent[0]['chosen'] if ent else None
                        sink.put(m, 'I4_PARAM %s %s fold=%d %s %s' % (m, sd, f, arm, 'NA' if not ent else ' '.join(
                            '%s=%s' % (k, fmt(v)) for k, v in sorted(ent[0]['chosen'].items())
                            if not isinstance(v, (dict, list)))))
                    if ch['S|F0'] is not None and ch['CG|F0'] is not None:
                        same_lam += int(ch['S|F0'].get('lam') == ch['CG|F0'].get('lam'))
                sink.put(m, 'I4_ACTED %s %s %s' % (m, sd, ' '.join('%s=%s' % (k, fmt(v)) for k, v in
                                                                 sorted(c.extra['acted_counts'].items()))))
            sink.put(m, 'I4_SAME_LAM %s seed_fold_pairs=%d same_lam_S_CG=%d' % (m, 15, same_lam))
            p['strong_d'] = np.mean(np.stack([x for x, c in zip(ds, cs) if c.gate]), axis=0)
            p['strong_inc'] = np.mean(np.stack([x for x, c in zip(cinc, cs) if c.gate]), axis=0)
            p['fb_strong'] = np.mean(np.stack([x for x, c in zip(fbs, cs) if c.gate]), axis=0)
            sink.put(m, 'I4_AB_HEADER %s %s' % (m, ','.join(cs[0].extra['header'])))
        if m in ('NDPNet', 'DenseTNT'):
            sink.put(m, 'I4_T1_KEYS %s F0-29=%s F0-36-weight6=%s' % (m, ','.join(cs[0].extra['f0keys']),
                                                                      ','.join(cs[0].extra['f36keys'])))
        if m == 'Wayformer':
            sink.put(m, 'I4_WF_ZV_KEYS %s %s' % (m, ','.join(cs[0].extra['zv_keys'])))
        for sd, c in zip(SEEDS, cs):
            sink.put(m, 'I4_RATE %s %s s_acting=%d n6_acting=%d replaceable=%d' % (
                m, sd, int(c.a['sact'].sum()), int(c.a['nact'].sum()), int(own.sum())))
        for k in TEN + ('M2', 'Sdonor|F0'):
            p['S-' + k] = p['G:S|F0'] - p['G:' + k]
        p['M1-N6'] = p['G:M1'] - p['G:N6|F0']
        # part B, table G pairs (note c3340fe4 section 5 item 2) and layer increments over calibration
        p['fbN6-S'] = p['fb_N6'] - p['W1']
        p['fbN6-N6'] = p['fb_N6'] - p['W4']
        if m == 'AutoBot':
            p['fbST-S'] = p['fb_strong'] - p['W1']
            p['fbST-ST'] = p['fb_strong'] - p['strong_inc']
            p['fbN6-fbST'] = p['fb_N6'] - p['fb_strong']
        for k in ('C|F0', 'CG|F0', 'N6|F0', 'M1', 'S|F0'):
            p['inc:' + k] = p['G:' + k] - p['B']
        if m == 'DenseTNT':
            for k in ('C|F0', 'CG|F0'):
                p[k + '-H'] = p['G:' + k] - p['H']
        P[m] = p
        # columns
        sups = (('all', allw), ('own', own))
        for sup, U in sups:
            for k in ('E', 'B', 'H', 'W1', 'W2', 'W4', 'nR', 'extra', 'sact', 'rm1', 'rm3', 'rm7', 'rm15', 'r1m', 'r1f',
                      'r1fl', 'fb_N6', 'H_ch', 'H_no'):
                if k in p:
                    addcol((m, sup, k), p[k], U)
            for k in ALL:
                addcol((m, sup, 'G:' + k), p['G:' + k], U)
            for k in TEN + ('M2', 'Sdonor|F0'):
                addcol((m, sup, 'S-' + k), p['S-' + k], U)
            addcol((m, sup, 'M1-N6'), p['M1-N6'], U)
            for k in ('fbN6-S', 'fbN6-N6', 'fbST-S', 'fbST-ST', 'fbN6-fbST'):
                if k in p:
                    addcol((m, sup, k), p[k], U)
            if m == 'DenseTNT':
                for k in ('C|F0', 'CG|F0'):
                    addcol((m, sup, k + '-H'), p[k + '-H'], U)
            if has_sel:
                for k in ('sel', 'io_c', 'io_o', 'io_a', 'sel_ch', 'sel_no'):
                    if k in p:
                        addcol((m, sup, k), p[k], U)
            if m == 'AutoBot':
                for k in ('strong_d', 'strong_inc', 'fb_strong'):
                    addcol((m, sup, k), p[k], U)
        if m == 'AutoBot':
            other = own & ~common
            for lab, U in (('common', common), ('other', other)):
                for k in ('H', 'W4', 'W2', 'W1'):
                    addcol((m, 'ab_' + lab, k), p[k], U)
            need(int(common.sum()) + int(other.sum()) == int(own.sum()), 'AutoBot common plus other')
        cuts, lay = terciles(p['nR'], own)
        P[m]['cuts'], P[m]['lay'] = cuts, lay
        masks = [own & (lay == k) for k in range(3)]
        for q in ('H', 'W4', 'W2', 'W1', 'sact'):
            rc = recombine(p[q], masks)
            need(abs(rc - float(p[q][own].mean())) <= 1e-9 * max(1.0, abs(rc)), 'terciles recombine ' + m)
        for k in range(3):
            for q in ('H', 'W4', 'W2', 'W1', 'sact'):
                addcol((m, 'ter%d' % k, q), p[q], masks[k])
    # ---------------------------------------------------------------- part B: speeds, layers, checks, menus
    t2 = time.perf_counter()
    SP, mods = {}, {}
    k31 = read_k31(K31, K31_SHA)
    need(set(k31) == set(canon) and len(k31) == n, 'k31_a window set')
    need(all(k31[w][1] == int(fold[i]) for i, w in enumerate(canon)), 'k31_a fold against the canonical fold')
    vk = np.array([k31[w][0] for w in canon], dtype=np.float64)
    del k31
    print('I4B_K31 windows=%d sha256_before_and_after=%s field=speed seconds=%s' % (
        n, K31_SHA, round(time.perf_counter() - t2, 1)), flush=True)
    SP['NDPNet'] = SP['DenseTNT'] = vk
    for m in SPEED_CELLS:
        names = ['cl240_core', 'cl243_core'] + ([] if m == 'AutoBot' else ['cl259_core'])
        mods[m], files = import_cell(m, names)
        need(files['cl243_core'][1] == CL243_SHA, 'cl243_core digest ' + m)
        need(files['cl240_core'][1] == CL240_SHA[m], 'cl240_core digest ' + m)
        need('cl259_core' not in files or files['cl259_core'][1] == CL259_SHA, 'cl259_core digest ' + m)
        for k, (fp, dg) in sorted(files.items()):
            print('I4B_MODULE %s %s %s %s' % (m, k, fp, dg), flush=True)
    first5, ln = static_names(AB_FEATURES, AB_FEATURES_SHA)
    col = first5[4]
    print('I4B_AB_COLUMN ALL_NAMES[4]=%s ALL_NAMES[:5]=%s features.py=%s line=%d sha256=%s' % (
        col, ','.join(first5), AB_FEATURES, ln, AB_FEATURES_SHA), flush=True)
    hist, ci, cj = read_ab_hist(AB_HIST, AB_HIST_SHA, col)
    need(set(canon) <= set(hist), 'AutoBot history covers the windows')
    SP['AutoBot'] = np.array([hist[w] for w in canon], dtype=np.float64)
    print('I4B_AB_HIST rows=%d sha256_before_and_after=%s kept_column_positions=%d,%d' % (len(hist), AB_HIST_SHA, ci, cj),
          flush=True)
    del hist
    dd = SP['AutoBot'] - vk
    print('I4B_SPEED_SAME k31_speed_vs_AutoBot_%s windows=%d equal=%d max_abs_diff=%s' % (
        col, n, int((dd == 0).sum()), fmt(float(np.abs(dd).max()))), flush=True)
    LAY, OK = {}, {m: True for m in SPEED_CELLS}
    for m in SPEED_CELLS:
        v0, repl = SP[m], raw[m][0].a['repl'] > 0
        cuts_, lay_ = speed_layers(mods[m]['cl243_core'], v0, fold, repl)
        alt = speed_layers_all_windows(mods[m]['cl243_core'], v0, fold, repl)
        LAY[m] = lay_
        sink.put(m, 'I4B_LAYERS %s counts=%s replaceable_counts=%s moved_if_the_cuts_included_the_outer_fold=%d' % (
            m, ','.join(map(str, np.bincount(lay_, minlength=10))), ','.join(map(str, np.bincount(lay_[repl], minlength=10))),
            int((alt != lay_).sum())))
        for a in range(5):
            sink.put(m, 'I4B_CUTS %s fold=%d eligible=%d cuts=%s' % (m, a, int((repl & (fold != a)).sum()),
                                                                     ','.join(fmt(x) for x in cuts_[a])))
        tier = np.array([mods[m]['cl240_core'].speed_tier(x) for x in v0], dtype=np.int64)
        got = {'top1_10_all': n, 'top1_10_p0': int((tier == 0).sum()), 'top1_10_p1': int((tier == 1).sum()),
               'top1_10_p2': int((tier == 2).sum())}
        if m == 'AutoBot':
            # condition 4 of question 1 asks for stored counts per ten layers: none in the record (not checked);
            # the stored P3 counts of the profile table are compared as a partial check, and a mismatch stops the cell
            sink.put(m, 'I4B_CHECK AutoBot ten_layers not_checked record_holds_no_window_count_per_layer')
            for sd, c in zip(SEEDS, raw[m]):
                sink.put(m, 'I4B_AB_N6LAYERS %s %s' % (sd, 'absent' if c.extra['n6layers'] is None else '%s=%s' % (
                    c.extra['n6layers'][0], json.dumps(c.extra['n6layers'][1], sort_keys=True))))
            rec = [got['top1_10_p%d' % t] for t in range(3)]
            for sd in SEEDS:
                st = ab_profile_p3(os.path.join(D.CFG['AB_ROOT'], sd, 'PROFILE_AGGREGATES.csv'))
                ev = st.get('eval', {})
                full = sorted(ev) == [0, 1, 2]
                ok = full and [ev[t] for t in range(3)] == rec
                sink.put(m, 'I4B_CHECK AutoBot %s P3_counts sides=%s stored_eval=%s recomputed=%s match=%s' % (
                    sd, ','.join(sorted(st)), ','.join(str(ev.get(t)) for t in range(3)), ','.join(map(str, rec)),
                    'yes' if ok else 'no'))
                OK[m] = OK[m] and ok
            continue
        for sd, c in zip(SEEDS, raw[m]):
            pn = c.extra['p3n']
            full = pn is not None and all(pn[k] is not None for k in P3_KEYS)
            ok = full and all(pn[k] == got[k] for k in P3_KEYS)
            sink.put(m, 'I4B_CHECK %s %s P3_counts stored=%s recomputed=%s match=%s' % (
                m, sd, 'absent' if pn is None else ','.join(str(pn[k]) for k in P3_KEYS),
                ','.join(str(got[k]) for k in P3_KEYS), 'yes' if ok else 'no'))
            OK[m] = OK[m] and ok
        if not OK[m]:
            continue
        # S and S_donor menus (T1 fit arguments: reader_r2.fit lines 217-222)
        ix = np.arange(n)
        donor = mods[m]['cl259_core'].first_donor(mods[m]['cl243_core'].stratum_p3(v0), ix, v0, list(canon), repl)
        nR = raw[m][0].a['nR']
        has = repl & (donor >= 0)
        sink.put(m, 'I4B_MENU %s replaceable=%d with_donor=%d without_donor=%d own_actions_mean=%s donor_actions_mean=%s '
                    'windows_with_different_counts=%d donor_replaceable=%s' % (
                        m, int(repl.sum()), int(has.sum()), int((repl & (donor < 0)).sum()), fmt(nR[has].mean()),
                        fmt(nR[donor[has]].mean()), int((nR[has] != nR[donor[has]]).sum()),
                        'yes' if bool(repl[donor[has]].all()) else 'no'))
    sink.put('AutoBot', 'I4B_MENU AutoBot NA donor_needs_the_deployed_window_table_day_index_not_rebuilt')
    print('I4B_SPEED Wayformer NA no_first_read_item_depends_on_the_speed_without_truth condition_4_stop no_speed_read',
          flush=True)
    for m in SPEED_CELLS:
        if not OK[m]:
            # the stored speed-dependent item does not match: stop at condition 4 for this cell, no layer table
            sink.put(m, 'I4B_STOP %s condition_4 stored_speed_item_mismatch no_layer_table' % m)
            continue
        masks = [LAY[m] == k for k in range(10)]
        for q in LAYER_Q:
            rc = recombine(P[m][q], masks)
            need(abs(rc - float(P[m][q].mean())) <= 1e-9 * max(1.0, abs(rc)), 'layers recombine ' + m + ' ' + q)
            for k in range(10):
                addcol((m, 'v%d' % k, q), P[m][q], masks[k])
    ab = raw['AutoBot'][0]
    ab_own = ab.a['repl'] > 0
    ab_other = ab_own & ~common
    lay3 = P['AutoBot']['lay']
    print('I4B_AB_OTHER_VS_TERCILE other=%d %s' % (int(ab_other.sum()), ' '.join(
        'ter%d=%d both=%d same_set=%s' % (k, int((ab_own & (lay3 == k)).sum()), int((ab_other & (lay3 == k)).sum()),
                                          'yes' if np.array_equal(ab_other, ab_own & (lay3 == k)) else 'no')
        for k in range(3))), flush=True)
    print('I4B_AB_STORE_KEYS %s' % ','.join(ab.extra['store_keys']), flush=True)
    missing = sorted('%s/%s/%s' % key for key in pos if (key[1] in ('all', 'own') or key[1].startswith('v'))
                     and key[2] not in P[key[0]])
    need(not missing, 'draw columns without a point: ' + ','.join(missing[:5]))
    t1 = time.perf_counter()
    Tb = D.draw_means(M, np.column_stack(cols))
    del M
    print('DRAWS columns=%d seconds=%s' % (len(cols), round(time.perf_counter() - t1, 1)), flush=True)

    def band(key):
        b = D.strict_band(Tb[:, pos[key]])
        return 'NA' if b is None else '%s,%s' % (fmt(b[0]), fmt(b[1]))

    def rband(kg, kh):
        with np.errstate(divide='ignore', invalid='ignore'):
            b = D.strict_band(Tb[:, pos[kg]] / Tb[:, pos[kh]])
        return 'NA' if b is None else '%s,%s' % (fmt(b[0]), fmt(b[1]))

    def pt(m, sup, k, U):
        return float(np.nanmean(np.where(U, P[m][k], np.nan))) if k in P[m] else None

    for m in MODELS:
        p = P[m]
        own = raw[m][0].a['repl'] > 0
        for sup, U in (('all', allw), ('own', own)):
            nn = int(U.sum())
            for k in ('E', 'B', 'H', 'W1', 'W2', 'W4', 'nR', 'extra', 'sact', 'fb_N6'):
                sink.put(m, 'I4_Q %s %s n=%d %s=%s A95=%s' % (m, sup, nn, k, fmt(pt(m, sup, k, U)), band((m, sup, k))))
            for k in ALL:
                g = pt(m, sup, 'G:' + k, U)
                e = pt(m, sup, 'E', U)
                sink.put(m, 'I4_ARM %s %s %s gain=%s A95=%s inc_vs_cal=%s share_of_native=%s' % (
                    m, sup, k, fmt(g), band((m, sup, 'G:' + k)), fmt(g - pt(m, sup, 'B', U)), fmt(g / e)))
            T = np.array([pt(m, sup, 'S-' + k, U) for k in TEN])
            Tbs = np.column_stack([Tb[:, pos[m, sup, 'S-' + k]] for k in TEN])
            dg = D.ding(T, Tbs)
            for i, k in enumerate(TEN):
                sink.put(m, 'I4_SMINUS %s %s %s diff=%s A95=%s SIM95=%s,%s' % (
                    m, sup, k, fmt(T[i]), band((m, sup, 'S-' + k)), fmt(dg['bands'][i][0]), fmt(dg['bands'][i][1])))
            sink.put(m, 'I4_SMINUS_Q %s %s q=%s' % (m, sup, fmt(dg['q'])))
            for k in ('M2', 'Sdonor|F0'):
                sink.put(m, 'I4_SMINUS %s %s %s diff=%s A95=%s SIM95=NA' % (
                    m, sup, k, fmt(pt(m, sup, 'S-' + k, U)), band((m, sup, 'S-' + k))))
            sink.put(m, 'I4_M1N6 %s %s diff=%s A95=%s' % (m, sup, fmt(pt(m, sup, 'M1-N6', U)), band((m, sup, 'M1-N6'))))
            if m == 'DenseTNT':
                for k in ('C|F0', 'CG|F0'):
                    sink.put(m, 'I4_MINUSH %s %s %s diff=%s A95=%s' % (m, sup, k, fmt(pt(m, sup, k + '-H', U)),
                                                                    band((m, sup, k + '-H'))))
            for k in ('rm1', 'rm3', 'rm7', 'rm15', 'r1m', 'r1f', 'r1fl'):
                sink.put(m, 'I4_RAND %s %s %s=%s A95=%s ratio_to_H=%s ratio_A95=%s' % (
                    m, sup, k, fmt(pt(m, sup, k, U)), band((m, sup, k)), fmt(pt(m, sup, k, U) / pt(m, sup, 'H', U)),
                    rband((m, sup, k), (m, sup, 'H'))))
            if (m, sup, 'sel') in pos:
                for k in ('sel', 'io_c', 'io_o', 'io_a'):
                    sink.put(m, 'I4_IO %s %s %s=%s A95=%s ratio_to_H=%s ratio_A95=%s' % (
                        m, sup, k, fmt(pt(m, sup, k, U)), band((m, sup, k)), fmt(pt(m, sup, k, U) / pt(m, sup, 'H', U)),
                        rband((m, sup, k), (m, sup, 'H'))))
            else:
                sink.put(m, 'I4_IO %s %s NA record_holds_no_S_choice' % (m, sup))
            for k in ('H_ch', 'H_no', 'sel_ch', 'sel_no'):
                if (m, sup, k) in pos:
                    sink.put(m, 'I4_MODESPLIT %s %s %s=%s A95=%s' % (m, sup, k, fmt(pt(m, sup, k, U)), band((m, sup, k))))
            sink.put(m, 'I4_FALLBACK %s %s corr=N6 comb=%s A95=%s S_alone=%s A95=%s corr_alone=%s A95=%s flag=%s' % (
                m, sup, fmt(pt(m, sup, 'fb_N6', U)), band((m, sup, 'fb_N6')), fmt(pt(m, sup, 'W1', U)),
                band((m, sup, 'W1')), fmt(pt(m, sup, 'W4', U)), band((m, sup, 'W4')), raw[m][0].extra['nact_kind']))
            if m == 'AutoBot':
                sink.put(m, 'I4_STRONG %s %s S_minus_strong=%s A95=%s strong_inc=%s A95=%s' % (
                    m, sup, fmt(pt(m, sup, 'strong_d', U)), band((m, sup, 'strong_d')), fmt(pt(m, sup, 'strong_inc', U)),
                    band((m, sup, 'strong_inc'))))
                sink.put(m, 'I4_FALLBACK %s %s corr=strong comb=%s A95=%s S_alone=%s A95=%s corr_alone=%s A95=%s '
                         'flag=increment_nonzero' % (
                             m, sup, fmt(pt(m, sup, 'fb_strong', U)), band((m, sup, 'fb_strong')), fmt(pt(m, sup, 'W1', U)),
                             band((m, sup, 'W1')), fmt(pt(m, sup, 'strong_inc', U)), band((m, sup, 'strong_inc'))))
            sink.put(m, 'I4B_FALLBACK_PAIR %s %s corr=N6 comb_minus_S=%s A95=%s comb_minus_corr=%s A95=%s' % (
                m, sup, fmt(pt(m, sup, 'fbN6-S', U)), band((m, sup, 'fbN6-S')), fmt(pt(m, sup, 'fbN6-N6', U)),
                band((m, sup, 'fbN6-N6'))))
            if m == 'AutoBot':
                sink.put(m, 'I4B_FALLBACK_PAIR %s %s corr=strong comb_minus_S=%s A95=%s comb_minus_corr=%s A95=%s '
                            'combN6_minus_combstrong=%s A95=%s' % (
                                m, sup, fmt(pt(m, sup, 'fbST-S', U)), band((m, sup, 'fbST-S')),
                                fmt(pt(m, sup, 'fbST-ST', U)), band((m, sup, 'fbST-ST')),
                                fmt(pt(m, sup, 'fbN6-fbST', U)), band((m, sup, 'fbN6-fbST'))))
        if m == 'AutoBot':
            for lab, U in (('common', common), ('other', own & ~common)):
                for q in ('H', 'W4', 'W2', 'W1'):
                    sink.put(m, 'I4_ABSPLIT %s %s n=%d %s=%s A95=%s' % (m, lab, int(U.sum()), q, fmt(pt(m, lab, q, U)),
                                                                      band((m, 'ab_' + lab, q))))
        c1, c2 = p['cuts']
        for k in range(3):
            U = own & (p['lay'] == k)
            for q in ('H', 'W4', 'W2', 'W1', 'sact'):
                sink.put(m, 'I4_TERCILE %s %d cuts=%s,%s n=%d nR_min=%s nR_max=%s %s=%s A95=%s' % (
                    m, k, fmt(c1), fmt(c2), int(U.sum()), fmt(p['nR'][U].min()), fmt(p['nR'][U].max()), q,
                    fmt(pt(m, 'ter', q, U)), band((m, 'ter%d' % k, q))))
    for m in SPEED_CELLS:
        if not OK[m]:
            continue
        for k in range(10):
            U = LAY[m] == k
            sink.put(m, 'I4B_LAYER %s v%d n=%d %s' % (m, k, int(U.sum()), ' '.join(
                '%s=%s A95=%s' % (q, fmt(pt(m, 'v', q, U)), band((m, 'v%d' % k, q))) for q in LAYER_Q)))
    sink.close()
    print('DONE seconds', round(time.perf_counter() - t0, 1), flush=True)
    return 0


def guard(out, W):
    sep = os.sep
    pre = [os.path.abspath(out) + sep] + [os.path.abspath(p) + sep for p in {sys.prefix, sys.base_prefix, sys.exec_prefix}]
    pre += [sep + 'proc' + sep, sep + 'dev' + sep, sep + 'sys' + sep]
    pre += [os.path.abspath(d) + sep for d in MOD_DIRS.values()]           # code of each cell's own tree (imports)
    files = {os.path.abspath(os.path.join(W, x)) for x in ('deep_02.py', 'deep_sec4_01.py')}
    cfg = D.CFG
    for root in (cfg['NDP_ROOT'], cfg['DT_ROOT']):
        for s in SEEDS:
            files |= {os.path.abspath(os.path.join(root, 'restricted', s, x)) for x in ('actions.jsonl', 'seed.json')}
    for s in SEEDS:
        files |= {os.path.abspath(p) for p in D.ab_files(cfg['AB_ROOT'], s)}
        files.add(os.path.abspath(os.path.join(cfg['AUTOBOT'][s]['dir'], 'ACTION_IDENTITIES.jsonl')))
        files.add(os.path.abspath(D.wf_path(cfg['WF_ROOT'], s)))
    files |= {os.path.abspath(K31), os.path.abspath(AB_HIST)}             # the two speed inputs, nothing beside them
    files |= {os.path.abspath(os.path.join(cfg['AB_ROOT'], s, 'PROFILE_AGGREGATES.csv')) for s in SEEDS}
    pre = tuple(pre)
    opened = set()

    def hook(event, args):
        if event != 'open' or not args or isinstance(args[0], int):
            return
        ap = os.path.abspath(os.fsdecode(args[0]))
        if any(w in ap.lower() for w in TRUTH_WORDS):
            raise PermissionError('guard refused a truth-word path')
        if ap in files or ap.startswith(pre):
            opened.add(ap)
            return
        raise PermissionError('guard refused an open')
    sys.addaudithook(hook)
    return opened


def main(argv):
    global D, S4
    with open(os.path.abspath(__file__), 'rb') as f:
        me = sha(f.read())
    print('PROGRAM', os.path.basename(__file__), me, 'numpy', np.__version__, 'python', sys.version.split()[0], flush=True)
    res = selftest()
    for name, ok, _ in res:
        print('SELFTEST', 'PASS' if ok else 'FAIL', name, flush=True)
    if not all(ok for _, ok, _ in res):
        print('STOP selftest')
        return 3
    print('SELFTEST %d/%d PASS' % (len(res), len(res)), flush=True)
    W = os.path.abspath(argv[1])
    D = load(W, 'deep_02.py', DEEP_SHA, 'deep02')
    S4 = load(W, 'deep_sec4_01.py', S4_SHA, 's4')
    S4.D = D
    print('LOADED_PROGRAMS deep_02', DEEP_SHA, 'deep_sec4_01', S4_SHA, flush=True)
    if argv[0] == 'selftest':
        return 0
    need(argv[0] == 'run', 'mode')
    out = os.path.abspath(argv[2])
    need(os.path.isdir(out) and not os.listdir(out), 'out folder empty')
    opened = guard(out, W)
    cfg = D.CFG
    for probe in ('/mnt/evo/thsxw/womd_eval/formal_v1/converted/__probe__',
                  '/mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/__probe_sibling__',
                  '/mnt/evo/thsxw/cl1137_reader_real_inputs/__probe_sibling__',
                  '/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/__probe__',
                  '/mnt/evo/thsxw/womd_eval/__probe_truth_not_named__', '/home/thsxw/womd_recv_v1/densetnt/__probe__',
                  '/home/thsxw/womd_recv_v1/densetnt_b_cl1308/__probe__',
                  os.path.join(cfg['NDP_ROOT'], 'journal', '__probe__'),
                  os.path.join(cfg['DT_ROOT'], 'reader-journal', '__probe__')):
        try:
            open(probe, 'rb')
            print('STOP probe accepted')
            return 6
        except PermissionError:
            print('PROBE refused', probe, flush=True)
        except OSError as e:
            print('STOP probe reached the file system', type(e).__name__)
            return 6
    rc = run(out)
    print('OPEN_CHECK opened=%d truth_word_paths=%d journal_paths=%d stream_paths=%d' % (
        len(opened), sum(1 for p in opened if any(w in p.lower() for w in TRUTH_WORDS)),
        sum(1 for p in opened if '/journal/' in p or '/reader-journal/' in p),
        sum(1 for p in opened if '/womd_recv_v1/densetnt' in p or '/womd_recv_v1/ndpnet' in p)), flush=True)
    fv = sorted(p for p in opened if '/formal_v1/' in p)
    print('OPEN_FORMAL_V1 n=%d converted=%d %s' % (len(fv), sum(1 for p in fv if '/converted' in p), ' '.join(fv)),
          flush=True)
    print('OPEN_SPEED_INPUTS k31_a=%s ab_history=%s' % (os.path.abspath(K31) in opened, os.path.abspath(AB_HIST) in opened),
          flush=True)
    return rc


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except Stop as e:
        print('STOP', str(e), flush=True)
        sys.exit(4)
    except Exception as e:
        import traceback
        frames = traceback.extract_tb(e.__traceback__)
        print('ERROR', type(e).__name__, ' < '.join('%s:%d %s' % (os.path.basename(f.filename), f.lineno, f.name)
                                                    for f in reversed(frames[-4:])), flush=True)
        sys.exit(1)
