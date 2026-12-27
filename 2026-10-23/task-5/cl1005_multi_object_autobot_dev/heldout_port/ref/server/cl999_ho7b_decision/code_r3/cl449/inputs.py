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


# ================================================================================================ the label-free stage
class LabelFree:
    """Bound label-free inputs of one system, verified; arrays kept in memory for the fit."""

    def __init__(self, PC, FV, L, CB, common, b, system):
        from cl131 import semantics as SEM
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
        # ---- cache identity and links (WINDOWS.jsonl only; no window file is opened)
        cd = inp['cache_dir']
        check_file(os.path.join(cd, 'HEADER.json'), inp['cache_header_sha256'])
        check_file(os.path.join(cd, 'WINDOWS.jsonl'), inp['cache_windows_sha256'])
        cheader, crows = CB.cache_index(cd)
        need(canonical_sha(cheader) == inp['cache_header_canonical_sha256'])
        with open(os.path.join(cd, 'WINDOWS.jsonl'), encoding='utf-8') as f:
            n_cache_lines = sum(1 for line in f if line.strip())
        need(n_cache_lines == len(crows) and sorted(crows) == sorted(dev.window_id))
        # ---- ledger identity (header fields bound separately from the header byte hash)
        ld = inp['ledger_dir']
        check_file(os.path.join(ld, 'HEADER.json'), inp['ledger_header_sha256'])
        check_file(os.path.join(ld, 'LEDGER.jsonl'), inp['ledger_index_sha256'])
        with open(os.path.join(ld, 'HEADER.json'), encoding='utf-8') as f:
            lh = json.load(f)
        mdl = lh['model']
        need(lh['split'] == inp['split'] and lh['store'] == 'full' and lh['version'] == 'cl131-ledger-1'
             and int(lh['batch_size']) == int(inp['ledger_batch_size'])
             and lh['tools_sha256'] == inp['tools_sha256'] == common.tools_sha256() == cheader['tools_sha256']
             and lh['cache_header_sha256'] == inp['cache_header_canonical_sha256']
             and mdl['checkpoint_sha256'] == inp['checkpoint_sha256']
             and os.path.basename(mdl['checkpoint_path']) == inp['checkpoint_filename']
             and mdl['matmul_precision'] == 'highest' and mdl['deterministic'] is True)
        need(cheader['split'] == inp['split'])
        lrows = L._ledger_rows(ld)
        with open(os.path.join(ld, 'LEDGER.jsonl'), encoding='utf-8') as f:
            n_lines = sum(1 for line in f if line.strip())
        need(n_lines == len(lrows) and sorted(lrows) == dev.window_id)
        # cache payload identity (review finding 6): the referenced metadata (its SHA via cl131.cache_build.load_window)
        # and the referenced NPZ bytes (their SHA) of every window, then the metadata's identities
        metas = {}
        for k, w in enumerate(dev.window_id):
            row = crows[w]
            need(row['status'] == 'cached' and lrows[w]['cache_npz_sha256'] == row['npz_sha256'] and row.get('npz_file'))
            meta, _ = CB.load_window(cd, dict(row, npz_file=None))
            need(common.sha256_file(os.path.join(cd, row['npz_file'])) == row['npz_sha256'])
            need(meta.get('window_id') == w and meta.get('status') == 'cached' and int(meta['N_w']) == int(Nw[k])
                 and int(meta['L_w']) == int(dev.L[k]) and int(meta['L_w']) == max(int(meta['N_w']) - C.K, 0)
                 and len(meta['slot_ids']) == C.K + 1 and meta['slot_ids'][0] is not None
                 and len(meta['cand_ids']) == int(meta['L_w']))
            metas[w] = meta
        self.ledger_header = lh
        self.cache_header = cheader
        # ---- pass 1a: every shard (SHA-verified by load_shard), action keys, S0 Top-1, swap menus
        n = dev.n
        self.Y0 = np.empty((n, 30, 2)); self.S0S = np.empty((n, 15))
        self.TS0 = np.empty((n, 6, 60, 2), dtype=np.float32); self.PS0 = np.empty((n, 6), dtype=np.float32)
        self.YALL, self.KIND = {}, {}
        n_actions = 0
        for k, w in enumerate(dev.window_id):
            arrays, side = L.load_shard(ld, lrows[w])
            need(side['window_id'] == w and side['cache_npz_sha256'] == crows[w]['npz_sha256'])
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            o = np.asarray(arrays['o_slot']).astype(np.int64); i = np.asarray(arrays['i_index']).astype(np.int64)
            traj, probs = arrays['traj'], arrays['probs']
            na = len(kind)
            need(na == int(lrows[w]['n_actions']) == int(side['n_actions']) and traj.shape == (na, 6, 60, 5)
                 and probs.shape == (na, 6) and len(o) == na and len(i) == na)
            need(kind[0] == C.A_S0 and int(np.sum(kind == C.A_S0)) == 1)
            # physical identities: sidecar = verified cache metadata (null padding kept), and the action keys are exactly
            # the writer's enumeration (cl131.semantics.enumerate_actions) of those identities
            meta = metas[w]
            need(side['slot_ids'] == meta['slot_ids'] and side['cand_ids'] == meta['cand_ids'])
            want = SEM.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
            need([(int(a), int(b_), int(c)) for a, b_, c in zip(kind, o, i)] == [tuple(x) for x in want])
            cands = side['cand_ids']
            need(cands == sorted(cands, key=lambda s: s.encode('utf-8')) and len(set(cands)) == len(cands))
            de = o[kind == C.A_DEL]
            need(bool(np.all(np.diff(de) > 0)) and (len(de) == 0 or (de[0] >= 1 and de[-1] <= C.K)))
            s0 = 0
            if not np.all(np.isfinite(probs[s0])) or not np.all(np.isfinite(traj[s0][:, :30, :2])):
                raise InputNonFinite()
            need(int(arrays['top1'][s0]) == int(np.argmax(np.asarray(probs[s0], dtype=np.float64))))
            yy, kk = C.top1_xy(traj[s0:s0 + 1], probs[s0:s0 + 1])
            Mk = np.asarray(traj[s0])[:, :30, :2].astype(np.float64)
            need(np.array_equal(yy[0], Mk[int(kk[0])]))
            self.Y0[k] = yy[0]
            self.S0S[k] = Q.s0_summary(traj[s0], probs[s0])
            self.TS0[k] = traj[s0][..., :2]
            self.PS0[k] = probs[s0]
            sw = kind == C.A_REP
            if dev.repl[k]:
                Lk = int(dev.L[k])
                need(Lk == len(cands) and Lk >= 1)
                o_l, i_l = o[sw], i[sw]
                need(np.array_equal(o_l, np.repeat(np.arange(1, C.K + 1), Lk)) and np.array_equal(i_l, np.tile(np.arange(Lk), C.K)))
                wi = int(dev.widx[k]); a0, M = int(dev.row_off[wi]), int(dev.n_rows[wi])
                need(M == C.K * Lk and np.array_equal(dev.row_o[a0:a0 + M], o_l) and np.array_equal(dev.row_i[a0:a0 + M], i_l))
                # only the predictions the registered steps use must be finite: S0 (checked above) and the legal swaps;
                # a non-finite deletion-only prediction is never read (review finding 5)
                if not np.all(np.isfinite(traj[sw][:, :, :30, :2])) or not np.all(np.isfinite(probs[sw])):
                    raise InputNonFinite()
                Y, _ = C.top1_xy(traj, probs)
                need(np.array_equal(Y[s0], self.Y0[k]))
                self.YALL[k], self.KIND[k] = Y, kind
                n_actions += na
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
