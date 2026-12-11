"""CL739 v1.3: planted-signal derivation of POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05 (frozen, dcd7b4bc...), with
family 2 as amended by ADDENDUM_06 draft v0.2 (d61a8b9e...) section 1.

Label-free parts only: the planted surfaces f, f_g, f_n, f_del (addendum 05 s2 items 3, 6, 7), their sizes A and the
coefficients a_k (s2 item 4), the gate and the sign (s2 items 6, 7), the two permutation families (s2 items 1, 2 /
addendum 06 s1), the seed rule (s2 item 8 / addendum 06 s1), the in-memory derivation of a label table that was
already opened by the caller, and V (s4 item 1).  Nothing in this module opens, writes or lists a label file.

Row conventions (as cl162.core): x_oi row r of replaceable window w is r = row_off[w] + (o - 1) L_w + i, o = 1..14
(slot), i = 0..L_w-1 (candidate, ledger order); x_o / Gdel row of (w, o) is 14 w + o - 1.  Positions below are 0-based:
slot position p = o - 1.
"""
import hashlib
import json
import math
import os

import numpy as np

from . import core as C
from . import labels as LB
from .features_v1 import X_OI_NAMES, X_O_NAMES

ADDENDUM05_SHA256 = 'dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e'
ADDENDUM06_DRAFT_SHA256 = 'd61a8b9ef9bbf8431104cf7b812258443d7490132e9b1161822dcbcec601374f'
ADDENDUM06_FROZEN_SHA256 = '866ddea830b271cbc5ae1003dd87eb105aaba2e1ac1cad61e16dae095144a1dc'  # body = draft v0.2
DERIVATION_V1_2_SHA256 = 'ab928e378aa2b1aa989c7a99409555c1ee790e4c470e14bf8ffcad28213a609c'
DELTA_MM = 3.1852250056378315                      # addendum 05 s2 item 4 (= addendum 04 A19)
K = C.K
SEED_BASE = 739                                    # SeedSequence entropy prefix of every CL739 stream
STREAM_FAMILY1, STREAM_FAMILY2, STREAM_OLD05 = 1, 2, 5
ROLE_SLOT, ROLE_CAND = 0, 1
ROLES = ('slot', 'cand')

# addendum 05 s2 item 3: main form and deletion main form (coefficients of the CL162 synthetic formula, labels.PLANTED)
MAIN_COLS = ('hd05_dist_last', 'rank_ri_div_Nw', 'ho11_speed_last2', 'hi11_speed_last2')
MAIN_A = (30.0, -20.0, 15.0)
MAIN_HIST_B = -25.0                                # historical constant (stage 0 only: "historical uncentered formula")
DEL_COLS = ('ho05_dist_last', 'ho11_speed_last2')
DEL_A = (25.0, -10.0)
DEL_HIST_B = -20.0
GATE_COL = 'ctx_ego_speed_last2'                   # s2 item 6
GATE_P = 0.90
SIGN_PREFIX = 'planted-sign-v1|'                   # s2 item 7
NEG_K = 8                                          # negative control coefficient: a of the main form at 8 Delta

# addendum 05 s2 item 5 / item 6: the level grids (multiples of Delta)
GRIDS = {'main': (0, 2, 4, 8, 16), 'sparse': (4, 8, 16), 'neg': (8,), 'del': (0, 2, 4, 8)}
POLICY_FORMS = {'G_direct': ('main', 'sparse', 'neg'), 'P_del': ('del',)}
LADDERS = (('G_main', 'G_direct', 'main'), ('G_sparse', 'G_direct', 'sparse'), ('P_main', 'P_del', 'del'))

LEVEL0_FORM = {'G_direct': 'main', 'P_del': 'del'}  # the zero level (background only) is written as (main|del, 0)


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def a_valid(A):
    return A is not None and math.isfinite(A) and A > 0.0


