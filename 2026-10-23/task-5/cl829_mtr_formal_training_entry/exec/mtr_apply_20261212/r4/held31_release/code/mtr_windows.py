"""MTR windows for the label-free apply step: grouping, 31-slot features and H_cv geometry from the MTR inputs, one ledger pass per seed.

Counterpart of AutoBot's load_heldout.py (CL999A) with MTR's inputs.  No fold is read or assigned.  The feature functions are the
blind fit's own copy (cl162.features_v1 with K = 31); nothing here opens a label."""
import json
import os
import pickle
from pathlib import Path

import numpy as np

KINDS = {'S0': 0, 'D': 1, 'R': 2}
S0S_NAMES = ['s0_prob_mode%d' % k for k in range(6)] + ['s0_top1_minus_second_prob'] + \
    ['s0_top1_%s_at_%ds_m' % (c, s) for s in (1, 2, 3) for c in ('x', 'y')] + ['s0_end_sd_x_m', 's0_end_sd_y_m']
ARRAYS = ('s0_obj_trajs', 's0_obj_trajs_mask', 'cand_obj_trajs', 'cand_obj_trajs_mask')


class Refused(Exception):
    pass


def need(condition, why):
    if not condition:
        raise Refused(why)


def fork_map(function, tasks, workers, scratch):
    """Order-keeping map over forked children that hand their results back through files in `scratch` (no shared-memory semaphores, which
    the read boundary forbids).  A child that fails stops the run."""
    tasks = list(tasks)
    if workers <= 1 or len(tasks) < 2:
        return [function(t) for t in tasks]
    children = []
    for k in range(min(workers, len(tasks))):
        path = Path(scratch) / ('part_%d_%d.bin' % (os.getpid(), k))
        pid = os.fork()
        if pid == 0:
            code = 1
            try:
                with path.open('xb') as f:
                    pickle.dump([function(t) for t in tasks[k::workers]], f, protocol=4)
                code = 0
            except BaseException as e:                                            # noqa: BLE001
                (Path(scratch) / (path.name + '.error')).write_text('%s: %s' % (type(e).__name__, e), encoding='utf-8')
            finally:
                os._exit(code)
        children.append((k, pid, path))
    status = [(k, os.waitpid(pid, 0)[1], path) for k, pid, path in children]
    for k, code, path in status:
        if code:
            error = path.with_name(path.name + '.error')
            raise Refused('worker %d: %s' % (k, error.read_text(encoding='utf-8') if error.exists() else 'status %d' % code))
    out = [None] * len(tasks)
    for k, _, path in status:
        with path.open('rb') as f:
            out[k::workers] = pickle.load(f)
        path.unlink()
    return out


def label_key(key):
    """The held-out label reader's window name (cl131.common.window_id)."""
    return '%s|%d|%s' % (key['recording_id'], key['anchor_us'], key['center_id'])


def load_inputs(FV, ST, directory, windows_sha):
    """WINDOWS.jsonl by digest; per window the manifest by digest -> meta and the digest of its history file."""
    d = Path(directory)
    raw = (d / 'WINDOWS.jsonl').read_bytes()
    need(ST.digest(raw) == windows_sha, 'input window list digest differs')
    out = {}
    for line in raw.decode('utf-8').splitlines():
        r = json.loads(line)
        wid = r['window_id']
        manifest = ST.json_verified(d / 'windows' / wid / 'INPUT.json', r['input_sha256'])
        need(len(manifest['windows']) == 1, 'one window per input manifest')
        item = manifest['windows'][0]
        meta = item['meta']
        need(item['sha256'] == r['history_sha256'] and item['file'] == 'history.npz' and meta['window_id'] == wid == ST.digest(ST.canonical(meta['window_key'])) and wid not in out,
             'input manifest identity: ' + wid)
        slots, cands = meta['slot_ids'], meta['cand_ids']
        occupied = [s for s in slots if s is not None]
        need(len(slots) == FV.K + 1 and slots[0] is not None and slots[:len(occupied)] == occupied and len(set(occupied + cands)) == len(occupied) + len(cands)
             and cands == sorted(cands, key=lambda s: s.encode('utf-8')) and (not cands or len(occupied) == FV.K + 1), 'slot or candidate list: ' + wid)
        out[wid] = dict(meta, history=str(d / 'windows' / wid / 'history.npz'), history_sha256=item['sha256'], N_w=len(occupied) - 1 + len(cands), L_w=len(cands))
    need(bool(out), 'empty input list')
    return out


