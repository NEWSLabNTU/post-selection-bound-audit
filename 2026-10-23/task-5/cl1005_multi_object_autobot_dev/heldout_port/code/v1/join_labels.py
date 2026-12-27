"""CL999G supplement 04: sealed-package reading, the label-free action structure and the per-action losses.
v02 supersedes v01 c4564323 (run at #6531): ledger o_slot is the slot number 1..14 (code_r3 load_heldout.py),
not registered slot - 1; P_del matching and swap_of corrected (G_direct refused at #6531, P_del would have shifted).

Pass P0 (before any label): read every system's sealed actions and its ledger shards, check the action identities,
build the pre-label rows for postlabel_analysis and the policy objects for cl162 report.py, and stop on any mismatch.
Pass P1 (after the one label read): per system and window, the losses of every action and arm the registered outputs
use.  Action identities (acceptance plan D6):
  'S0', 'C-med', 'M1', 'M2', 'N6', 'S', 'n6_1se'  sealed outputs (n, 30, 2) scored directly;
  'n6u'      C-med minus the sealed ungated N6 step (W-N6 picks);
  'b:<j>'    C-med + Top-1(ledger action j) - Top-1(S0)  (S, W-S and the A-S menu: the calibrated swap);
  'a:<j>'    Top-1 of ledger action j itself (theta and policy quantities, relative to S0, no calibration).
"""

import hashlib
import json
import math
from pathlib import Path

import numpy as np

SYSTEMS = (20261006, 20261007, 20261008)
K = 14
A_S0, A_DEL, A_REP = 0, 1, 2
SCORE_FRAMES = 30


class Refused(Exception):
    """A pre-label refusal: nothing is read from the label file."""


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 22), b''):
            h.update(block)
    return h.hexdigest()


def need(cond, why):
    if not cond:
        raise Refused(why)


# ---------------------------------------------------------------------------------------------------- sealed packages
def read_package(path):
    """Decode a prejoin.write_package file: {'array': k} -> array, {'float': hex} -> float."""
    with np.load(path, allow_pickle=False) as z:
        meta = json.loads(bytes(z['metadata']).decode('utf-8'))

        def dec(node):
            if isinstance(node, dict):
                if set(node) == {'array'}:
                    return np.array(z[node['array']])
                if set(node) == {'float'}:
                    return float.fromhex(node['float'])
                return {k: dec(v) for k, v in node.items()}
            if isinstance(node, list):
                return [dec(v) for v in node]
            return node
        return dec(meta)


