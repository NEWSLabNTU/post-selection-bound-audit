"""CL999A held-out label-free loader (supplement 01, ruling 1). New module; no bound module is changed.

Spec SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2 section 6.2 item 2: implement the held-out transform from its pure column
functions; no invented folds for new days.  The bound dev loader cl449.inputs.LabelFree reads a feature table that
the legacy CLI cl162.features_v1.run built with a dev folds file.  This module computes the same table from the
decision-time cache with the bound pure functions only:
  cl162.features_v1: window_features, mechanical_checks, hcv_window, ego_precheck, X_O_NAMES, CTX_NAMES, K;
  cl131: cache_build.cache_index / load_window, ledger._ledger_rows / load_shard, semantics.enumerate_actions,
         common.sha256_file / tools_sha256 (every CL131 reader keeps its closed-split path guard);
  cl162.core.Dev._hcv (called unchanged on the fold-free structure);
  cl240_core.top1_xy and cl244_core.s0_summary (S0 Top-1 and the S0 summaries, as LabelFree).
It never reads a folds file, never assigns a fold and carries no fold field.  Window grouping (recording, vehicle
day) comes from the cache metadata and must agree with the per-window attribute rows; the city comes only from those
rows (columns named as in the bound window-manifest template f4f7f0f5: window_id, recording_id, vehicle_day, city).
Apart from the feature table source and the absent fold steps, the checks are LabelFree's, in the same order.
"""
import csv
import io
import json
import os

import numpy as np

SPEC_KEYS = ('cache_dir', 'cache_header_sha256', 'cache_header_canonical_sha256', 'cache_windows_sha256',
             'ledger_dir', 'ledger_header_sha256', 'ledger_index_sha256', 'ledger_batch_size', 'split', 'tools_sha256',
             'checkpoint_sha256', 'checkpoint_filename', 'window_attributes_sha256')
ATTRIBUTE_COLUMNS = ('window_id', 'recording_id', 'vehicle_day', 'city')
UNRESOLVED = 'UNRESOLVED'
FOLD_TOKENS = ('fold',)
DEV_FIELDS_WITH_FOLDS = ('fold', 'day_fold', 'fold_days', 'fold_counts', 'feat_dir', 'manifest')


class HeldoutRefused(Exception):
    """A held-out input binding, schema, grouping or key-order failure (before any truth reader exists)."""


class HeldoutNonFinite(Exception):
    """A non-finite label-free required quantity."""


def need(cond, why):
    if not cond:
        raise HeldoutRefused(why)


def check_spec(spec):
    """Pure check of the loader input spec (no I/O): exact keys, no fold-related key or value."""
    need(isinstance(spec, dict), 'loader spec must be a mapping')
    for key, value in spec.items():
        need(not any(t in key.lower() for t in FOLD_TOKENS), 'fold-related key in the loader spec: %s' % key)
        if isinstance(value, str):
            need(not any(t in value.lower() for t in FOLD_TOKENS), 'fold-related value in the loader spec: %s' % key)
    need(tuple(sorted(spec)) == tuple(sorted(SPEC_KEYS)), 'loader spec keys')
    for key in ('cache_header_sha256', 'cache_header_canonical_sha256', 'cache_windows_sha256', 'ledger_header_sha256',
                'ledger_index_sha256', 'tools_sha256', 'checkpoint_sha256', 'window_attributes_sha256'):
        need(isinstance(spec[key], str) and len(spec[key]) == 64, 'loader spec digest %s' % key)
    need(os.path.isabs(spec['cache_dir']) and os.path.isabs(spec['ledger_dir']), 'loader spec paths must be absolute')
    return spec


def read_attributes(raw):
    """Per-window attribute rows (CSV bytes): {window_id: (recording_id, vehicle_day, city)}; any fold column refused."""
    text = raw.decode('utf-8')
    reader = csv.DictReader(io.StringIO(text, newline=''))
    header = reader.fieldnames or []
    need(not any(any(t in name.lower() for t in FOLD_TOKENS) for name in header), 'fold column in window attributes')
    need(all(name in header for name in ATTRIBUTE_COLUMNS), 'window attributes lack %s' % [
        c for c in ATTRIBUTE_COLUMNS if c not in header])
    rows = list(reader)
    if 'model' in header:
        rows = [r for r in rows if r['model'] == 'autobot']
    out = {}
    for r in rows:
        need(r['window_id'] not in out, 'window attributes: duplicate window %s' % r['window_id'])
        need(r['city'] and r['city'] != UNRESOLVED, 'window attributes: unresolved city for %s' % r['window_id'])
        out[r['window_id']] = (r['recording_id'], r['vehicle_day'], r['city'])
    return out