def window_table(FV, ST, meta):
    """Features and H_cv geometry of one window in the order of the accepted table (features_v1.run)."""
    values = ST.npz_read(meta['history'], meta['history_sha256'])
    w = {k: values[k] for k in ARRAYS}
    n_cand = meta['L_w']
    need(w['s0_obj_trajs'].shape == (FV.K + 1, FV.PAST, 39) and w['s0_obj_trajs_mask'].shape == (FV.K + 1, FV.PAST)
         and w['cand_obj_trajs'].shape == (n_cand, FV.PAST, 39) and w['cand_obj_trajs_mask'].shape == (n_cand, FV.PAST), 'history array shapes: ' + meta['window_id'])
    FV.ego_precheck(w['s0_obj_trajs_mask'])
    v0 = float(np.hypot(*w['s0_obj_trajs'][0, FV.ANCHOR, 35:37].astype(np.float64)))
    if meta['N_w'] <= FV.K:
        return v0, None
    win = dict(w, slot_ids=meta['slot_ids'], cand_ids=meta['cand_ids'], N_w=meta['N_w'], L_w=n_cand)
    ft = FV.window_features(win)
    ck = FV.mechanical_checks(win, ft)
    need(ck['finite'] and ck['x_o_identical'] and ck['r_i_permutation'] and ck['s0_dist_nondecreasing'], 'mechanical feature check: ' + meta['window_id'])
    hv = FV.hcv_window(w['s0_obj_trajs'], w['s0_obj_trajs_mask'], w['cand_obj_trajs'], w['cand_obj_trajs_mask'])
    return v0, dict(x_oi=ft['x_oi'], x_o=ft['x_o'], o=ft['o'], i=ft['i'], r_i=ft['r_i'], m_o=np.array([np.nan if x is None else x for x in hv['m_o']]),
                    m_i=np.array([np.nan if x is None else x for x in hv['m_i']]))


class Windows:
    """Fold-free counterpart of cl162.core.Dev: what the first-round scorers and the apply functions read, in window_id byte order."""

    def __init__(self, PC, FV, ST, metas, attributes, workers, scratch):
        K = FV.K
        self.window_id = sorted(metas, key=lambda s: s.encode('utf-8'))
        self.n = len(self.window_id)
        self.metas = metas
        keys = {w: label_key(metas[w]['window_key']) for w in self.window_id}
        need(set(keys.values()) == set(attributes) and len(attributes) == self.n, 'window attributes and inputs cover different windows')
        self.rows = []
        for w in self.window_id:
            rec, day, city = attributes[keys[w]]
            need(rec == metas[w]['window_key']['recording_id'] and metas[w]['window_key']['center_id'] == 'ego', 'window attributes grouping: ' + w)
            self.rows.append(dict(window_id=w, label_key=keys[w], recording_id=rec, vehicle_day=day, city=city))
        self.L = np.array([metas[w]['L_w'] for w in self.window_id], dtype=np.int64)
        self.N = np.array([metas[w]['N_w'] for w in self.window_id], dtype=np.int64)
        self.repl = self.N > K
        need(np.array_equal(self.L > 0, self.repl), 'candidates outside a full window')
        tables = fork_map(lambda w: window_table(FV, ST, metas[w]), self.window_id, workers, scratch)
        self.v0 = np.array([t[0] for t in tables], dtype=np.float64)
        need(np.isfinite(self.v0).all(), 'non-finite ego speed')
        self.repl_eval = np.flatnonzero(self.repl).astype(np.int64)
        self.n_repl = len(self.repl_eval)
        self.widx = np.full(self.n, -1, dtype=np.int64)
        self.widx[self.repl_eval] = np.arange(self.n_repl)
        size = self.L[self.repl_eval]
        self.n_rows = K * size
        self.row_off = (np.cumsum(self.n_rows) - self.n_rows).astype(np.int64)
        self.cand_off = (np.cumsum(size) - size).astype(np.int64)
        self.n_oi, self.n_o = int(self.n_rows.sum()), K * self.n_repl
        self.row_window = np.repeat(np.arange(self.n_repl), self.n_rows)
        self.x_oi = np.empty((self.n_oi, len(FV.X_OI_NAMES)))
        self.x_o = np.empty((self.n_o, len(FV.X_O_NAMES)))
        self.row_o, self.row_i, self.row_r = (np.empty(self.n_oi, dtype=np.int64) for _ in range(3))
        self.m_o, self.m_i = np.empty((self.n_repl, K)), np.empty(int(size.sum()))
        for j, e in enumerate(self.repl_eval):
            t, a, c = tables[e][1], int(self.row_off[j]), int(self.cand_off[j])
            rows = slice(a, a + int(self.n_rows[j]))
            self.x_oi[rows], self.row_o[rows], self.row_i[rows], self.row_r[rows] = t['x_oi'], t['o'], t['i'], t['r_i'][t['i']]
            self.x_o[j * K:(j + 1) * K], self.m_o[j], self.m_i[c:c + int(size[j])] = t['x_o'], t['m_o'], t['m_i']
            tables[e] = None
        need(np.isfinite(self.x_oi).all() and np.isfinite(self.x_o).all(), 'non-finite feature value')
        self.hcv_s, self.hcv_row = PC.Dev._hcv(self)

    def context(self, FV):
        """F0 columns 1-21 on the replaceable windows, as the blind fit builds them."""
        pos = [FV.X_O_NAMES.index('ctx_' + nm) for nm in FV.CTX_NAMES]
        r = self.repl_eval
        return np.column_stack([self.x_o[self.widx[r] * FV.K][:, pos], self.N[r] / 100.0, self.L[r] / 100.0, self.v0[r]])


