"""CL449 blind final fit: label-free inputs (spec v0.2 section 1).  Everything here runs before any truth reader exists.

Minimal identity loader instead of load_env: SHA checks of the bound files, the registered fold rule, the dev index
(PC.Dev without hashing x_oi.npy, which this entry never opens), ledger / cache identities, cache links, every shard's
SHA (cl131.ledger.load_shard), action-key order, S0 Top-1 and the F0 table (cl245_run.features column order).
"""
import csv
import hashlib
import json
import os

import numpy as np

import cl240_core as C
import cl244_core as Q

N_FOLDS = 5
FEATURE_FILES_OPENED = ('MANIFEST.json', 'eval_windows.csv', 'windows_index.csv', 'index_oi.npy', 'hcv_m_o.npy',
                        'hcv_m_i.npy', 'x_o.npy', 'columns_v1_0.csv')
S0S_NAMES = ['s0_prob_mode%d' % k for k in range(6)] + ['s0_top1_minus_second_prob'] + \
    ['s0_top1_%s_at_%ds_m' % (c, s) for s in (1, 2, 3) for c in ('x', 'y')] + ['s0_end_sd_x_m', 's0_end_sd_y_m']


class InputRefused(Exception):
    """A label-free binding / schema / fold / key-order failure (before any truth reader)."""


class InputNonFinite(Exception):
    """A non-finite label-free required quantity (before any truth reader)."""


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def canonical_sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False,
                                     allow_nan=True).encode('utf-8')).hexdigest()


def need(cond):
    if not cond:
        raise InputRefused()


def check_file(path, want):
    need(os.path.isfile(path) and sha256_file(path) == want)