class Pop:
    """The eligible population in sealed key order, with the attributes cl162 report.py and core.agg3 use."""

    def __init__(self, common, v0, L):
        self.keys = list(common['keys'])
        self.window_id = self.keys
        self.n = len(self.keys)
        need(self.keys == sorted(self.keys, key=lambda s: s.encode('utf-8')), 'sealed keys are not in UTF-8 byte order')
        need(len(set(self.keys)) == self.n, 'duplicate sealed key')
        self.recording = list(common['recording'])
        self.vday = list(common['day'])
        self.city = list(common['city'])
        self.vehicle = list(common['vehicle'])
        self.date = list(common['date'])
        self.day_names = sorted(set(self.vday), key=lambda s: s.encode('utf-8'))
        self.rec_names = sorted(set(self.recording), key=lambda s: s.encode('utf-8'))
        dpos = {d: j for j, d in enumerate(self.day_names)}
        rpos = {r: j for j, r in enumerate(self.rec_names)}
        self.day = np.array([dpos[d] for d in self.vday], dtype=np.int64)
        self.rec = np.array([rpos[r] for r in self.recording], dtype=np.int64)
        self.rec_day = np.full(len(self.rec_names), -1, dtype=np.int64)
        self.day_city, self.day_meta = {}, {}
        for e in range(self.n):
            need(self.rec_day[self.rec[e]] in (-1, self.day[e]), 'recording in two vehicle-days')
            self.rec_day[self.rec[e]] = self.day[e]
            need(self.day_city.setdefault(int(self.day[e]), self.city[e]) == self.city[e], 'day with two cities')
            pair = (self.vehicle[e], self.date[e])
            need(self.day_meta.setdefault(int(self.day[e]), pair) == pair, 'day with two vehicles or dates')
        self.rec_members = [[] for _ in self.rec_names]
        for e in range(self.n):
            self.rec_members[self.rec[e]].append(e)
        self.day_recs = [[] for _ in self.day_names]
        for r in range(len(self.rec_names)):
            self.day_recs[self.rec_day[r]].append(r)
        n_rec_day = np.array([len(self.day_recs[d]) for d in range(len(self.day_names))], dtype=np.float64)
        n_win_rec = np.array([len(m) for m in self.rec_members], dtype=np.float64)
        self.alpha = 1.0 / (len(self.day_names) * n_rec_day[self.day] * n_win_rec[self.rec])
        sealed_alpha = np.asarray(common['alpha'], dtype=np.float64)
        need(sealed_alpha.shape == self.alpha.shape and
             bool(np.all(np.abs(sealed_alpha - self.alpha) <= 1e-12 * self.alpha)), 'sealed alpha differs from 1.2 weights')
        self.L = np.asarray(L, dtype=np.int64)
        self.v0 = np.asarray(v0, dtype=np.float64)
        need(self.L.shape == (self.n,) and self.v0.shape == (self.n,), 'v0/L length')
        self.repl = self.L > 0
        self.repl_eval = np.flatnonzero(self.repl)
        self.n_repl = len(self.repl_eval)
        self.widx = np.full(self.n, -1, dtype=np.int64)
        self.widx[self.repl_eval] = np.arange(self.n_repl)
        Ls = self.L[self.repl_eval]
        self.n_rows = K * Ls
        self.row_off = (np.concatenate([[0], np.cumsum(self.n_rows)[:-1]]).astype(np.int64) if self.n_repl
                        else np.zeros(0, dtype=np.int64))
        self.n_oi = int(self.n_rows.sum())

    def windows(self, displacement_mod):
        return displacement_mod.Windows(tuple(self.keys), self.alpha.copy(), tuple(self.recording), tuple(self.vday),
                                        tuple(self.city), tuple(self.vehicle), tuple(self.date))


# ---------------------------------------------------------------------------------------------------- ledgers
class Ledger:
    """One system's action ledger, bound by the sealed header/index digests and per-window action identity."""

    def __init__(self, ledger_mod, directory, binding, identity, keys):
        self.mod, self.dir = ledger_mod, str(directory)
        need(sha_file(Path(directory) / 'HEADER.json') == binding['ledger_header'], 'ledger header digest')
        need(sha_file(Path(directory) / 'LEDGER.jsonl') == binding['ledger_index'], 'ledger index digest')
        rows = ledger_mod._ledger_rows(self.dir)
        self.rows = {}
        for key in keys:
            need(key in rows and key in identity, 'window missing from the ledger or the sealed identity')
            row, want = rows[key], identity[key]
            need(row['sha256'] == want['sha256'] and int(row['n_actions']) == int(want['n_actions'])
                 and row['cache_npz_sha256'] == want['cache_npz_sha256'], 'ledger row differs from sealed identity')
            self.rows[key] = row

    def shard(self, key):
        return self.mod.load_shard(self.dir, self.rows[key])


def top1(arrays):
    p = np.asarray(arrays['probs'], dtype=np.float64)
    k = np.argmax(p, axis=1)
    t = np.asarray(arrays['traj'])
    return t[np.arange(len(k)), k, :SCORE_FRAMES, :2].astype(np.float64), k


def ade_mm(Y, y):
    return 1000.0 * np.linalg.norm(Y - y, axis=-1).sum(axis=-1) / SCORE_FRAMES