# ================================================================================================ surfaces
class Surfaces:
    """The label-free planted surfaces, sizes and coefficients on one feature table (dev = cl162.core.Dev)."""

    def __init__(self, dev):
        self.dev = dev
        X = np.load(os.path.join(dev.feat_dir, 'x_oi.npy'), mmap_mode='r')
        XO = np.load(os.path.join(dev.feat_dir, 'x_o.npy'), mmap_mode='r')
        n_rows = [int(n) for n in dev.n_rows]
        # z: labels.py window-equal standardization (labels.make_synthetic: weights 1/n_rows per x_oi row, 1/14 per x_o row)
        w_oi = np.concatenate([np.full(n, 1.0 / n) for n in n_rows])
        w_o = np.full(dev.n_o, 1.0 / 14)
        z = [LB._z(np.asarray(X[:, X_OI_NAMES.index(c)], dtype=np.float64), w_oi) for c in MAIN_COLS]
        zo = [LB._z(np.asarray(XO[:, X_O_NAMES.index(c)], dtype=np.float64), w_o) for c in DEL_COLS]
        f_nc = MAIN_A[0] * np.tanh(z[0]) + MAIN_A[1] * z[1] + MAIN_A[2] * z[2] * (z[3] > 0)
        fd_nc = DEL_A[0] * np.tanh(zo[0]) + DEL_A[1] * zo[1]
        self.f_hist = f_nc + MAIN_HIST_B
        self.fdel_hist = fd_nc + DEL_HIST_B
        self.f = self._center(f_nc, dev.row_off, dev.n_rows)
        self.fdel = self._center(fd_nc, np.arange(dev.n_repl) * K, np.full(dev.n_repl, K))
        # gate: window value of ctx_ego_speed_last2 (an x_o column, constant over a window's 14 slot rows)
        gcol = X_O_NAMES.index(GATE_COL)
        g = np.asarray(XO[:, gcol], dtype=np.float64).reshape(dev.n_repl, K)
        if not np.array_equal(g, np.repeat(g[:, :1], K, axis=1)):
            raise RuntimeError('%s is not constant over the 14 slot rows of a window' % GATE_COL)
        self.gate_value = g[:, 0].copy()
        self.gate_q90, self.gate, self.gate_ties = gate_of(self.gate_value)
        # sign of the negative control
        self.window_id = [dev.window_id[dev.repl_eval[w]] for w in range(dev.n_repl)]
        self.sigma = np.array([sign_of(wid) for wid in self.window_id], dtype=np.float64)
        rw = dev.row_window
        self.f_g = np.where(self.gate[rw], self.f, 0.0)
        self.f_n = self.sigma[rw] * self.f
        # sizes and coefficients (s2 item 4); the negative control's coefficient is a_8 of the main form (s2 item 7)
        self.A = {'main': self.size_swap(self.f), 'sparse': self.size_swap(self.f_g), 'del': self.size_del(self.fdel)}
        self.coef = {}
        for form in ('main', 'sparse', 'del'):
            A = self.A[form]
            self.coef[form] = {k: (k * DELTA_MM / A if a_valid(A) else None) for k in GRIDS[form] if k > 0}
        a8 = self.coef['main'].get(NEG_K)
        self.coef['neg'] = {NEG_K: a8}
        self.A['neg_scaled'] = self.size_swap(a8 * self.f_n) if a8 is not None else None
        self.A['hist_main'] = self.size_swap(self.f_hist)
        self.A['hist_del'] = self.size_del(self.fdel_hist)

    @staticmethod
    def _center(v, starts, lens):
        out = np.empty_like(v)
        for a, n in zip(starts, lens):
            a, n = int(a), int(n)
            seg = v[a:a + n]
            out[a:a + n] = seg - math.fsum(seg.tolist()) / n
        return out

    def size_swap(self, m):
        """A(m): max(max_(o,i) m(w, o, i), 0) per evaluation window, zero-extended, three-level aggregation."""
        dev = self.dev
        mx = np.maximum.reduceat(np.asarray(m, dtype=np.float64), dev.row_off.astype(np.int64))
        vals = np.zeros(dev.n)
        vals[dev.repl_eval] = np.maximum(mx, 0.0)
        return C.agg3(dev, vals)['mean']

    def size_del(self, m):
        dev = self.dev
        mx = np.asarray(m, dtype=np.float64).reshape(dev.n_repl, K).max(axis=1)
        vals = np.zeros(dev.n)
        vals[dev.repl_eval] = np.maximum(mx, 0.0)
        return C.agg3(dev, vals)['mean']

    def surface(self, form):
        return {'main': self.f, 'sparse': self.f_g, 'neg': self.f_n, 'del': self.fdel}[form]

    def plant(self, form, k):
        """The planted component a_k * surface (float64), or None for the zero level.  Raises LadderNotRun when the
        form's A is not a positive finite number (s3 stage 0: that ladder is not run)."""
        if k == 0:
            return None
        if k not in GRIDS[form]:
            raise ValueError('level %r not in the %s grid %r' % (k, form, GRIDS[form]))
        a = self.coef[form].get(k)
        if a is None:
            raise LadderNotRun('A of the %s form is not a positive finite number' % form)
        return a * self.surface(form)

    def amplitude_record(self):
        return {'A': {k: v for k, v in self.A.items()}, 'a': {f: {str(k): v for k, v in c.items()} for f, c in self.coef.items()},
                'valid': {f: a_valid(self.A[f]) for f in ('main', 'sparse', 'del')},
                'gate': {'column': GATE_COL, 'p': GATE_P, 'q90': self.gate_q90, 'open_windows': int(self.gate.sum()),
                         'ties_at_q90': self.gate_ties, 'replaceable_windows': int(self.dev.n_repl)},
                'delta_mm': DELTA_MM}