# ================================================================================================ folds (P:40,51; R:221)
def check_folds(folds_csv, dev):
    """Registered rule: within each city stratum order the days by SHA-256 of UTF-8 'selector-fold-v1|' + vehicle_day,
    folds 0..4 cyclically from 0; the table must agree with that rule and with the evaluation table."""
    with open(folds_csv, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    by = {}
    for r in rows:
        s = hashlib.sha256(('selector-fold-v1|' + r['vehicle_day']).encode('utf-8')).hexdigest()
        need(s == r['sha256'])
        by.setdefault(r['city_stratum'], []).append((s, r))
    for st, lst in by.items():
        for k, (s, r) in enumerate(sorted(lst, key=lambda t: t[0])):
            need(int(r['rank_in_stratum']) == k and int(r['fold']) == k % N_FOLDS)
    table = {r['vehicle_day']: (r['city_stratum'], int(r['fold'])) for r in rows}
    need(len(table) == len(rows))
    need(sorted(table) == sorted(dev.day_names))
    for d, nm in enumerate(dev.day_names):
        need(table[nm][1] == dev.day_fold[d] and table[nm][0] == dev.day_city[d])


def fold_counts(dev):
    out = []
    for a in range(N_FOLDS):
        m = dev.fold == a
        out.append((int(len(set(dev.day[m].tolist()))), int(len(set(dev.rec[m].tolist()))), int(m.sum()),
                    int((m & dev.repl).sum())))
    return out


def s0_summary(traj, probs, kept):
    """Plan v2 section 3.1, F0 columns 22-36 of MTR: the six kept probabilities in the returned order, not renormalized; the largest minus
    the second-largest of all 64 probabilities; x, y of the probability winner over all 64 at 1, 2 and 3 s; population standard deviation
    of the 3 s endpoints of the six kept trajectories."""
    p = np.asarray(probs, dtype=np.float64)
    t = np.asarray(traj, dtype=np.float64)[:, :30, :2]
    ordered = np.sort(p)[::-1]
    top = t[int(np.argmax(p))]
    return np.concatenate([p[kept], [ordered[0] - ordered[1]], np.concatenate([top[f] for f in Q.FRAMES_123]), t[kept][:, 29, :].std(axis=0)])


# ================================================================================================ the label-free stage
class LabelFree:
    """Bound label-free inputs of one MTR system, verified; arrays kept in memory for the fit."""

    def __init__(self, PC, FV, LG, HC, b, system):
        inp = b['inputs']
        fd = inp['features_dir']
        # ---- feature table: MANIFEST bound by SHA; every file this entry opens bound by the MANIFEST and the binding
        check_file(os.path.join(fd, 'MANIFEST.json'), inp['features_manifest_sha256'])
        with open(os.path.join(fd, 'MANIFEST.json'), encoding='utf-8') as f:
            man = json.load(f)
        for name in FEATURE_FILES_OPENED[1:]:
            need(name in man and inp['features_files'][name] == man[name]['sha256'])
            check_file(os.path.join(fd, name), man[name]['sha256'])
        check_file(inp['folds_csv'], inp['folds_csv_sha256'])
        dev = PC.Dev(fd, verify=False, load_x=False)
        self.dev = dev
        need(dev.window_id == sorted(dev.window_id, key=lambda s: s.encode('utf-8')))
        need(len(set(dev.window_id)) == dev.n)
        check_folds(inp['folds_csv'], dev)
        self.fold_counts = fold_counts(dev)
        need([list(x) for x in self.fold_counts] == [list(x) for x in b['expected_fold_counts']])
        if not np.all(np.isfinite(dev.v0)):
            raise InputNonFinite()
        with open(os.path.join(fd, 'eval_windows.csv'), newline='', encoding='utf-8') as f:
            ev = {r['window_id']: r for r in csv.DictReader(f)}
        Nw = np.array([int(ev[w]['N_w']) for w in dev.window_id], dtype=np.float64)
        # ---- history cache index (identities only; no history shard is opened) and the MTR input list
        check_file(os.path.join(inp['cache_dir'], 'INDEX.json'), inp['cache_index_sha256'])
        check_file(inp['input_list'], inp['input_list_sha256'])
        # ---- ledger identity: the reader checks header, window keys, action enumeration, batches and every shard digest it opens
        check_file(os.path.join(inp['ledger_dir'], 'HEADER.json'), inp['ledger_header_sha256'])
        try:
            cache = HC.load_cache_index(inp['cache_dir'], inp['cache_index_sha256'])
            ledger = LG.Ledger(inp['ledger_dir'], inp['ledger_index_sha256'])
        except (ValueError, KeyError):
            raise InputRefused()
        crows = {r['window_id']: r for r in cache['windows']}
        lrows = {r['window_id']: r for r in ledger.windows}
        lh = ledger.header
        need(sorted(crows) == sorted(dev.window_id) and sorted(lrows) == sorted(dev.window_id))
        need(lh['packing'] == 'formal' and int(lh['batch_size']) == int(inp['ledger_batch_size']) and lh['cache_sha256'] == inp['cache_index_sha256']
             and lh['input_list_sha256'] == inp['input_list_sha256'] and int(lh['model']['seed']) == int(system)
             and lh['model']['checkpoint_sha256'] == inp['checkpoint_sha256'] and lh['model']['run_id'] == inp['run_id']
             and lh['model']['float32_matmul_precision'] == 'highest' and lh['scientific_ledger'] is (b['mode'] == 'real'))
        self.ledger_header = lh
        self.cache_header = cache['bindings']
        # ---- every shard: identities, S0 Top-1 and summary, swap menus
        n = dev.n
        self.Y0 = np.empty((n, 30, 2))
        self.S0S = np.empty((n, 15))
        self.YALL, self.KIND = {}, {}
        n_actions = 0
        for k, w in enumerate(dev.window_id):
            row, ref = lrows[w], crows[w]
            need(row['key'] == ref['key'] and row['slot_ids'] == ref['slot_ids'] and row['candidate_ids'] == ref['candidate_ids']
                 and row['vehicle_day'] == ref['vehicle_day'] == ev[w]['vehicle_day'] and row['key']['recording_id'] == ev[w]['recording_id'])
            occupied = sum(x is not None for x in row['slot_ids']) - 1
            Lk = len(row['candidate_ids'])
            need(Lk == int(dev.L[k]) and occupied + Lk == int(Nw[k]) and Lk == max(int(Nw[k]) - C.K, 0))
            kind = np.array([{'S0': C.A_S0, 'D': C.A_DEL, 'R': C.A_REP}[a['kind']] for a in row['actions']], dtype=np.int64)
            o = np.array([a['slot'] for a in row['actions']], dtype=np.int64)
            i = np.array([a['candidate'] for a in row['actions']], dtype=np.int64)
            try:
                prediction = ledger.read_predictions(row)
            except ValueError as e:
                if 'nonfinite' in str(e):
                    raise InputNonFinite()
                raise InputRefused()
            traj, probs, top1 = prediction
            need(kind[0] == C.A_S0 and int(np.sum(kind == C.A_S0)) == 1)
            Y, best = C.top1_xy(traj, probs)
            need(np.array_equal(best, top1))
            self.Y0[k] = Y[0]
            self.S0S[k] = s0_summary(traj[0], probs[0], prediction.kept[0])
            sw = kind == C.A_REP
            if dev.repl[k]:
                o_l, i_l = o[sw], i[sw]
                need(Lk >= 1 and np.array_equal(o_l, np.repeat(np.arange(1, C.K + 1), Lk)) and np.array_equal(i_l, np.tile(np.arange(Lk), C.K)))
                wi = int(dev.widx[k])
                a0, M = int(dev.row_off[wi]), int(dev.n_rows[wi])
                need(M == C.K * Lk and np.array_equal(dev.row_o[a0:a0 + M], o_l) and np.array_equal(dev.row_i[a0:a0 + M], i_l))
                self.YALL[k], self.KIND[k] = Y, kind
                n_actions += len(kind)
            else:
                need(not sw.any())
        if not (np.all(np.isfinite(self.Y0)) and np.all(np.isfinite(self.S0S))):
            raise InputNonFinite()
        self.n_actions_kept = n_actions
        # ---- F0 on the replaceable rows (cl245_run.features 'rep' columns, same order)
        x_o = np.load(os.path.join(fd, 'x_o.npy'), mmap_mode='r')
        need(x_o.shape == (C.K * dev.n_repl, 43))
        ctx_pos = [FV.X_O_NAMES.index('ctx_' + nm) for nm in FV.CTX_NAMES]
        r_idx = np.flatnonzero(dev.repl)
        ctx = np.stack([np.asarray(x_o[int(dev.widx[k]) * C.K])[ctx_pos] for k in r_idx]) if len(r_idx) else np.zeros((0, 18))
        Lw = dev.L.astype(np.float64)
        self.F0 = np.column_stack([ctx, Nw[r_idx] / 100.0, Lw[r_idx] / 100.0, dev.v0[r_idx], self.S0S[r_idx]])
        need(self.F0.shape == (len(r_idx), 36))
        if not np.all(np.isfinite(self.F0)):
            raise InputNonFinite()
        self.f0_names = ['ctx_' + nm for nm in FV.CTX_NAMES] + ['N_w_div100', 'L_w_div100', 'ego_speed_t0_mps_cache_anchor'] \
            + S0S_NAMES
        self.r_idx = r_idx