def window_actions(arrays, L):
    """Ledger order of swaps and deletions; checks the registered enumeration (o ascending, then i ascending)."""
    kind = np.asarray(arrays['a_type'])
    o, i = np.asarray(arrays['o_slot'], dtype=np.int64), np.asarray(arrays['i_index'], dtype=np.int64)
    s0 = np.flatnonzero(kind == A_S0)
    need(len(s0) == 1, 'window without exactly one S0 action')
    swaps = np.flatnonzero(kind == A_REP)
    dels = np.flatnonzero(kind == A_DEL)
    need(len(swaps) == K * int(L), 'swap count differs from 14 L')
    if len(swaps):
        order = np.lexsort((i[swaps], o[swaps]))
        need(np.array_equal(order, np.arange(len(swaps))), 'swaps not in (o, i) ledger order')
    dels = dels[np.argsort(o[dels], kind='stable')]
    return int(s0[0]), swaps, dels, kind, o, i


# ---------------------------------------------------------------------------------------------------- pass P0
def prelabel_system(pop, sid, actions, ledger):
    """Pre-label rows of one system for postlabel_analysis.  Returns (rows, unavailable arms, meta) where meta keeps
    the per-window ledger indices needed later (s0, swaps, dels)."""
    n = pop.n
    S0, Cm = actions['S0'], actions['C_med']
    need(S0.shape == (n, SCORE_FRAMES, 2) and Cm.shape == S0.shape, 'sealed S0 / C-med shape')
    N6, S = actions['N6'], actions['S']
    a_s = actions['A_S']
    unavailable = set()
    sel = {}
    for arm, src in (('W-N6', actions['W_N6']), ('W-S', actions['W_S'])):
        sysm = src['system']
        if int(sysm.get('shortfall', 0)) > 0:
            unavailable.add(arm + '-system')
        sel[arm + '-system'] = set(np.asarray(sysm['selected'], dtype=np.int64).tolist())
        rec_sel = set()
        rec_ok = bool(src['recording_match_available'])
        for rec, entry in src['recordings'].items():
            rec_ok = rec_ok and int(entry.get('shortfall', 0)) == 0
            rec_sel |= set(np.asarray(entry['selected'], dtype=np.int64).tolist())
        if not rec_ok:
            unavailable.add(arm + '-recording')
        sel[arm + '-recording'] = rec_sel
    if actions.get('N6_1se') is None:
        unavailable.add('N6-1se')
    refs = actions['references']
    meta = {}
    rows = []
    for e, key in enumerate(pop.keys):
        arrays, side = ledger.shard(key)
        need(side.get('window_id', key) == key, 'shard window id')
        Y, _ = top1(arrays)
        s0, swaps, dels, kind, o, i = window_actions(arrays, pop.L[e])
        need(Y[s0].tobytes() == np.asarray(S0[e], dtype=np.float64).tobytes(), 'sealed S0 differs from ledger S0 Top-1')
        meta[key] = (s0, swaps, dels)
        corr = S0[e] - Cm[e]
        if N6['acted'][e]:
            need(np.array_equal(N6['output'][e], Cm[e] - N6['ungated_step'][e]), 'N6 output is not C-med - ungated step')
        if S['acted'][e]:
            j = int(S['ungated_row'][e])
            need(j in set(swaps.tolist()), 'S action is not a swap of the window')
            need(np.array_equal(S['output'][e], Y[j] - corr), 'S output is not C-med + swap - S0')
        row = {'key': key, 'city': pop.city[e], 'vehicle_day': pop.vday[e], 'vehicle': pop.vehicle[e],
               'date': pop.date[e], 'recording': pop.recording[e], 's_acted': bool(S['acted'][e]),
               'arms': {'S0': 'S0', 'C-med': 'C-med', 'M1': 'M1', 'M2': 'M2',
                        'N6': 'N6', 'S': 'b:%d' % int(S['ungated_row'][e]) if S['acted'][e] else 'C-med'}}
        for arm, act in (('W-N6-system', 'n6u'), ('W-N6-recording', 'n6u')):
            row['arms'][arm] = act if e in sel[arm] else 'C-med'
        for arm in ('W-S-system', 'W-S-recording'):
            row['arms'][arm] = 'b:%d' % int(S['ungated_row'][e]) if e in sel[arm] else 'C-med'
            if e in sel[arm]:
                need(int(S['ungated_row'][e]) in set(swaps.tolist()), 'W-S pick without an ungated swap')
        menu = []
        if S['acted'][e]:
            menu = ['b:%d' % int(j) for j in np.asarray(a_s['menus'][e], dtype=np.int64)]
            need(bool(a_s['acted'][e]) and set(int(j) for j in a_s['menus'][e]) <= set(swaps.tolist()),
                 'A-S menu is not a set of window swaps')
        row['s_menu'] = menu
        row['p_del'] = None
        pd = refs['P_del']
        if pd['acted'][e]:
            slot = int(pd['slot'][e])
            hit = [int(j) for j in dels if int(o[j]) == slot]          # v02: ledger o_slot is the slot (1..14)
            need(len(hit) == 1 and len(dels) == K, 'P_del slot is not one ledger deletion of a 14-slot window')
            row['p_del'] = {'action': 'a:%d' % hit[0], 'menu': ['a:%d' % int(j) for j in dels]}
        row['g_direct'] = None
        g = refs['G_direct']
        if g['acted'][e]:
            j = swap_of(pop, e, g, swaps, o, i)
            same = [int(c) for c in swaps if int(o[c]) == int(o[j])]
            dl = [int(c) for c in dels if int(o[c]) == int(o[j])]
            need(len(dl) == 1, 'G_direct slot has no unique deletion')
            row['g_direct'] = {'action': 'a:%d' % j, 'same_slot_swaps': ['a:%d' % c for c in same],
                               'deletion': 'a:%d' % dl[0]}
        rows.append(row)
    return rows, unavailable, meta