class HeldoutDev:
    """The attributes of cl162.core.Dev that the apply path reads, computed from the cache; no fold field."""

    def __init__(self, PC, FV, CB, cache_dir, crows, wids, metas):
        K = FV.K
        self.window_id = list(wids)
        need(self.window_id == sorted(self.window_id, key=lambda s: s.encode('utf-8')), 'window order')
        self.n = len(wids)
        ev = [metas[w] for w in wids]
        self.day_names = sorted({m['vehicle_day'] for m in ev}, key=lambda s: s.encode('utf-8'))
        self.rec_names = sorted({m['recording_id'] for m in ev}, key=lambda s: s.encode('utf-8'))
        dpos = {d: j for j, d in enumerate(self.day_names)}
        rpos = {r: j for j, r in enumerate(self.rec_names)}
        self.day = np.array([dpos[m['vehicle_day']] for m in ev], dtype=np.int64)
        self.rec = np.array([rpos[m['recording_id']] for m in ev], dtype=np.int64)
        self.rec_day = np.full(len(self.rec_names), -1, dtype=np.int64)
        for e in range(self.n):
            need(self.rec_day[self.rec[e]] in (-1, self.day[e]), 'recording in two vehicle-days')
            self.rec_day[self.rec[e]] = self.day[e]
        self.L = np.array([int(m['L_w']) for m in ev], dtype=np.int64)
        self.repl = np.array([int(m['N_w']) > K for m in ev], dtype=bool)
        self.v0 = np.array([float(m['ego_speed_t0_mps']) for m in ev], dtype=np.float64)
        self.rec_members = [[] for _ in self.rec_names]
        for e in range(self.n):
            self.rec_members[self.rec[e]].append(e)
        self.day_recs = [[] for _ in self.day_names]
        for r in range(len(self.rec_names)):
            self.day_recs[self.rec_day[r]].append(r)
        n_rec_day = np.array([len(self.day_recs[d]) for d in range(len(self.day_names))], dtype=np.float64)
        n_win_rec = np.array([len(m) for m in self.rec_members], dtype=np.float64)
        self.alpha = 1.0 / (len(self.day_names) * n_rec_day[self.day] * n_win_rec[self.rec])
        self.win_share = 1.0 / (n_rec_day[self.day] * n_win_rec[self.rec])
        # the feature table, in the CLI's order (replaceable windows in window order), from the bound pure functions
        repl_ids = [w for w in wids if int(metas[w]['N_w']) > K]
        self.n_repl = len(repl_ids)
        self.widx = np.full(self.n, -1, dtype=np.int64)
        pos = {w: e for e, w in enumerate(wids)}
        self.repl_eval = np.array([pos[w] for w in repl_ids], dtype=np.int64)
        self.widx[self.repl_eval] = np.arange(self.n_repl)
        Ls = np.array([int(metas[w]['L_w']) for w in repl_ids], dtype=np.int64)
        self.n_rows = K * Ls
        self.row_off = np.concatenate([[0], np.cumsum(self.n_rows)[:-1]]).astype(np.int64) if self.n_repl else \
            np.zeros(0, dtype=np.int64)
        self.cand_off = np.concatenate([[0], np.cumsum(Ls)[:-1]]).astype(np.int64) if self.n_repl else \
            np.zeros(0, dtype=np.int64)
        self.n_oi = int(self.n_rows.sum())
        self.n_o = K * self.n_repl
        self.row_window = np.repeat(np.arange(self.n_repl), self.n_rows)
        self.x_oi = np.empty((self.n_oi, len(FV.X_OI_NAMES)), dtype=np.float64)
        self.x_o = np.empty((self.n_o, len(FV.X_O_NAMES)), dtype=np.float64)
        self.row_o = np.empty(self.n_oi, dtype=np.int64)
        self.row_i = np.empty(self.n_oi, dtype=np.int64)
        self.m_o = np.empty((self.n_repl, K), dtype=np.float64)
        self.m_i = np.empty(int(Ls.sum()), dtype=np.float64)
        self.mechanical = {'x_o_identical': True, 'finite': True, 'r_i_permutation': True, 's0_nonmonotone': 0}
        # every window: verified read and the CLI's ego pre-check; replaceable windows: features and H_cv geometry
        j = -1
        for w in wids:
            meta = metas[w]
            _, arrays = CB.load_window(cache_dir, crows[w])
            FV.ego_precheck(arrays['s0_obj_trajs_mask'])
            if int(meta['N_w']) <= K:
                continue
            j += 1
            win = {k: arrays[k] for k in ('s0_obj_trajs', 's0_obj_trajs_mask', 'cand_obj_trajs', 'cand_obj_trajs_mask')}
            win.update(slot_ids=meta['slot_ids'], cand_ids=meta['cand_ids'], N_w=meta['N_w'], L_w=meta['L_w'])
            ft = FV.window_features(win)
            ck = FV.mechanical_checks(win, ft)
            need(ck['finite'] and ck['x_o_identical'] and ck['r_i_permutation'] and ck['s0_dist_nondecreasing'],
                 'mechanical feature check failed in %s' % w)
            a, n = int(self.row_off[j]), int(self.n_rows[j])
            self.x_oi[a:a + n] = ft['x_oi']
            self.x_o[j * K:(j + 1) * K] = ft['x_o']
            self.row_o[a:a + n] = ft['o']
            self.row_i[a:a + n] = ft['i']
            hv = FV.hcv_window(win['s0_obj_trajs'], win['s0_obj_trajs_mask'], win['cand_obj_trajs'],
                               win['cand_obj_trajs_mask'])
            self.m_o[j] = [np.nan if x is None else x for x in hv['m_o']]
            c = int(self.cand_off[j])
            self.m_i[c:c + int(Ls[j])] = [np.nan if x is None else x for x in hv['m_i']]
        self.hcv_s, self.hcv_row = PC.Dev._hcv(self)
        self.prox = self.m_o[self.row_window, self.row_o - 1] - self.m_i[self.cand_off[self.row_window] + self.row_i]
        if not (np.isfinite(self.x_oi).all() and np.isfinite(self.x_o).all()):
            raise HeldoutNonFinite('non-finite feature value')
        for name in DEV_FIELDS_WITH_FOLDS:
            need(not hasattr(self, name), 'fold-dependent field present: %s' % name)