class LadderNotRun(RuntimeError):
    pass


def gate_of(values):
    """s2 item 6: one value per replaceable window (window-equal); q = Hyndman-Fan type 7 quantile at 0.90
    (cl162.core.quantile7); open iff value > q (strictly).  Returns (q, open mask, number of values equal to q)."""
    v = np.asarray(values, dtype=np.float64)
    q = C.quantile7(np.sort(v), GATE_P)
    return q, v > q, int(np.sum(v == q))


def sign_of(window_id):
    """s2 item 7: last hex digit of SHA-256("planted-sign-v1|" + window_id); even -> +1, odd -> -1."""
    d = hashlib.sha256((SIGN_PREFIX + window_id).encode('utf-8')).hexdigest()[-1]
    return 1.0 if int(d, 16) % 2 == 0 else -1.0


# ================================================================================================ object table
class ObjectTable:
    """Slot / candidate object IDs of every replaceable window, recording-wise (label-free; built by
    cl162.object_ids from cache_v2 meta, or a synthetic stand-in).  Checked against the feature table."""

    def __init__(self, path, dev):
        with open(path, 'rb') as f:
            data = f.read()
        self.sha256 = sha256_bytes(data)
        obj = json.loads(data.decode('utf-8'))
        if obj.get('format') != 'cl739-object-ids-v1':
            raise RuntimeError('object-id table format %r' % obj.get('format'))
        self.source = obj['source']
        self.meta = {k: v for k, v in obj.items() if k != 'windows'}
        byid = {w['window_id']: w for w in obj['windows']}
        if len(byid) != len(obj['windows']):
            raise RuntimeError('object-id table: duplicate window_id')
        if set(byid) != set(dev.window_id):
            raise RuntimeError('object-id table windows differ from the feature table evaluation windows')
        self.windows = byid
        self.slot = []
        self.cand = []
        for w in range(dev.n_repl):
            e = int(dev.repl_eval[w])
            ent = byid[dev.window_id[e]]
            if ent['recording_id'] != dev.rec_names[dev.rec[e]]:
                raise RuntimeError('object-id table: recording of %s differs' % ent['window_id'])
            s, c = list(ent['slot_ids']), list(ent['cand_ids'])
            L = int(dev.n_rows[w] // K)
            if len(s) != K or len(c) != L:
                raise RuntimeError('object-id table: %s has %d slots / %d candidates, need 14 / %d'
                                   % (ent['window_id'], len(s), len(c), L))
            if len(set(s)) != K or len(set(c)) != L or any(not isinstance(x, str) or not x for x in s + c):
                raise RuntimeError('object-id table: %s has duplicate or empty object IDs within a role' % ent['window_id'])
            self.slot.append(s)
            self.cand.append(c)
        # per (recording index, role): the sorted (UTF-8 byte order) object IDs seen in that role in that recording
        self.rec_of_w = np.array([dev.rec[dev.repl_eval[w]] for w in range(dev.n_repl)], dtype=np.int64)
        self.objects = {}
        for r in range(len(dev.rec_names)):
            ws = np.flatnonzero(self.rec_of_w == r)
            for role, lists in ((ROLE_SLOT, self.slot), (ROLE_CAND, self.cand)):
                ids = sorted({x for w in ws for x in lists[w]}, key=lambda t: t.encode('utf-8'))
                self.objects[(r, role)] = ids

    def ids(self, w, role):
        return self.slot[w] if role == ROLE_SLOT else self.cand[w]


# ================================================================================================ permutations
def family1_window(w, draw, L):
    """Family 1 (s2 item 1): independent uniform slot row permutation pi (14) and candidate column permutation rho (L_w)
    of replaceable window w in draw `draw`; stream SeedSequence([739, 1, draw, w]), pi drawn first.  Draw 0 = identity.
    D'(w, p, i) = D(w, pi[p], rho[i])."""
    if draw == 0:
        return np.arange(K, dtype=np.int64), np.arange(L, dtype=np.int64)
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([SEED_BASE, STREAM_FAMILY1, int(draw), int(w)])))
    pi = rng.permutation(K).astype(np.int64)
    rho = rng.permutation(L).astype(np.int64)
    return pi, rho