def f0_names(FV):
    return ['ctx_' + nm for nm in FV.CTX_NAMES] + ['N_w_div100', 'L_w_div100', 'ego_speed_t0_mps_cache_anchor'] + S0S_NAMES


class SeedLedger:
    """One seed's formal ledger over the same windows: header identity, action identities, Top-1 of every action, S0 summaries."""

    def __init__(self, LG, C, s0_summary, win, ref, seed, real, input_list_sha, cache_sha, workers, scratch):
        self.ledger = led = LG.Ledger(ref['index_dir'], ref['index_sha256'])
        h, m = led.header, led.header['model']
        need(h['packing'] == 'formal' and h['batch_size'] == 128 and m['seed'] == seed and m['float32_matmul_precision'] == 'highest' and h['scientific_ledger'] is real
             and h['input_list_sha256'] == input_list_sha and h['cache_sha256'] == cache_sha, 'ledger header: %d' % seed)
        self.order = [r['window_id'] for r in led.windows]
        rows = {r['window_id']: r for r in led.windows}
        need(sorted(rows, key=lambda s: s.encode('utf-8')) == win.window_id, 'ledger and inputs cover different windows: %d' % seed)
        self.actions = [rows[w]['actions'] for w in win.window_id]
        for e, w in enumerate(win.window_id):
            r, meta = rows[w], win.metas[w]
            need(r['key'] == meta['window_key'] and [s for s in r['slot_ids'] if s is not None] == [s for s in meta['slot_ids'] if s is not None]
                 and r['candidate_ids'] == meta['cand_ids'], 'ledger and input identities differ: ' + w)
            j = win.widx[e]
            swaps = [(a['slot'], a['candidate']) for a in self.actions[e] if a['kind'] == 'R']
            if j >= 0:
                a0 = int(win.row_off[j])
                a1 = a0 + int(win.n_rows[j])
                need(swaps == list(zip(win.row_o[a0:a1].tolist(), win.row_i[a0:a1].tolist())), 'swap order differs from the feature rows: ' + w)
            else:
                need(not swaps, 'swaps in a window that is not full: ' + w)

        def read(w):
            prediction = led.read_predictions(rows[w])
            traj, probs, top1 = prediction
            Y, best = C.top1_xy(traj, probs)
            need(np.array_equal(best, top1), 'Top-1: ' + w)
            return Y.astype(np.float32), s0_summary(traj[0], probs[0], prediction.kept[0])

        got = fork_map(read, win.window_id, workers, scratch)
        self.top1 = [g[0] for g in got]
        self.S0S = np.stack([g[1] for g in got])
        self.kind = [np.array([KINDS[a['kind']] for a in acts], dtype=np.int64) for acts in self.actions]
        self.Y0 = np.stack([t[0] for t in self.top1]).astype(np.float64)
        need(all(np.isfinite(t).all() for t in self.top1) and np.isfinite(self.S0S).all(), 'non-finite prediction: %d' % seed)

    def accessor(self, i):
        """actions.apply_system asks for six modes and their probabilities and takes the most probable one; the registered winner of MTR is the
        Top-1 of all 64 queries, so every mode is that trajectory and the first carries probability one."""
        y = self.top1[i]
        probs = np.zeros((len(y), 6), dtype=np.float32)
        probs[:, 0] = 1.0
        return self.kind[i], np.broadcast_to(y[:, None], (len(y), 6, 30, 2)), probs