class HeldoutInputs:
    """Held-out counterpart of cl449.inputs.LabelFree: same checks and outputs, feature table from HeldoutDev."""

    def __init__(self, PC, FV, L, CB, SEM, C, Q, common, spec, attributes_raw, allowed_splits):
        check_spec(spec)
        need(common.sha256_bytes(attributes_raw) == spec['window_attributes_sha256'], 'window attributes digest')
        attrs = read_attributes(attributes_raw)
        need(spec['split'] in allowed_splits, 'split %r is not authorized for this run' % spec['split'])
        # ---- cache identity and links
        cd = spec['cache_dir']
        need(common.sha256_file(os.path.join(cd, 'HEADER.json')) == spec['cache_header_sha256'], 'cache HEADER digest')
        need(common.sha256_file(os.path.join(cd, 'WINDOWS.jsonl')) == spec['cache_windows_sha256'], 'cache WINDOWS digest')
        cheader, crows = CB.cache_index(cd)
        need(common.sha256_json(cheader) == spec['cache_header_canonical_sha256'], 'cache header canonical digest')
        with open(common.guard_path(os.path.join(cd, 'WINDOWS.jsonl')), encoding='utf-8') as f:
            n_cache_lines = sum(1 for line in f if line.strip())
        need(n_cache_lines == len(crows), 'cache index lines')
        wids = sorted(crows, key=lambda s: s.encode('utf-8'))
        need(sorted(attrs, key=lambda s: s.encode('utf-8')) == wids, 'window attributes and cache windows differ')
        # ---- ledger identity
        ld = spec['ledger_dir']
        need(common.sha256_file(os.path.join(ld, 'HEADER.json')) == spec['ledger_header_sha256'], 'ledger HEADER digest')
        need(common.sha256_file(os.path.join(ld, 'LEDGER.jsonl')) == spec['ledger_index_sha256'], 'ledger index digest')
        lh = common.load_json(os.path.join(ld, 'HEADER.json'))
        mdl = lh['model']
        need(lh['split'] == spec['split'] and lh['store'] == 'full' and lh['version'] == 'cl131-ledger-1'
             and int(lh['batch_size']) == int(spec['ledger_batch_size'])
             and lh['tools_sha256'] == spec['tools_sha256'] == common.tools_sha256() == cheader['tools_sha256']
             and lh['cache_header_sha256'] == spec['cache_header_canonical_sha256']
             and mdl['checkpoint_sha256'] == spec['checkpoint_sha256']
             and os.path.basename(mdl['checkpoint_path']) == spec['checkpoint_filename']
             and mdl['matmul_precision'] == 'highest' and mdl['deterministic'] is True, 'ledger header identity')
        need(cheader['split'] == spec['split'], 'cache split')
        lrows = L._ledger_rows(ld)
        with open(common.guard_path(os.path.join(ld, 'LEDGER.jsonl')), encoding='utf-8') as f:
            n_lines = sum(1 for line in f if line.strip())
        need(n_lines == len(lrows) and sorted(lrows, key=lambda s: s.encode('utf-8')) == wids, 'ledger windows')
        # ---- per-window metadata (verified reads), grouping cross-checked with the attribute rows
        metas = {}
        for w in wids:
            row = crows[w]
            need(row['status'] == 'cached' and lrows[w]['cache_npz_sha256'] == row['npz_sha256'] and row.get('npz_file'),
                 'cache row %s' % w)
            meta, _ = CB.load_window(cd, dict(row, npz_file=None))
            need(common.sha256_file(os.path.join(cd, row['npz_file'])) == row['npz_sha256'], 'cache npz %s' % w)
            need(meta.get('window_id') == w and meta.get('status') == 'cached'
                 and int(meta['L_w']) == max(int(meta['N_w']) - C.K, 0)
                 and len(meta['slot_ids']) == C.K + 1 and meta['slot_ids'][0] is not None
                 and len(meta['cand_ids']) == int(meta['L_w']), 'cache meta %s' % w)
            need(attrs[w][0] == meta['recording_id'] and attrs[w][1] == meta['vehicle_day'],
                 'window attributes grouping differs from the cache for %s' % w)
            metas[w] = meta
        dev = HeldoutDev(PC, FV, CB, cd, crows, wids, metas)
        self.dev = dev
        if not np.all(np.isfinite(dev.v0)):
            raise HeldoutNonFinite('ego speed')
        Nw = np.array([int(metas[w]['N_w']) for w in wids], dtype=np.float64)
        self.rows = [{'window_id': w, 'recording_id': metas[w]['recording_id'], 'vehicle_day': metas[w]['vehicle_day'],
                      'city': attrs[w][2]} for w in wids]
        self.ledger_header = lh
        self.cache_header = cheader
        # ---- pass 1a (LabelFree text, unchanged in substance): shards, action keys, S0 Top-1, swap menus
        n = dev.n
        self.Y0 = np.empty((n, 30, 2)); self.S0S = np.empty((n, 15))
        self.TS0 = np.empty((n, 6, 60, 2), dtype=np.float32); self.PS0 = np.empty((n, 6), dtype=np.float32)
        self.YALL, self.KIND = {}, {}
        n_actions = 0
        for k, w in enumerate(dev.window_id):
            arrays, side = L.load_shard(ld, lrows[w])
            need(side['window_id'] == w and side['cache_npz_sha256'] == crows[w]['npz_sha256'], 'shard side %s' % w)
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            o = np.asarray(arrays['o_slot']).astype(np.int64); i = np.asarray(arrays['i_index']).astype(np.int64)
            traj, probs = arrays['traj'], arrays['probs']
            na = len(kind)
            need(na == int(lrows[w]['n_actions']) == int(side['n_actions']) and traj.shape == (na, 6, 60, 5)
                 and probs.shape == (na, 6) and len(o) == na and len(i) == na, 'shard shapes %s' % w)
            need(kind[0] == C.A_S0 and int(np.sum(kind == C.A_S0)) == 1, 'S0 row %s' % w)
            meta = metas[w]
            need(side['slot_ids'] == meta['slot_ids'] and side['cand_ids'] == meta['cand_ids'], 'shard identities %s' % w)
            want = SEM.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
            need([(int(a), int(b_), int(c)) for a, b_, c in zip(kind, o, i)] == [tuple(x) for x in want],
                 'action keys %s' % w)
            cands = side['cand_ids']
            need(cands == sorted(cands, key=lambda s: s.encode('utf-8')) and len(set(cands)) == len(cands),
                 'candidate order %s' % w)
            de = o[kind == C.A_DEL]
            need(bool(np.all(np.diff(de) > 0)) and (len(de) == 0 or (de[0] >= 1 and de[-1] <= C.K)), 'deletions %s' % w)
            s0 = 0
            if not np.all(np.isfinite(probs[s0])) or not np.all(np.isfinite(traj[s0][:, :30, :2])):
                raise HeldoutNonFinite('S0 prediction %s' % w)
            need(int(arrays['top1'][s0]) == int(np.argmax(np.asarray(probs[s0], dtype=np.float64))), 'S0 top1 %s' % w)
            yy, kk = C.top1_xy(traj[s0:s0 + 1], probs[s0:s0 + 1])
            Mk = np.asarray(traj[s0])[:, :30, :2].astype(np.float64)
            need(np.array_equal(yy[0], Mk[int(kk[0])]), 'S0 top1 trajectory %s' % w)
            self.Y0[k] = yy[0]
            self.S0S[k] = Q.s0_summary(traj[s0], probs[s0])
            self.TS0[k] = traj[s0][..., :2]
            self.PS0[k] = probs[s0]
            sw = kind == C.A_REP
            if dev.repl[k]:
                Lk = int(dev.L[k])
                need(Lk == len(cands) and Lk >= 1, 'swap menu size %s' % w)
                o_l, i_l = o[sw], i[sw]
                need(np.array_equal(o_l, np.repeat(np.arange(1, C.K + 1), Lk))
                     and np.array_equal(i_l, np.tile(np.arange(Lk), C.K)), 'swap order %s' % w)
                wi = int(dev.widx[k]); a0, M = int(dev.row_off[wi]), int(dev.n_rows[wi])
                need(M == C.K * Lk and np.array_equal(dev.row_o[a0:a0 + M], o_l)
                     and np.array_equal(dev.row_i[a0:a0 + M], i_l), 'feature rows vs swaps %s' % w)
                if not np.all(np.isfinite(traj[sw][:, :, :30, :2])) or not np.all(np.isfinite(probs[sw])):
                    raise HeldoutNonFinite('swap prediction %s' % w)
                Y, _ = C.top1_xy(traj, probs)
                need(np.array_equal(Y[s0], self.Y0[k]), 'S0 row of Y %s' % w)
                self.YALL[k], self.KIND[k] = Y, kind
                n_actions += na
            else:
                need(not sw.any(), 'swaps in a non-replaceable window %s' % w)
        if not (np.all(np.isfinite(self.Y0)) and np.all(np.isfinite(self.S0S))):
            raise HeldoutNonFinite('Y0 or S0 summaries')
        self.n_actions_kept = n_actions
        # ---- F0 on the replaceable rows (LabelFree column order)
        ctx_pos = [FV.X_O_NAMES.index('ctx_' + nm) for nm in FV.CTX_NAMES]
        r_idx = np.flatnonzero(dev.repl)
        ctx = np.stack([np.asarray(dev.x_o[int(dev.widx[k]) * C.K])[ctx_pos] for k in r_idx]) if len(r_idx) \
            else np.zeros((0, 18))
        Lw = dev.L.astype(np.float64)
        self.F0 = np.column_stack([ctx, Nw[r_idx] / 100.0, Lw[r_idx] / 100.0, dev.v0[r_idx], self.S0S[r_idx]])
        need(self.F0.shape == (len(r_idx), 36), 'F0 shape')
        if not np.all(np.isfinite(self.F0)):
            raise HeldoutNonFinite('F0')
        self.f0_names = ['ctx_' + nm for nm in FV.CTX_NAMES] + ['N_w_div100', 'L_w_div100',
                                                                 'ego_speed_t0_mps_cache_anchor'] + list(S0S_NAMES)
        self.r_idx = r_idx
        self.lrows = lrows


S0S_NAMES = ['s0_prob_mode%d' % k for k in range(6)] + ['s0_top1_minus_second_prob'] + \
    ['s0_top1_%s_at_%ds_m' % (c, s) for s in (1, 2, 3) for c in ('x', 'y')] + ['s0_end_sd_x_m', 's0_end_sd_y_m']


def check_f0_names(model, expected):
    """The handoff's F0 column order must equal the loader's, name by name."""
    need(list(expected) == list(model.f0_names), 'F0 column order differs from the handoff')