def family2_successor(objs, draw, rec, role):
    """Family 2 (addendum 06 s1): one uniform random permutation sigma of the recording's objects of one role, stream
    SeedSequence([739, 2, draw, recording index, role]); sigma(objs[k]) = objs[p[k]] with p = rng.permutation(n).
    Draw 0 = identity."""
    n = len(objs)
    if draw == 0:
        return {o: o for o in objs}
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([SEED_BASE, STREAM_FAMILY2, int(draw), int(rec),
                                                                         int(role)])))
    p = rng.permutation(n)
    return {objs[k]: objs[int(p[k])] for k in range(n)}


def substitutes(ids, succ):
    """For each object of one role in one window: walk sigma from it to the first object of the same role present in
    the window (the object itself if it is a fixed point or its cycle holds no other present object)."""
    present = set(ids)
    out = []
    for o in ids:
        x = succ[o]
        while x not in present:
            x = succ[x]
        out.append(x)
    return out


class Permutations:
    """Per replaceable window (pi, rho) of one family and draw.  family 1 needs no object table; family 2 does."""

    def __init__(self, dev, family, draw, objects=None):
        if family not in (1, 2) or draw < 0:
            raise ValueError('family %r draw %r' % (family, draw))
        self.family, self.draw = family, int(draw)
        self.pi, self.rho = [], []
        if family == 1:
            for w in range(dev.n_repl):
                pi, rho = family1_window(w, draw, int(dev.n_rows[w] // K))
                self.pi.append(pi)
                self.rho.append(rho)
            return
        if objects is None:
            raise ValueError('family 2 needs the object-id table')
        succ = {}
        for (r, role), objs in objects.objects.items():
            succ[(r, role)] = family2_successor(objs, draw, r, role)
        self.subst = {ROLE_SLOT: [], ROLE_CAND: []}
        for w in range(dev.n_repl):
            r = int(objects.rec_of_w[w])
            maps = []
            for role in (ROLE_SLOT, ROLE_CAND):
                ids = objects.ids(w, role)
                sub = substitutes(ids, succ[(r, role)])
                self.subst[role].append(sub)
                pos = {x: j for j, x in enumerate(ids)}
                maps.append(np.array([pos[x] for x in sub], dtype=np.int64))
            self.pi.append(maps[0])
            self.rho.append(maps[1])

    def digest(self):
        b = bytearray()
        for pi, rho in zip(self.pi, self.rho):
            b += pi.astype('<i8').tobytes() + b'|' + rho.astype('<i8').tobytes() + b';'
        return sha256_bytes(bytes(b))

    def index_arrays(self, dev):
        """Global source rows: D'[:, :, r] = D[:, :, src_row[r]], Gdel'[:, :, q] = Gdel[:, :, src_o[q]]."""
        src_row = np.empty(dev.n_oi, dtype=np.int64)
        src_o = np.empty(dev.n_o, dtype=np.int64)
        for w in range(dev.n_repl):
            off, n = int(dev.row_off[w]), int(dev.n_rows[w])
            L = n // K
            pi, rho = self.pi[w], self.rho[w]
            src_row[off:off + n] = off + (pi[:, None] * L + rho[None, :]).reshape(-1)
            src_o[w * K:(w + 1) * K] = w * K + pi
        return src_row, src_o


# ================================================================================================ derivation
def derive(dev, lab, perms, policy, plant):
    """In-memory derived table (s2): every system and metric of D and Gdel is permuted by the same (pi, rho); the
    planted component is added to the Top-1 metric of the policy's own action table only (G_direct: D, P_del: Gdel),
    the same for the three systems; plant None (zero level) adds nothing.  JS0 and switch are window-level and are
    passed through unchanged (no component of s4 reads them).  Nothing is written to disk."""
    src_row, src_o = perms.index_arrays(dev)
    D = np.ascontiguousarray(lab['D'][:, :, src_row])
    G = np.ascontiguousarray(lab['Gdel'][:, :, src_o])
    if plant is not None:
        if policy == 'G_direct':
            if plant.shape != (dev.n_oi,):
                raise ValueError('swap plant shape')
            D[:, 0, :] = D[:, 0, :] + plant[None, :]
        elif policy == 'P_del':
            if plant.shape != (dev.n_o,):
                raise ValueError('deletion plant shape')
            G[:, 0, :] = G[:, 0, :] + plant[None, :]
        else:
            raise ValueError(policy)
    if not (np.isfinite(D).all() and np.isfinite(G).all()):
        raise RuntimeError('non-finite derived label')
    return {'header': lab['header'], 'D': D, 'Gdel': G, 'JS0': lab['JS0'], 'switch': lab['switch']}


# ================================================================================================ V
def window_planted(dev, acts, plant):
    """Per evaluation window: the planted component of the chosen action (0 when abstaining or plant is None)."""
    u = np.zeros(dev.n)
    if plant is None:
        return u
    on = np.flatnonzero(acts.g)
    if acts.kind == 'swap':
        u[on] = plant[acts.row[on]]
    else:
        u[on] = plant[dev.widx[on] * K + acts.o[on] - 1]
    return u


def V_of(dev, acts, plant):
    """s4 item 1: V = three-level aggregation over all evaluation windows (zero-extended, abstention 0)."""
    return C.agg3(dev, window_planted(dev, acts, plant))['mean']


def actions_from_csv(dev, path, kind):
    """Rebuild the action vectors (g, row / o) of one system from a run's actions CSV (cl162.run_pipeline.write_actions)."""
    import csv
    acts = C.Actions(dev, kind)
    pos = {w: e for e, w in enumerate(dev.window_id)}
    with open(path, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    if [r['window_id'] for r in rows] != dev.window_id:
        raise RuntimeError('actions file %s: window order' % path)
    for r in rows:
        if r['act'] != '1':
            continue
        e = pos[r['window_id']]
        w = int(dev.widx[e])
        o, i = int(r['o']), (int(r['i']) if r['i'] != '' else None)
        acts.g[e] = True
        acts.o[e] = o
        if kind == 'swap':
            L = int(dev.n_rows[w] // K)
            acts.row[e] = int(dev.row_off[w]) + (o - 1) * L + i
    return acts


# ================================================================================================ seed table
def seed_rule():
    return {'family1': 'per replaceable window widx w and draw j >= 1: numpy Generator(PCG64(SeedSequence([739, 1, j, w]))); '
                       'pi = rng.permutation(14) first, then rho = rng.permutation(L_w); draw 0 = identity',
            'family2': 'per draw j >= 1, recording index r (cl162.core.Dev.rec_names, UTF-8 byte order) and role '
                       '(0 slot, 1 candidate): Generator(PCG64(SeedSequence([739, 2, j, r, role]))); p = '
                       'rng.permutation(n) over the role\'s object IDs of the recording sorted by UTF-8 bytes; '
                       'sigma(obj[k]) = obj[p[k]]; draw 0 = identity',
            'old05_descriptive_only': 'stage 0 disclosure of the superseded addendum 05 construction: per draw j and '
                                      'recording r, Generator(PCG64(SeedSequence([739, 5, j, r]))).random((n, 2)) over '
                                      'the recording\'s object IDs of both roles (UTF-8 byte order) = (k1, k2)',
            'independent_of': 'policy, system, level, form (addendum 05 s2 item 8, addendum 06 s1)'}