def swap_of(pop, e, ref, swaps, o, i):
    """Ledger index of a sealed swap reference: feature_row - row_off = position among the window's swaps; the ledger
    o_slot is the slot number itself (1..14, slot 0 = target; load_heldout.py checks o = repeat(1..K, L)) and must
    equal the registered slot, and the candidate index must agree.  (v02; v01 wrongly expected slot - 1.)"""
    w = int(pop.widx[e])
    need(w >= 0, 'swap reference on a non-replaceable window')
    pos = int(ref['feature_row'][e]) - int(pop.row_off[w])
    need(0 <= pos < len(swaps), 'swap reference outside the window rows')
    j = int(swaps[pos])
    need(int(o[j]) == int(ref['slot'][e]) and int(i[j]) == int(ref['candidate_index'][e]),
         'swap reference slot/candidate differs from the ledger')
    return j


class Acts:
    """cl162 core.Actions-compatible object for report.py (kind, g, row, o, score, pred)."""

    def __init__(self, pop, ref, kind):
        self.kind = kind
        self.g = np.asarray(ref['acted'], dtype=bool).copy()
        self.row = np.where(self.g, np.asarray(ref['feature_row'], dtype=np.int64), -1)
        self.o = np.where(self.g, np.asarray(ref['slot'], dtype=np.int64), 0)
        self.score = np.asarray(ref['score'], dtype=np.float64)
        self.pred = np.where(self.g, self.score, np.nan)
        if kind == 'swap':
            on = np.flatnonzero(self.g)
            need(bool(np.all(pop.repl[on])), 'swap reference on a non-replaceable window')
            need(bool(np.all((self.row[on] >= pop.row_off[pop.widx[on]]) &
                             (self.row[on] < pop.row_off[pop.widx[on]] + pop.n_rows[pop.widx[on]]))),
                 'swap reference row outside its window')


# ---------------------------------------------------------------------------------------------------- pass P1
def mode_ade(arrays, y):
    """Per-mode ADE (n, 6) in mm over the 30 scoring frames."""
    xy = np.asarray(arrays['traj'][:, :, :SCORE_FRAMES, :2], dtype=np.float64)
    return 1000.0 * np.linalg.norm(xy - y[None, None], axis=-1).sum(axis=-1) / SCORE_FRAMES


def metrics(arrays, y):
    """(top1, pw, min6) losses of every ledger action, mm.  pw = sum_k p_k ADE_k / sum_k p_k (plan D2)."""
    per = mode_ade(arrays, y)
    p = np.asarray(arrays['probs'], dtype=np.float64)
    k = np.argmax(p, axis=1)
    top = per[np.arange(len(k)), k]
    pw = (per * p).sum(axis=1) / p.sum(axis=1)
    return np.stack([top, pw, per.min(axis=1)])


def label_system(pop, s_index, actions, ledger, meta, prelabel_rows, y_all, valid):
    """Losses of one system.  Returns (labels {key: {aid: loss}}, arm arrays, lab slices) - windows whose label is
    invalid (mask mismatch) get NaN losses everywhere, so every dependent quantity becomes NA (2.1, 12:19 ruling)."""
    n = pop.n
    S0, Cm = actions['S0'], actions['C_med']
    arm_src = {'S0': S0, 'C-med': Cm, 'M1': actions['M1']['output'], 'M2': actions['M2']['output'],
               'N6': actions['N6']['output']}
    if actions.get('N6_1se') is not None:
        arm_src['N6-1se'] = actions['N6_1se']['output']
    labels = {}
    arms = {name: np.full(n, np.nan) for name in ('S0', 'C-med', 'M1', 'M2', 'N6', 'S', 'N6-1se', 'n6u')}
    D = np.full((3, pop.n_oi), np.nan)
    G = np.full((3, K * pop.n_repl), np.nan)
    JS0 = np.full((3, n), np.nan)
    for e, key in enumerate(pop.keys):
        row = prelabel_rows[e]
        s0, swaps, dels = meta[key]
        if not valid[e]:
            labels[key] = {aid: math.nan for aid in needed_ids(row)}
            for name in arms:
                arms[name][e] = math.nan
            continue
        y = y_all[e]
        arrays, _ = ledger.shard(key)
        Y, _ = top1(arrays)
        m = metrics(arrays, y)
        corr = S0[e] - Cm[e]
        JS0[:, e] = m[:, s0]
        w = int(pop.widx[e])
        if w >= 0:
            a = int(pop.row_off[w])
            D[:, a:a + len(swaps)] = m[:, s0][:, None] - m[:, swaps]
            if len(dels) == K:
                G[:, w * K:(w + 1) * K] = m[:, s0][:, None] - m[:, dels]
        out = {}
        for aid in needed_ids(row):
            if aid == 'N6-1se' and aid not in arm_src:
                continue
            if aid in arm_src:
                out[aid] = float(ade_mm(arm_src[aid][e], y))
            elif aid == 'n6u':
                out[aid] = float(ade_mm(Cm[e] - actions['N6']['ungated_step'][e], y))
            elif aid.startswith('b:'):
                out[aid] = float(ade_mm(Y[int(aid[2:])] - corr, y))
            elif aid.startswith('a:'):
                out[aid] = float(m[0, int(aid[2:])])
            else:
                raise Refused('unknown action identity')
        labels[key] = out
        for name in ('S0', 'C-med', 'M1', 'M2', 'N6'):
            arms[name][e] = out[name]
        arms['S'][e] = out[row['arms']['S']]
        arms['n6u'][e] = out['n6u']
        if 'N6-1se' in arm_src:
            arms['N6-1se'][e] = out['N6-1se']
    return labels, arms, {'D': D, 'Gdel': G, 'JS0': JS0}


def needed_ids(row):
    ids = {'S0', 'C-med', 'M1', 'M2', 'N6', 'n6u', 'N6-1se'}
    ids.update(row['arms'].values())
    ids.update(row['s_menu'])
    if row['p_del']:
        ids.add(row['p_del']['action'])
        ids.update(row['p_del']['menu'])
    if row['g_direct']:
        ids.add(row['g_direct']['action'])
        ids.update(row['g_direct']['same_slot_swaps'])
        ids.add(row['g_direct']['deletion'])
    return ids
