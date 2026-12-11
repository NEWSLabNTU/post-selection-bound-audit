"""CL307 adjudicator, part 2: port-phase comparisons, admission gates, native files, summary, faults, artifacts."""
import csv
import hashlib
import io
import json
import math
import os
import sys
import threading
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl307_adj as A  # noqa: E402
import cl307_env as ENV  # noqa: E402
import cl307_guard as G  # noqa: E402
from cl307_adj import bits, canon, rows_key, native_json_bytes, TAG, NOTE, FLAG, ARM_LABEL, PERM, SEEDS  # noqa: E402

def _native(raw):
    """Local Windows debugging only: text-mode writes add CR; on Linux this is the identity."""
    return raw.replace(b'\r\n', b'\n') if os.name == 'nt' else raw


CAND_F = ('grid', 'tau', 'U', 'rate', 'acted', 'S_size')


def mag_mm(p):
    return 1000.0 * np.linalg.norm(np.asarray(p, dtype=np.float64), axis=-1).mean(axis=-1)


def keyname(alpha):
    return repr(float(alpha))


def select_C(c):
    return min(c, key=lambda r: (-r['U'], r['lam'], -(r['alpha'] if r['alpha'] is not None else 0.0)))


def _kept(c, tol=1e-6):
    umax = max(r['U'] for r in c)
    return [r for r in c if umax - r['U'] <= tol]


def select_joint3(c):
    return min(_kept(c), key=lambda r: (r['lam'], -r['alpha'], r['rate'], r['grid']))


def select_step(c):
    return min(_kept(c), key=lambda r: (r['p'], -r['alpha'], r['rate'], r['grid']))


def select_n5(c):
    return min(_kept(c), key=lambda r: (r['b'], r['lam'], -r['alpha'], r['rate'], r['grid']))


def state(value, low, high, delta):
    if value is None or low is None or high is None or not all(math.isfinite(float(x)) for x in (value, low, high)):
        return None
    if low > 0:
        if value >= delta:
            return 'jia'
        return 'yi' if high >= delta else 'bing'
    return 'ding' if high < delta else 'wu'


def reading_endpoint(name, st, high):
    if st is None:
        return {'state': 'NA', 'reading': '无法判定'}
    text = (A.READ_W2 if name == 'W2' else A.READ_W)[st]
    if st == 'ding' and high < 0:
        text += ' N6 高于 S。' if name == 'W2' else ' 该策略比它的参照差。'
    return {'state': A.STATES[st], 'reading': text}


def reading_pair(name, row):
    lo, hi = row['low'], row['high']
    if not all(isinstance(x, float) and math.isfinite(x) for x in (row['point'], lo, hi)):
        return 'NA'
    if name == 'N6(F0)-M1':
        return ('在相同的出手窗口与步长下，层主轴方向的收益高于 r̂ 的完整方向' if lo > 0 else ('完整方向的收益更高' if hi < 0 else '未分出'))
    if name == 'M2-C-eval':
        return ('用供体窗口的预测照 N6 的规则走，相对 C-eval 是亏的' if hi < 0 else ('这个供体预测的策略相对 C-eval 有收益' if lo > 0 else '未分出'))
    return '只报点值与带，不设读法'


def estimate(values, draws, level):
    sm = values[draws].mean(axis=1)
    edge = (1.0 - level) / 2
    low, high = np.quantile(sm, (edge, 1.0 - edge), method='linear')
    return {'point': float(np.asarray(values, dtype=np.float64).mean()), 'low': float(low), 'high': float(high)}, sm


def deep_bits_equal(a, b):
    if isinstance(a, dict) and isinstance(b, dict):
        return sorted(a) == sorted(b) and all(deep_bits_equal(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(deep_bits_equal(x, y) for x, y in zip(a, b))
    if isinstance(a, float) or isinstance(b, float):
        try:
            return A.fbits(a) == A.fbits(b) and type(a) == type(b)
        except Exception:
            return False
    return a == b and type(a) == type(b)


class Phase:
    def __init__(self, adj, name, mode):
        self.adj, self.name, self.mode = adj, name, mode
        self.att = {}
        self.cur = None
        self.seed = None
        self.detected = None
        self.expect = None
        self.estimates = []
        self.frames = 0


class PortAdj:
    def __init__(self, adj):
        self.a = adj
        self.book = adj.book
        self.d = adj.ref_dev()
        self.ids = self.d['ids']
        self.n = self.d['n']
        self.r_idx = np.flatnonzero(self.d['repl'])
        self.results = {}                    # attempt -> seed -> arrays (observed, verified)
        self.params = {}
        self.checks = {}
        self.summary = {}
        self.file_ok = {}
        self.permit = {}
        self.wrk = []
        self.fc = {}

    # ------------------------------------------------------------------ generic
    def ref(self, seed):
        return self.a.REF['seed'][seed]

    def fold_for(self, att):
        f = self.d['fold']
        return PERM[f] if att == 'RELABEL' else f

    def C(self, cid, ok, scope='', detail=None):
        ph = self.ph
        cid = '%s:%s:%s:%s' % (ph.name, ph.cur, ph.seed, cid) if ph.seed is not None else '%s:%s:%s' % (ph.name, ph.cur, cid)
        if ph.mode == 'fault' and not ok and ph.expect and any(m in cid for m in ph.expect.get('match', ())):
            if ph.detected is None:
                ph.detected = {'check': cid, 'detail': detail or {}}
            else:
                ph.confirmations = getattr(ph, 'confirmations', []) + [{'check': cid, 'detail': detail or {}}]
            return self.book.add(cid, ok, ph.name, scope, detail, expected=True)
        if ph.mode == 'fault':
            ph.fault_checks = getattr(ph, 'fault_checks', 0) + 1
            if ok:
                return self.book.add(cid, ok, ph.name, scope, detail)
            return self.book.add(cid, ok, ph.name, scope + ' [fault replay: not the designated predicate]', detail)
        return self.book.add(cid, ok, ph.name, scope, detail)

    def B(self, cid, a, b, scope='', ids=None):
        ok, nd, first, why = bits(a, b)
        det = {'elements': int(np.asarray(a).size)} if ok else {'mismatches': nd, 'reason': why}
        if not ok and first is not None:
            shp = np.asarray(a).shape
            per = int(np.prod(shp[1:])) if len(shp) > 1 else 1
            det['first_row'] = int(first // per)
            det['first_component'] = int(first % per)
            if ids is not None and det['first_row'] < len(ids):
                det['first_scene'] = ids[det['first_row']]
        return self.C(cid, ok, scope, det)

    def obs_full(self):
        return self.ph.mode == 'fault' or self.ph.cur == 'RUN_1'

    # ------------------------------------------------------------------ phase driver
    def run_phase(self, name, mode, obs_fd, gate_fd, wrk_fd, ctl, expect=None):
        self.ph = Phase(self.a, name, mode)
        self.ph.expect = expect
        self.gate_fd = gate_fd
        self.ctl = ctl
        wrk_thread = None
        if wrk_fd is not None:
            def wr():
                while True:
                    m = A.read_json_msg(wrk_fd)
                    if m is None:
                        return
                    self.wrk.append(dict(m, phase=name))
            wrk_thread = threading.Thread(target=wr, daemon=True)
            wrk_thread.start()
        r = A.FrameReader(obs_fd)
        while True:
            fr = r.read()
            if fr is None:
                break
            nm, meta, arrays = fr
            self.ph.frames += 1
            try:
                self.handle(nm, meta, arrays)
            except Exception as e:
                tb = e.__traceback__
                while tb is not None and tb.tb_next is not None:
                    tb = tb.tb_next
                self.C('ADJ-INTERNAL:%s' % nm, False, 'adjudicator could not evaluate a frame',
                       {'type': type(e).__name__, 'line': tb.tb_lineno if tb else None})
                if self.gate_fd is not None and nm == 'GATE':
                    A.send_json(self.gate_fd, {'admit': False})
        if wrk_thread is not None:
            wrk_thread.join(timeout=5)
        return self.ph

    def handle(self, nm, meta, arrays):
        ph = self.ph
        if 'attempt' in meta and meta.get('attempt') is not None:
            ph.cur = meta['attempt']
        if 'seed' in meta:
            ph.seed = meta.get('seed')
        base = nm.split('#')[0]
        if ph.mode == 'clean' and not nm.endswith('#digest'):
            self.fc[(ph.cur, base)] = self.fc.get((ph.cur, base), 0) + 1
        fn = getattr(self, 'f_' + base.replace('-', '_'), None)
        if nm == 'GATE':
            return self.gate(meta)
        if nm == 'OBSERVER_ERROR':
            self.a.observer_errors.append(meta)
            return self.C('OBSERVER', False, 'observer raised; an observation is missing', {k: meta.get(k) for k in ('where', 'type', 'line')})
        if ph.mode == 'timing' and base not in ('timing_payload', 'seed_stats', 'manifest', 'import_closure'):
            return
        if fn is None:
            return
        if ph.mode == 'fault' and base not in tuple(ph.expect.get('handlers', ())) + ('manifest', 'import_closure'):
            return
        if nm.endswith('#digest'):
            return self.digest_frame(base, meta)
        return fn(meta, arrays)

    # ------------------------------------------------------------------ gates
    def gate(self, meta):
        ph = self.ph
        g = meta['gate']
        admit = True
        reason = 'ok'
        if ph.mode == 'fault' and ph.detected is not None:
            admit, reason = False, 'expected rejection identified: the fault replay ends here'
        elif self.book.first_failure is not None:
            admit, reason = False, 'first failure: %s' % self.book.first_failure['id']
        else:
            if g == 'attempt_start' and ph.mode == 'clean':
                att = meta.get('folder', '').replace('STAND-IN_', '')
                prev = {'RUN_2': 'RUN_1', 'RELABEL': 'RUN_2'}.get(att)
                if prev is not None:
                    admit = self.close_attempt(prev)
                    reason = 'attempt %s closed' % prev
            elif g in ('seed_start', 'before_SUMMARY_write') and ph.mode == 'clean':
                admit = self.verify_seed_files_pending()
            elif g == 'before_seed_writes':
                admit = self.permission_seed(ph.cur, ph.seed) if ph.mode == 'clean' else True
            elif g == 'before_CHECKS_write' and ph.mode == 'clean':
                admit = self.close_attempt('RELABEL') and self.relabel_predicates()
            admit = admit and self.book.first_failure is None
            if admit:
                self.ctl.send({'req': 'admit', 'phase': ph.name, 'gate': g, 'attempt': ph.cur, 'seed': ph.seed})
                rep = self.ctl.recv()
                admit = bool(rep and rep.get('admit'))
                if not admit:
                    reason = 'supervisor: %s' % (rep or {}).get('reason')
        self.a.L('gate %s %s %s %s admit=%s (%s)' % (ph.name, ph.cur, ph.seed, g, admit, reason[:80]))
        self.gates_log.append({'phase': ph.name, 'attempt': ph.cur, 'seed': ph.seed, 'gate': g, 'admit': admit, 'reason': reason})
        if self.gate_fd is not None:
            A.send_json(self.gate_fd, {'admit': admit})

    gates_log = []

    # ------------------------------------------------------------------ attempt-level frames
    def f_truth(self, meta, arrays):
        pm, pa = self.a.REF['population']
        refd = pm['future_digest']
        got = meta['per_id_sha256']
        ok = sorted(got) == sorted(refd) and all(got[w] == refd[w] for w in refd)
        bad = [w for w in refd if got.get(w) != refd[w]][:1]
        self.C('FUTURE-DIGEST', ok, 'complete canonical future digest per valid ID; membership', {'ids': len(refd), 'first_mismatch': bad[0] if bad else None})
        if 'future' in arrays:
            fp = pa['future_pos']
            fut = pa['future']
            where = {int(p): j for j, p in enumerate(fp)}
            exp = np.stack([fut[where[int(p)]] for p in self.d['pos']])
            self.B('FUTURE-ARRAY', arrays['future'], exp, 'future rows in final order (protected, RAM only)', self.ids)

    def f_final_table(self, meta, arrays):
        ph = self.ph
        att = ph.cur
        ids = meta['window_id']
        exp = self.ids
        ok = ids == exp
        det = {'n_observed': len(ids), 'n_expected': len(exp)}
        if not ok:
            missing = [w for w in exp if w not in set(ids)]
            det['first_missing_id'] = missing[0] if missing else None
            det['first_order_difference'] = next((i for i, (x, y) in enumerate(zip(ids, exp)) if x != y), None)
            if ph.mode == 'fault' and ph.expect and ph.expect.get('target'):
                det['target_missing'] = ph.expect['target'] in missing
                det['independent_superset_row_final'] = True
                det['independent_compact_index'] = exp.index(ph.expect['target']) if ph.expect['target'] in exp else None
        self.C('FINAL-SET-MEMBERSHIP-ORDER', ok, 'final set membership and stored-index order = independent census', det)
        if not ok:
            return
        self.C('CACHE-ROWS', meta['cache_ids_n'] == int(self.a.REF['population'][0]['counts']['cache_rows']), 'cache census count')
        if not arrays:
            return
        self.B('FOLD', arrays['fold'], self.fold_for(att).astype(np.int64), 'fold per final scene (RELABEL: permuted)', self.ids)
        self.B('V0', arrays['v0'], self.d['v0'], 'anchor speed v0', self.ids)
        self.B('L', arrays['L'], self.d['L'].astype(np.int64), 'L per final scene', self.ids)
        self.B('REPL', arrays['repl'], self.d['repl'], 'R flag', self.ids)
        self.B('SUPERSET-INDEX', arrays['superset_index'], self.d['sidx'].astype(np.int64), 'stored superset index', self.ids)
        ordn = np.arange(self.n, dtype=np.int64)
        self.C('DAY-REC-ORDINAL', bool(np.array_equal(arrays['day'], ordn) and np.array_equal(arrays['rec'], ordn)), 'WOMD day/rec = compact ordinal')
        self.B('POS', arrays['pos'], self.d['pos'].astype(np.int64), 'compact -> superset position (retained rows)')
        self.B('OFFSETS', arrays['offsets'], self.a.REF['population'][1]['offsets'].astype(np.int64), 'superset swap offsets (prefix of 14L over every cached scene)')
        pa = self.a.REF['population'][1]
        common = arrays['common']
        cnt = np.array([[int(pa['N'][p]) / 100.0, int(pa['L'][p]) / 100.0, float(pa['v0'][p])] for p in self.d['pos']])
        exp_c = np.column_stack((pa['ego'][self.d['pos']], cnt))
        self.B('COMMON-CSV', common, exp_c, 'CSV-derived shared scalars actually used (ego speed, path, N/100, L/100, v0)', self.ids)
        cp = {int(p): j for j, p in enumerate(pa['ctx_pos'])}
        exp_ctx = np.stack([pa['ctx'][cp[int(self.d['pos'][k])]] for k in self.r_idx])
        self.B('CTX-CSV', arrays['ctx'], exp_ctx, 'CSV-derived context columns actually used (every R)', [self.ids[k] for k in self.r_idx])

    def f_donor(self, meta, arrays):
        if 'donor' in arrays:
            first = self.a.REF['donors'][1]['first']
            self.B('DONOR-FIRST', arrays['donor'], first.astype(np.int64), 'first donor per final scene (attempt level)', self.ids)

    def f_shard_load(self, meta, arrays):
        ph = self.ph
        st = ph.att.setdefault(ph.cur, {}).setdefault(ph.seed, {}).setdefault('loads', [])
        st.append((meta['i'], meta['scenario_id'], meta['superset_index'], meta['file'], meta['index_sha256'], meta['actual_sha256']))

    def f_x_assembly(self, meta, arrays):
        S = self.ref(self.ph.seed)
        hm, ha = S['head']
        if 'rep' in arrays:
            self.B('X-ASSEMBLY-REP', arrays['rep'], ha['X'][self.r_idx], 'F0 rows gathered from the CSVs at X assembly = raw-derived F0', [self.ids[k] for k in self.r_idx])
            self.B('X-ASSEMBLY-S0', arrays['summary_rows'][self.r_idx], ha['X'][self.r_idx][:, 21:36], 'S0 summary rows at the CSV positions (R)', [self.ids[k] for k in self.r_idx])
            self.B('X-ASSEMBLY-POS', arrays['pos'], self.d['pos'].astype(np.int64), 'CSV positions used')

    def f_load_seed_digests(self, meta, arrays):
        ph = self.ph
        S = self.ref(ph.seed)
        hm, ha = S['head']
        loads = ph.att.get(ph.cur, {}).get(ph.seed, {}).get('loads', [])
        exp_pos = [int(p) for p in self.d['pos']]
        ok_pos = [x[0] for x in loads] == exp_pos
        shard = hm['shard_sha']
        ok_tuple = ok_pos and all(x[4] == shard[j] and x[5] == x[4] and x[1] == self.ids[j] and x[2] == int(self.d['sidx'][j])
                                  for j, x in enumerate(loads))
        self.C('SHARD-LOADS', ok_pos and ok_tuple, 'actual shard loads: retained positions in order, index tuple and actual member digest bound per load',
               {'loads': len(loads), 'expected': len(exp_pos), 'excluded_rows_unconsumed': int(self.a.REF['population'][0]['counts']['cv_excluded'])})
        md = hm['menu_digest']
        bad = [k for k in md if meta['menu_sha256'].get(k) != md[k]]
        self.C('MENU-DIGEST', not bad and sorted(meta['menu_sha256']) == sorted(md), 'full-axis Top-1 menu per R (canonical SHA)',
               {'menus': len(md), 'first_mismatch_scene': self.ids[int(bad[0])] if bad else None})
        aux = hm['M6k0_digest']
        bad = [k for k in aux if meta['M6k0'].get(k) != aux[k]]
        self.C('N4-MODES-K0', not bad, 'six S0 modes and k0 per R as received by N4', {'first_mismatch_scene': self.ids[int(bad[0])] if bad else None})
        offs = self.a.REF['population'][1]['offsets']
        bad = [k for k in meta['row_offset'] if meta['row_offset'][k] != int(offs[int(self.d['pos'][int(k)])])]
        self.C('ROW-OFFSET', not bad and len(meta['row_offset']) == len(self.r_idx), 'replacement offset per R = superset prefix', {'first_mismatch': bad[:1]})
        badk = []
        for k, dg in meta['kind_sha256'].items():
            q, Lw = 14, int(self.d['L'][int(k)])
            t = np.array([0] + [1] * q + [2] * (14 * Lw), dtype=np.int64)
            if canon(t) != dg:
                badk.append(k)
        self.C('ACTION-KIND', not badk, 'action kind axis per R (S0, deletions, swaps in stored order)', {'first_mismatch': badk[:1]})
        self.C('N-ACTIONS', int(meta['n_act']) == int(hm['n_actions_kept']), 'kept full-axis action rows')

    def f_load_seed(self, meta, arrays):
        if not arrays:
            return
        hm, ha = self.ref(self.ph.seed)['head']
        self.B('X', arrays['X'], ha['X'], 'F0 matrix incl. NaN placeholders at non-R', self.ids)
        self.B('Y0', arrays['Y0'], ha['Y0'], 'native S0 Top-1 (protected)', self.ids)
        self.B('E', arrays['E'], ha['E'], 'e = y0 - y (protected)', self.ids)
        self.B('S0-ADE', arrays['S0_ADE'], ha['S0_ADE'], 'native S0 ADE (mm)', self.ids)

    def f_score_ext_args(self, meta, arrays):
        ph = self.ph
        ok = meta['workers'] == int(self.a.cfg.get('expect_workers', 8)) and meta['chunk'] == 64 and meta['strict_tables'] is True and meta['n6_1se_units'] == 'scenario_units'
        if ph.mode == 'clean':
            ok = ok and meta['folds_run'] is None
        self.C('CORE-ARGS', ok, 'workers 8, chunk 64, strict tables, scenario units, all folds', {k: meta[k] for k in ('workers', 'chunk', 'folds_run', 'n6_1se_units')})
        if 'donor' in arrays:
            first = self.a.REF['donors'][1]['first'].astype(np.int64)
            ok, nd, fi, why = bits(arrays['donor'], first)
            det = {'mismatches': nd}
            if not ok and fi is not None:
                det['first_scene'] = self.ids[fi]
                det['observed_donor_id'] = self.ids[int(arrays['donor'][fi])] if arrays['donor'][fi] >= 0 else None
                det['independent_first_donor_id'] = self.ids[int(first[fi])] if first[fi] >= 0 else None
            self.C('CORE-DONOR', ok, 'donor array consumed by pass 2 and M2 = independent first-ranked donor', det)
            f = self.fold_for(ph.cur)
            for a in range(5):
                self.B('KEEP-%d' % a, arrays['keep%d' % a], ~np.isin(f, [a]), 'keep mask of outer fold %d' % a)

    def f_table(self, meta, arrays):
        if not arrays or not self.obs_full():
            return
        exp = self.ref(self.ph.seed)['table'][meta['key']][1]['values']
        self.B('CMED-%s' % meta['key'], arrays['values'], exp, 'C-med table lookup per scene (protected)', self.ids)

    def f_strata10(self, meta, arrays):
        if arrays and self.obs_full() and len(meta['key'].split('-')) <= 2:
            exp = self.ref(self.ph.seed)['table'][meta['key']][1]['strata10']
            self.B('P10-%s' % meta['key'], arrays['strata'], exp, 'P10 layer per scene', self.ids)

    def f_R_of(self, meta, arrays):
        if arrays and self.obs_full():
            self.B('R-%s' % meta['key'], arrays['R'], self.ref(self.ph.seed)['R_of'][meta['key']], 'residuals r_K (protected)', self.ids)

    def f_baseline(self, meta, arrays):
        if not arrays or not self.obs_full():
            return
        S = self.ref(self.ph.seed)
        hm, ha = S['head']
        f = self.d['fold']
        Etil = np.stack([S['table'][str(int(f[k]))][1]['values'][k] for k in range(self.n)])
        self.B('ROUT', arrays['Rout'], ha['Rout'], 'own-fold residual', self.ids)
        self.B('ETIL', arrays['Etil'], Etil, 'C-eval correction per scene', self.ids)
        self.B('GC', arrays['Gc'], ha['Gc'], 'C-eval gain Gc (mm)', self.ids)
        self.B('EXT-GAIN', arrays['ext_gain'], ha['ext_gain'], 'synthetic external C-train gain (mm)', self.ids)

    def f_ridge_fit(self, meta, arrays):
        if not self.obs_full():
            return
        hm, _ = self.ref(self.ph.seed)['head']
        k = '%s|%r' % (meta['key'], float(meta['alpha']))
        want = hm['fits_mask_digest'].get(k)
        self.C('RIDGE-TRAIN-%s' % k, want == meta['train_mask_sha256'], 'ridge training-set mask (model key, alpha)', {'n_train': meta['n_train']})

    def f_BASEB(self, meta, arrays):
        if arrays and self.obs_full():
            exp = self.ref(self.ph.seed)['BASEB'][(float(meta['alpha']), int(meta['a']))]
            self.B('BASEB-%r-%d' % (float(meta['alpha']), int(meta['a'])), arrays['P'], exp, 'ridge predictions BASEB (protected)', self.ids)

    def f_C_CG_cands(self, meta, arrays):
        if not self.obs_full():
            return
        cC, cG = meta['cC'], meta['cG']
        keysC = sorted((r['alpha'], r['lam']) for r in cC)
        keysG = sorted((r['alpha'], r['lam'], r['grid']) for r in cG)
        compl = len(cC) == 45 and len(set(keysC)) == 45 and len(cG) == 5 * 8 * 12 and len(set(keysG)) == 480
        self.C('SEL-C-%d' % meta['a'], compl and deep_bits_equal(select_C(cC), meta['chC']),
               'conditional selector check on the port C table (complete 5x9; max U, smaller lam, larger alpha)')
        self.C('SEL-CG-%d' % meta['a'], compl and deep_bits_equal(select_joint3(cG), meta['chG']),
               'conditional selector check on the port CG table (complete 5x8x12)')

    def f_SS(self, meta, arrays):
        if not arrays or not self.obs_full():
            return
        ref = self.ref(self.ph.seed)['SS'][meta['arm']]
        nm = meta['arm']
        for t, key in (('score', 'score'), ('j', 'j'), ('real', 'real')):
            got = arrays[t].reshape(200, -1)
            self.B('SS-%s-%s' % (nm, t), got, ref[key], 'pass-2 %s lanes, every R, all 200 (outer, alpha, lambda) lanes (own=S / donor)' % t)

    def f_S_cands(self, meta, arrays):
        if not self.obs_full():
            return
        nm, a = meta['arm'], int(meta['a'])
        rm, ra = self.ref(self.ph.seed)['S_arm'][nm]
        rc = rm['cands'][str(a)]
        fields = CAND_F + ('lam', 'alpha')
        self.C('S-TABLE-%s-%d' % (nm, a), rows_key(meta['cands'], fields) == rows_key(rc, fields),
               'complete candidate table (40 settings x 12 rows) = independent full replay', {'rows': len(meta['cands'])})
        chosen = {k: v for k, v in meta['chosen'].items() if k not in ('T', '_x')}
        refch = rm['per_fold'][a]['chosen']
        self.C('S-CHOICE-%s-%d' % (nm, a), rows_key([chosen], fields) == rows_key([refch], fields), 'chosen (alpha, lambda, tau, grid) = independent choice')
        pch = select_joint3(meta['cands'])
        self.C('S-SELECTOR-%s-%d' % (nm, a), rows_key([pch], fields) == rows_key([chosen], fields), 'conditional selector re-run on the port table')

    def f_S_outer(self, meta, arrays):
        if not arrays or not self.obs_full():
            return
        nm, a = meta['arm'], int(meta['a'])
        rm, ra = self.ref(self.ph.seed)['S_arm'][nm]
        ch = rm['per_fold'][a]['chosen']
        ss = self.ref(self.ph.seed)['SS'][nm]
        lane = (a * 5 + ALPHAS_IDX[float(ch['alpha'])]) * 8 + LAMS_IDX[float(ch['lam'])]
        s_, j_, u_ = ss['score'][lane], ss['j'][lane], ss['real'][lane]
        te = arrays['te']
        on = te[np.isfinite(s_[te]) & (s_[te] > ch['tau'])]
        self.B('S-OUTER-ON-%s-%d' % (nm, a), arrays['on'], on, 'outer test acted set with the independently obtained numeric tau')
        self.B('S-OUTER-LANE-%s-%d' % (nm, a), np.stack([arrays['s_lane'], arrays['u_lane']]), np.stack([s_, u_]), 'chosen-lane pre-gate scores and ungated realizations, every scene')
        self.B('S-OUTER-J-%s-%d' % (nm, a), arrays['j_lane'], j_, 'chosen-lane winners (pre-gate, also on abstention)')

    def f_N6_fit(self, meta, arrays):
        if not self.obs_full():
            return
        rm, ra = self.ref(self.ph.seed)['N6_fit'][meta['key']]
        ok = meta['layers'] == rm['layers'] and [A.fbits(x) for x in meta['m']] == [A.fbits(x) for x in rm['m']]
        self.C('N6-FIT-M-%s' % meta['key'], ok, 'N6 layers and median scale m per layer (compared in RAM)')
        if arrays:
            self.B('N6-FIT-V-%s' % meta['key'], arrays['V'], ra['V'], 'N6 axis per layer (protected)')

    def f_N4_probe(self, meta, arrays):
        if arrays and self.obs_full():
            hm, ha = self.ref(self.ph.seed)['head']
            self.B('N4-PROBE', arrays['u'], ha['N4_probe'], 'N4 projection at the fixed probe a=0, alpha=10, every R (protected)', [self.ids[k] for k in self.r_idx])

    def f_N6_field(self, meta, arrays):
        if arrays and self.obs_full():
            ref = self.ref(self.ph.seed)['N6_field'][(int(meta['a']), float(meta['alpha']))]
            for k in ('V', 'mk', 'has', 'ip'):
                self.B('N6-FIELD-%s-%d-%r' % (k, meta['a'], float(meta['alpha'])), arrays[k], ref[k], 'N6 lookup / signed inner product per R', [self.ids[j] for j in self.r_idx])

    def f_N_cands(self, meta, arrays):
        ph = self.ph
        arm, a = meta['arm'], int(meta['a'])
        cands = meta['cands']
        if arm == 'N6|F0':
            if ph.mode == 'clean' and ph.cur != 'RUN_1':
                return
            rm, ra = self.ref(ph.seed)['N6']
            rc = rm['cands'][str(a)]
            fields = CAND_F + ('alpha', 'p')
            got, exp = rows_key(cands, fields), rows_key(rc, fields)
            ok = got == exp
            det = {'rows': len(cands)}
            if not ok:
                diff = [i for i, (x, y) in enumerate(zip(got, exp)) if x != y]
                det['first_row'] = diff[0] if diff else min(len(got), len(exp))
                det['first_field'] = next((fields[j] for j in range(len(fields)) if diff and got[diff[0]][j] != exp[diff[0]][j]), None)
            self.C('N6-TABLE-%d' % a, ok, 'complete N6 grid (5 alpha x 7 kappa x 12) from scratch = port table', det)
            ch = {k: v for k, v in meta['chosen'].items() if k != 'T'}
            self.C('N6-CHOICE-%d' % a, rows_key([ch], fields) == rows_key([rm['per_fold'][a]['chosen']], fields), 'N6 choice derived from scratch')
            return
        if ph.mode != 'clean' or ph.cur != 'RUN_1':
            return
        nm = arm.split('|')[0]
        if nm == 'N5':
            keys = sorted((r['alpha'], r['lam'], r['b'], r['grid']) for r in cands)
            compl = len(keys) == 5 * 8 * 8 * 12 and len(set(keys)) == len(keys)
            pch = select_n5(cands)
        else:
            keys = sorted((r['alpha'], r['p'], r['grid']) for r in cands)
            compl = len(keys) == 5 * 8 * 12 and len(set(keys)) == len(keys)
            pch = select_step(cands)
        chosen = {k: v for k, v in meta['chosen'].items()}
        self.C('SEL-%s-%d' % (nm, a), compl and all(chosen.get(k) == v for k, v in pch.items()),
               'conditional selector check on the complete port %s table' % nm)

    def f_N_outer(self, meta, arrays):
        ph = self.ph
        if not arrays or ph.cur != 'RUN_1':
            return
        arm, a = meta['arm'], int(meta['a'])
        gi, ga = arrays['gi'], arrays['ga']
        self.C('ZERO-OFF-%s-%d' % (arm, a), bool(np.all(bitsz(gi[~ga]))), 'exact +0.0 increment off support (outer)')
        if arm == 'N6|F0':
            rm, ra = self.ref(ph.seed)['N6']
            te = np.flatnonzero((self.d['fold'] == a) & self.d['repl'])
            self.B('N6-OUTER-INC-%d' % a, gi, ra['inc'][te], 'N6 outer increments')
            self.B('N6-OUTER-ACT-%d' % a, ga, ra['act'][te], 'N6 outer acts')
            ch = rm['per_fold'][a]['chosen']
            F = self.ref(ph.seed)['N6_field'][(a, float(ch['alpha']))]
            pr = np.full(self.n, -1, dtype=np.int64)
            pr[self.r_idx] = np.arange(len(self.r_idx))
            pte = pr[te]
            ip = F['ip'][pte]
            ok = F['has'][pte] & (ip != 0)
            c = (ch['p'] * F['mk'][pte] / 1000.0 * np.sign(ip))[:, None, None] * F['V'][pte]
            self.B('N6-OUTER-C-%d' % a, arrays['c'], np.where(ok[:, None, None], c, 0.0), 'N6 outer correction (protected)')
            self.B('N6-OUTER-SC-%d' % a, arrays['sc'], np.where(ok, np.abs(ip), np.nan), 'N6 outer score with explicit absence')

    def f_N6_1se(self, meta, arrays):
        if not self.obs_full():
            return
        a = int(meta['a'])
        rm, ra = self.ref(self.ph.seed)['N6-1se']
        n6m, _ = self.ref(self.ph.seed)['N6']
        fields = CAND_F + ('alpha', 'p')
        ch6 = n6m['per_fold'][a]['chosen']
        rows = [c for c in n6m['cands'][str(a)] if c['alpha'] == ch6['alpha'] and c['p'] == ch6['p']]
        self.C('N61SE-ROWS-%d' % a, rows_key(meta['rows'], fields) == rows_key(rows, fields) and len(rows) == 12, 'the 12 rows at N6 (alpha*, kappa*)')
        if arrays:
            self.B('N61SE-Z-%d' % a, arrays['z'], ra['z%d' % a], 'held-out N6 increment vector at the selected row, zeros included', self.ids)
            self.B('N61SE-KEEP-%d' % a, arrays['keep'], ~np.isin(self.fold_for(self.ph.cur), [a]), 'ordered support (keep)', self.ids)
        rp = rm['per_fold'][a]['chosen']
        self.C('N61SE-SE-%d' % a, A.fbits(meta['se']) == A.fbits(rp['SE']) and int(meta['D']) == int(rp['D_units']), 'SE = std(ddof=1)/sqrt(n) and n')
        ch1 = {k: v for k, v in meta['chosen'].items() if k != 'T'}
        self.C('N61SE-CHOICE-%d' % a, rows_key([ch1], fields) == rows_key([{k: v for k, v in rp.items() if k in fields}], fields), 'U >= U* - SE, lowest rate then grid')

    def f_N6_1se_outer(self, meta, arrays):
        if arrays and self.obs_full():
            a = int(meta['a'])
            rm, ra = self.ref(self.ph.seed)['N6-1se']
            te = np.flatnonzero((self.d['fold'] == a) & self.d['repl'])
            self.B('N61SE-OUTER-%d' % a, np.stack([arrays['gi1'], arrays['ga1'].astype(np.float64)]),
                   np.stack([ra['inc'][te], ra['act'][te].astype(np.float64)]), 'N6-1se outer gate and increments')

    def f_M1_ops(self, meta, arrays):
        if arrays and self.obs_full():
            a = int(meta['a'])
            rm, _ = self.ref(self.ph.seed)['N6']
            al = float(rm['per_fold'][a]['chosen']['alpha'])
            te = arrays['te']
            self.B('M1-RHAT-%d' % a, arrays['rh'], self.ref(self.ph.seed)['BASEB'][(al, a)][te], 'M1 r-hat at N6 alpha*')
            self.B('M1-G-%d' % a, arrays['g'], mag_mm(arrays['rh']), 'g(r-hat) = 1000 M(r-hat)')

    def f_M1_out(self, meta, arrays):
        if arrays and self.obs_full():
            a = int(meta['a'])
            ra = self.ref(self.ph.seed)['M1'][1]
            te = np.flatnonzero((self.d['fold'] == a) & self.d['repl'])
            self.B('M1-INC-%d' % a, arrays['incM1_te'], ra['inc'][te], 'M1 outer increments (inherits the N6 acted set)')

    def f_M2_ops(self, meta, arrays):
        ph = self.ph
        if not arrays:
            return
        a = int(meta['a'])
        te = arrays['te']
        first = self.a.REF['donors'][1]['first']
        dte = arrays['dte']
        ok, nd, fi, why = bits(dte, first[te].astype(dte.dtype))
        det = {'mismatches': nd}
        if not ok and fi is not None:
            det['scene'] = self.ids[int(te[fi])]
            det['observed_donor_id'] = self.ids[int(dte[fi])] if dte[fi] >= 0 else None
            det['independent_first_donor_id'] = self.ids[int(first[te[fi]])]
        self.C('M2-DONOR-GATHER-%d' % a, ok, 'donor index actually used in BASEB[alpha*][a][d] = independent first donor', det)
        if ph.cur != 'RUN_1' or ph.mode != 'clean':
            return
        ra = self.ref(ph.seed)['M2'][1]
        rm, _ = self.ref(ph.seed)['N6']
        al = float(rm['per_fold'][a]['chosen']['alpha'])
        hasd = dte >= 0
        rhd = np.zeros((len(te), 30, 2))
        rhd[hasd] = self.ref(ph.seed)['BASEB'][(al, a)][dte[hasd]]
        self.B('M2-RHD-%d' % a, arrays['rhd'], rhd, 'donor prediction gathered from model {a, fold(d)} (protected)')
        for k in ('ip2', 'aip2', 'ok2', 'gi2', 'ga2'):
            self.B('M2-%s-%d' % (k.upper(), a), arrays[k], ra['%s_%d' % (k, a)], 'M2 %s' % k)

    def f_score_ext_result(self, meta, arrays):
        ph = self.ph
        if not arrays or ph.mode != 'clean':
            return
        S = self.ref(ph.seed)
        hm, ha = S['head']
        Gc = arrays['totals|baseline'] if 'totals|baseline' in arrays else ha['Gc']
        repl = self.d['repl']
        if ph.cur == 'RUN_1':
            for arm, key in A.RAW_ARMS.items():
                src = S['S_arm'][key][1] if key in ('S', 'donor') else S[key][1]
                for grp, k2 in (('increments', 'inc'), ('acted', 'act'), ('totals', 'tot')):
                    self.B('RAW-%s-%s' % (arm, grp), arrays['%s|%s' % (grp, arm)], src[k2], 'all-scene %s of %s = independent recomputation' % (grp, arm), self.ids)
            self.B('RAW-S-WINNER', arrays['s_choice'], S['S_arm']['S'][1]['j'], 'S emitted winner index per scene (-1 off)', self.ids)
            self.B('RAW-DONOR-WINNER', arrays['donor_choice'], S['S_arm']['donor'][1]['j'], 'S_donor emitted winner index per scene', self.ids)
            for arm, key in (('N6|F0', 'N6'), ('S|F0', 'S'), ('Sdonor|F0', 'donor'), ('N6-1se', 'N6-1se')):
                pf = meta['per_fold'][arm]
                ref_pf = (S['S_arm'][key][0] if key in ('S', 'donor') else S[key][0])['per_fold']
                fields = CAND_F + (('lam', 'alpha') if key in ('S', 'donor') else ('alpha', 'p'))
                if key == 'N6-1se':
                    fields = fields + ('U_star', 'tau_star', 'SE', 'D_units')
                ok = all(rows_key([{k: v for k, v in x['chosen'].items() if k in fields}], fields) ==
                         rows_key([{k: v for k, v in y['chosen'].items() if k in fields}], fields) for x, y in zip(pf, ref_pf))
                if key == 'N6-1se':
                    ok = ok and all(x['chosen'].get('flag') == FLAG for x in pf)
                self.C('PER-FOLD-%s' % arm, ok and len(pf) == 5, 'per-fold chosen record = independent (N6-1se carries the flag)')
        gc = ha['Gc']
        for arm, lab in ARM_LABEL:
            inc, act, tot = arrays['increments|%s' % arm], arrays['acted|%s' % arm], arrays['totals|%s' % arm]
            ok_zero = bool(np.all(bitsz(inc[~act])))
            ok_r = not np.any(act & ~repl)
            if arm in ('S|F0', 'Sdonor|F0'):
                exp_t = gc.copy()
                exp_t[act] = exp_t[act] + inc[act]
            else:
                exp_t = gc + inc
            okt = bits(tot, exp_t)[0]
            self.C('REDUCE-%s' % arm, ok_zero and ok_r and okt, 'exact +0.0 off support, acts only on R, total = Gc + increment (bitwise, Gc preserved off rows)')
        self.C('REDUCE-C-ACTS-R', bool(np.array_equal(arrays['acted|C|F0'], repl)), 'C acts on all R including lambda = 0')
        self.last_res = arrays
        self.last_pf = meta['per_fold']
        self.last_checks = meta['checks']

    def f_seed_result(self, meta, arrays):
        ph = self.ph
        seed = ph.seed
        S = self.ref(seed)
        hm, ha = S['head']
        if arrays:
            res = self.last_res
            exp = self.expected_arrays(seed, res, S)
            cols = meta['columns']
            self.C('COLUMNS', cols == list(exp), 'native per-window column list and order', {'n': len(cols)})
            for k in cols:
                if k in exp:
                    self.B('ARR-%s' % k, arrays[k], exp[k], 'per-window native array', self.ids)
            self.results.setdefault(ph.cur, {})[seed] = {k: np.array(v) for k, v in arrays.items()}
            self.params.setdefault(ph.cur, {})[seed] = meta['params']
            self.checks.setdefault(ph.cur, {})[seed] = meta['checks']
            ck = self.expected_seed_checks(arrays, res)
            self.C('SEED-CHECKS', A.deep_bits_equal(meta['checks'], ck), 'per-seed checks recomputed (finite, act support, zero off support, Gc preserved, C-train below 0.5, scene means)')
        else:
            self.params.setdefault(ph.cur, {})[seed] = meta['params']
            self.checks.setdefault(ph.cur, {})[seed] = meta['checks']
        self.pending_files = (ph.cur, seed)

    def digest_frame(self, base, meta):
        """RUN_2 / RELABEL: digests of the same observations; compare with RUN_1 where the computation is fold-label
        invariant, otherwise record only."""
        ph = self.ph
        if ph.mode != 'clean':
            return
        key = (base, ph.seed, json.dumps({k: meta.get(k) for k in ('key', 'a', 'alpha', 'arm') if k in meta}, sort_keys=True, default=str))
        store = self.__dict__.setdefault('digests', {})
        store.setdefault(ph.cur, {})[key] = meta['digests']
        if ph.cur == 'RUN_2' and key in store.get('RUN_1', {}):
            self.C('REPEAT-%s' % base, store['RUN_1'][key] == meta['digests'], 'RUN_2 observation digest = RUN_1')
        if ph.cur == 'RELABEL' and base == 'seed_result':
            r1 = store.get('RUN_1', {}).get(key)
            if r1 is not None:
                self.C('RELABEL-ARRAYS', r1 == meta['digests'], 'RELABEL per-window arrays = RUN_1 (fold label invariant)')

    # ------------------------------------------------------------------ expected native content
    def expected_arrays(self, seed, res, S):
        hm, ha = S['head']
        arrays = {'S0_ADE': ha['S0_ADE'], 'C-train-S0': ha['ext_gain'], 'C-eval-S0': ha['Gc'], 'C-eval-C-train': ha['Gc'] - ha['ext_gain']}
        for arm, lab in ARM_LABEL:
            arrays['%s-C-eval' % lab] = res['increments|%s' % arm]
            arrays['%s-S0' % lab] = res['totals|%s' % arm]
            arrays['%s_act' % lab] = res['acted|%s' % arm].astype(np.int64)
        rep = np.full(self.n, -1, dtype=np.int64)
        offs = self.a.REF['population'][1]['offsets']
        jS = S['S_arm']['S'][1]['j']
        actS = S['S_arm']['S'][1]['act']
        for i in np.flatnonzero(actS):
            rep[i] = int(offs[int(self.d['pos'][i])]) + int(jS[i])
        arrays['S(F0)_replacement_row'] = rep
        T = lambda arm: res['totals|%s' % arm]
        arrays['W1:S(F0)-C-eval'] = res['increments|S|F0']
        arrays['W2:S(F0)-N6(F0)'] = T('S|F0') - T('N6|F0')
        arrays['W3:C-train-S0'] = ha['ext_gain']
        arrays['W4:N6(F0)-C-eval'] = res['increments|N6|F0']
        arrays['N6(F0)-M1'] = T('N6|F0') - T('M1')
        arrays['M2-C-eval'] = res['increments|M2']
        arrays['N6(F0)-M2'] = T('N6|F0') - T('M2')
        arrays['N6-1se〔%s〕-N6(F0)' % FLAG] = T('N6-1se') - T('N6|F0')
        return arrays

    def expected_seed_checks(self, arrays, res):
        repl = self.d['repl']
        out = {}
        out['all_finite'] = bool(all(np.isfinite(np.asarray(v, dtype=np.float64)).all() for v in arrays.values()))
        out['acts_only_replaceable'] = {lab: bool(not np.any(res['acted|%s' % a] & ~repl)) for a, lab in ARM_LABEL}
        out['C_acts_exactly_replaceable'] = bool(np.array_equal(res['acted|C|F0'], repl))
        out['gated_zero_when_not_acting'] = {dict(ARM_LABEL)[a]: bool(not np.any(res['increments|%s' % a][~res['acted|%s' % a]] != 0)) for a in A.GATED}
        out['C_zero_on_non_replaceable'] = bool(not np.any(res['increments|C|F0'][~repl] != 0))
        gc = res['totals|C|F0'] - res['increments|C|F0'] if False else self.ref(self.ph.seed)['head'][1]['Gc']
        out['total_equals_Gc_on_non_replaceable'] = {lab: bool(np.array_equal(res['totals|%s' % a][~repl], gc[~repl])) for a, lab in ARM_LABEL}
        out['C_train_zero_below_0.5'] = bool(not np.any(self.ref(self.ph.seed)['head'][1]['ext_gain'][self.d['v0'] < 0.5] != 0))
        worst = 0.0
        for k, v in arrays.items():
            if k.endswith('_act') or k == 'S(F0)_replacement_row':
                continue
            worst = max(worst, abs(float(sum(v) / self.n) - float(np.asarray(v, dtype=np.float64).mean())))
        out['scene_mean_direct_vs_adapter_max_abs_mm'] = worst
        out['scene_mean_within_1e-9'] = bool(worst <= 1e-9)
        forced = self.last_checks.get('N_forced_not_acting_outer_windows')
        n6m, _ = self.ref(self.ph.seed)['N6']
        self.C('N6-FORCED-OFF', isinstance(forced, dict) and forced.get('N6|F0') == n6m['forced_off_outer'],
               'N6 outer windows forced not to act (no layer / zero inner product) = independent count')
        out['N_forced_not_acting_outer_windows'] = forced
        out['passed'] = bool(out['all_finite'] and all(out['acts_only_replaceable'].values()) and out['C_acts_exactly_replaceable']
                             and all(out['gated_zero_when_not_acting'].values()) and out['C_zero_on_non_replaceable']
                             and all(out['total_equals_Gc_on_non_replaceable'].values()) and out['C_train_zero_below_0.5']
                             and out['scene_mean_within_1e-9'])
        return out

    def native_csv_bytes(self, att, seed):
        arr = self.results[att][seed]
        fold = self.fold_for(att)
        cols = ('scenario_id', 'superset_index', 'fold') + tuple(arr)
        buf = io.StringIO()
        w = csv.writer(buf, lineterminator='\n')
        w.writerow(['%s|%s' % (TAG, c) for c in cols])
        for i in range(self.n):
            row = [self.ids[i], int(self.d['sidx'][i]), int(fold[i])]
            for v in arr.values():
                x = v[i]
                row.append(int(x) if isinstance(x, (np.integer, int)) else repr(float(x)))
            w.writerow(row)
        return buf.getvalue().encode('utf-8')

    # ------------------------------------------------------------------ permission + native files
    def permission_seed(self, att, seed):
        """Output-permission gate for this seed's three native files, from the represented fields and support in RAM."""
        pf = self.params.get(att, {}).get(seed, {})
        bad = []
        for arm, lst in pf.items():
            for x in lst:
                ch = x['chosen']
                g = ch.get('grid')
                if isinstance(g, int) and 2 <= g <= 10 and int(ch.get('S_size', 0)) < G.MIN_UNITS:
                    bad.append((arm, x['outer_fold']))
        ok = not bad
        self.permit[(att, seed)] = ok
        self.C('PERMISSION-%s-%d' % (att, seed), ok, 'no data-derived tau with <= 4 distinct units in PARAMS (tau, tau_star aliases); CSV per-window primitives; SEED_CHECKS scalars',
               {'suppressed_records': len(bad)})
        return ok

    def verify_seed_files_pending(self):
        p = getattr(self, 'pending_files', None)
        if p is None:
            return True
        self.pending_files = None
        return self.verify_seed_files(*p)

    def verify_seed_files(self, att, seed):
        out_dir = os.path.join(self.a.cfg['port_out'][self.ph.name], 'STAND-IN_%s' % att)
        names = {'csv': 'STAND-IN_PER_WINDOW_s%d.csv' % seed, 'params': 'STAND-IN_PARAMS_s%d.json' % seed,
                 'checks': 'STAND-IN_SEED_CHECKS_s%d.json' % seed}
        ok_all = True
        for kind, fn in names.items():
            p = os.path.join(out_dir, fn)
            raw = open(p, 'rb').read()
            if kind == 'csv':
                exp = self.native_csv_bytes(att, seed) if att in self.results else None
            elif kind == 'params':
                exp = native_json_bytes({'note': NOTE, 'N6-1se_flag': FLAG, 'per_fold': self.params[att][seed]})
            else:
                exp = native_json_bytes(self.checks[att][seed])
            if exp is not None:
                ok_all &= self.C('NATIVE-BYTES-%s' % fn, _native(raw) == exp, 'native file bytes = independently serialized expectation (contract)')
            ok_all &= self.hist_digest(att, fn, raw)
        return ok_all

    def hist_digest(self, att, fn, raw):
        """Compare with the authenticated historical map only after the output-permission gate allows it."""
        if 'SUMMARY' in fn:
            seedok = all(self.permit.get((att, s), False) for s in SEEDS) and self.permit.get((att, 'SUMMARY'), False)
        else:
            seedok = self.permit.get((att, int(fn.split('_s')[-1].split('.')[0])), False)
        if not seedok:
            return self.C('HIST-%s' % fn, False, 'historical fingerprint not usable: output permission not established')
        want = self.a.hist['map'][att].get(fn)
        got = hashlib.sha256(raw).hexdigest()
        self.file_ok[(att, fn)] = got
        return self.C('HIST-%s' % fn, got == want, 'native file digest = authenticated historical digest (attempt %s)' % att)

    def close_attempt(self, att):
        out_dir = os.path.join(self.a.cfg['port_out'][self.ph.name], 'STAND-IN_%s' % att)
        ok = sorted(os.listdir(out_dir)) == sorted(A.Adj.native_names())
        self.C('SEVEN-FILES-%s' % att, ok, 'exactly the seven native files')
        self.verify_summary_file(att)
        if not all((att, fn) in self.file_ok for fn in A.Adj.native_names()):
            self.C('SEVEN-PARITY-%s' % att, False, 'all seven native digests checked before the next attempt')
            return False
        if att == 'RUN_1':
            req = {'truth': 1, 'final_table': 1, 'donor': 1, 'shard_load': 2 * self.n, 'x_assembly': 2, 'load_seed_digests': 2,
                   'load_seed': 2, 'score_ext_args': 2, 'table': 50, 'strata10': 30, 'R_of': 30, 'baseline': 2, 'ridge_fit': 150,
                   'BASEB': 50, 'C_CG_cands': 10, 'SS': 4, 'S_cands': 20, 'S_outer': 20, 'N6_fit': 30, 'N4_probe': 2, 'N6_field': 50,
                   'N_cands': 60, 'N_outer': 60, 'N6_1se': 10, 'N6_1se_outer': 10, 'M1_ops': 10, 'M1_out': 10, 'M2_ops': 10,
                   'score_ext_result': 2, 'seed_result': 2, 'draws': 1, 'same_scene': 1, 'summary_dict': 1, 'estimate': 72}
            got = {k: self.fc.get(('RUN_1', k), 0) for k in req}
            miss = {k: [got[k], v] for k, v in req.items() if got[k] != v}
            self.C('CONSUMER-TRACES-RUN_1', not miss, 'every required actual-consumer observation arrived exactly as often as expected (RUN_1)',
                   {'differing': miss})
        if att == 'RUN_2':
            same = all(self.file_ok[('RUN_1', fn)] == self.file_ok[('RUN_2', fn)] for fn in A.Adj.native_names())
            self.C('RUN1-RUN2-BYTES', same, 'RUN_1 / RUN_2 byte equality, all seven files')
        fin = self.summary.get(att, {}).get('all_points_and_bands_finite') is True
        self.C('SUMMARY-FINITE-%s' % att, fin, 'attempt-close summary finiteness')
        return self.book.first_failure is None

    def verify_summary_file(self, att):
        if (att, 'STAND-IN_SUMMARY.json') in self.file_ok or att not in self.summary:
            return
        out_dir = os.path.join(self.a.cfg['port_out'][self.ph.name], 'STAND-IN_%s' % att)
        raw = open(os.path.join(out_dir, 'STAND-IN_SUMMARY.json'), 'rb').read()
        self.C('NATIVE-BYTES-STAND-IN_SUMMARY.json', _native(raw) == native_json_bytes(self.summary[att]),
               'native SUMMARY bytes = independently serialized expectation (contract)')
        self.hist_digest(att, 'STAND-IN_SUMMARY.json', raw)

    def relabel_predicates(self):
        r1, rl = self.results.get('RUN_1', {}), self.params.get('RELABEL', {})
        ok = True
        for s in SEEDS:
            p1 = {arm: {x['outer_fold']: x['chosen'] for x in lst} for arm, lst in self.params['RUN_1'][s].items()}
            pr = {arm: {x['outer_fold']: x['chosen'] for x in lst} for arm, lst in self.params['RELABEL'][s].items()}
            ok &= sorted(p1) == sorted(pr) and all(A.deep_bits_equal(p1[arm][f], pr[arm][int(PERM[f])]) for arm in p1 for f in p1[arm])
        self.C('RELABEL-CHOICES', ok, 'RELABEL chosen at PERM[f] = RUN_1 chosen at f, every arm and seed')
        return ok

    # ------------------------------------------------------------------ summary
    def f_draws(self, meta, arrays):
        exp = np.random.Generator(np.random.PCG64(20261115)).integers(0, self.n, size=(A.B_DRAWS, self.n))
        self.exp_draws = exp
        if arrays:
            self.B('DRAWS', arrays['draws'], exp, 'single integer draw matrix (2000 x n, int64, row-major)')
        else:
            self.C('DRAWS-DIGEST', meta.get('sha256', meta.get('digests', {}).get('draws')) in (canon(exp), None), 'draw matrix digest')

    def f_same_scene(self, meta, arrays):
        ph = self.ph
        res = self.results.get('RUN_1', {}) if ph.mode != 'clean' else self.results.get(ph.cur, {})
        if not arrays or len(res) < 2:
            return
        for k, v in arrays.items():
            a6, a7 = res[20261006][k], res[20261007][k]
            exp = np.mean([a6, a7], axis=0)
            ok, nd, fi, why = bits(v, exp)
            det = {'mismatches': nd}
            if not ok and fi is not None:
                det['first_row'] = fi
                det['expected_operand_ids'] = [self.ids[fi], self.ids[fi]]
                cand = [j for j in range(self.n) if A.fbits(np.mean([a6[fi], a7[j]])) == A.fbits(v[fi])]
                det['observed_operand_ids'] = [self.ids[fi], self.ids[cand[0]] if cand else None]
            self.C('PAIR-%s' % k, ok, 'same-scene two-seed operand pairing by ID (20261006 then 20261007)', det)
            if not ok and ph.mode == 'fault':
                break

    def f_delta(self, meta, arrays):
        pass

    def f_estimate(self, meta, arrays):
        if meta.get('attempt') is None and self.ph.mode == 'clean':
            self.selftest_estimates = getattr(self, 'selftest_estimates', 0) + 1     # check_aggregation (ten-scenario test)
            return
        self.ph.estimates.append(meta)

    def f_summary_dict(self, meta, arrays):
        ph = self.ph
        obs = meta['summary']
        res = self.results.get(ph.cur, {})
        if len(res) < 2:
            if ph.mode == 'clean' and 'RUN_1' in self.summary:
                self.C('SUMMARY', deep_bits_equal(strip_floats(obs), strip_floats(self.summary['RUN_1'])),
                       'SUMMARY = RUN_1 SUMMARY (this attempt is observed by digests; its per-window inputs equal RUN_1 by digest)')
                self.summary[ph.cur] = obs
                self.permit[(ph.cur, 'SUMMARY')] = len(self.ids) >= G.MIN_UNITS
                ph.estimates = []
            return
        exp, est_list = self.expected_summary(res)
        ok = A.deep_bits_equal(strip_floats(obs), strip_floats(exp))
        det = {}
        if not ok:
            det['first_key'] = first_diff(obs, exp)
        self.C('SUMMARY', ok, 'SUMMARY recomputed independently (draws, means, bands, delta, states, readings, flags, keys)', det)
        obs_est = {(e['values_sha256']): e for e in ph.estimates}
        okE = len(ph.estimates) == len(est_list) and all(
            k in obs_est and obs_est[k]['draw_means_sha256'] == dm and A.deep_bits_equal(obs_est[k]['result'], r) for k, dm, r in est_list)
        self.C('ESTIMATES', okE, 'each estimate at point of use: operand digest, draw-mean digest and result', {'observed': len(ph.estimates), 'expected': len(est_list)})
        ph.estimates = []
        self.summary[ph.cur] = obs
        self.permit[(ph.cur, 'SUMMARY')] = len(self.ids) >= G.MIN_UNITS

    def expected_summary(self, res):
        seeds = list(SEEDS)
        draws = np.random.Generator(np.random.PCG64(20261115)).integers(0, self.n, size=(A.B_DRAWS, self.n))
        first = res[seeds[0]]
        same = {k: np.mean([res[s][k] for s in seeds], axis=0) for k in first if not k.endswith('_act') and k != 'S(F0)_replacement_row'}
        delta = 0.01 * float(np.asarray(same['S0_ADE'], dtype=np.float64).mean())
        labels = [lab for _, lab in ARM_LABEL]
        desc = ['C-train-S0', 'C-eval-S0', 'C-eval-C-train'] + ['%s-C-eval' % lab for lab in labels]
        out = {'note': NOTE, 'delta_W_mm': delta, 'level': A.LEVEL, 'level_note': '名义、描述性 98.75%',
               'resampling': 'Generator(PCG64(20261115)).integers(0, n, size=(2000, n)); same indices for both seeds and every pair',
               'scenarios': self.n, 'endpoints': {}, 'descriptive_pairs': {}, 'descriptive_increments': {}}
        est_list = []

        def est(v):
            r, sm = estimate(v, draws, A.LEVEL)
            est_list.append((canon(np.asarray(v, dtype=np.float64)), canon(sm), r))
            return r
        for name, role, key in A.ENDPOINTS:
            col = '%s:%s' % (name, key)
            avg = est(same[col])
            st = state(avg['point'], avg['low'], avg['high'], delta)
            row = {'role': role, 'quantity': key, 'two_seed_average': avg}
            row.update(reading_endpoint(name, st, avg['high']))
            row['per_seed_descriptive'] = {str(s): est(res[s][col]) for s in seeds}
            out['endpoints'][name] = row
        for name in A.PAIRS:
            avg = est(same[name])
            row = {'two_seed_average': avg, 'per_seed_descriptive': {str(s): est(res[s][name]) for s in seeds}}
            row['reading'] = reading_pair(name, avg)
            if FLAG in name:
                row['flag'] = FLAG
            out['descriptive_pairs'][name] = row
        for k in desc:
            row = {'two_seed_average': est(same[k]), 'per_seed_descriptive': {str(s): est(res[s][k]) for s in seeds}}
            if FLAG in k:
                row['flag'] = FLAG
            out['descriptive_increments'][k] = row
        finite = all(math.isfinite(v) for grp in ('endpoints', 'descriptive_pairs', 'descriptive_increments')
                     for row in out[grp].values() for e in [row['two_seed_average']] + list(row['per_seed_descriptive'].values())
                     for v in (e['point'], e['low'], e['high']))
        out['all_points_and_bands_finite'] = bool(finite)
        pm = self.a.REF['population'][0]
        out['cv_excluded'] = int(pm['counts']['cv_excluded'])
        out['replaceable'] = int(self.d['repl'].sum())
        first_d = self.a.REF['donors'][1]['first']
        out['donor_empty_pool'] = int(np.sum(self.d['repl'] & (first_d < 0)))
        self.reductions = {'delta_W_mm': delta, 'n': self.n, 'draw_shape': [A.B_DRAWS, self.n], 'draws_sha256': canon(draws),
                           'ordered_ids_sha256': id_digest(self.ids),
                           'drawn_ids_row0_sha256': id_digest([self.ids[int(j)] for j in draws[0]]),
                           'statistics': len(est_list)}
        return out, est_list

    def f_checks_dict(self, meta, arrays):
        self.verify_summary_file('RELABEL')
        obs = meta['checks']
        exp = {'note': NOTE, 'byte_identical_RUN_1_RUN_2': True, 'relabel_identical_per_window_and_choices': True,
               'fold_permutation': [2, 4, 1, 0, 3], 'ten_scenario_test': True,
               'tags_complete': {'RUN_1': True, 'RUN_2': True, 'RELABEL': True},
               'summary_all_finite': True, 'N6-1se_flag': FLAG, 'complete': True}
        ok = all(A.deep_bits_equal(obs.get(k), v) for k, v in exp.items())
        fm = obs.get('file_sha256', {})
        ok_f = all(fm.get(att, {}).get(fn) == self.file_ok.get((att, fn)) for att in ('RUN_1', 'RUN_2', 'RELABEL') for fn in A.Adj.native_names())
        ok_p = all(A.deep_bits_equal(obs['per_seed_checks'][str(s)], self.checks['RUN_1'][s]) for s in SEEDS)
        bad_flags = [k for k, v in exp.items() if not A.deep_bits_equal(obs.get(k), v)]
        self.C('CHECKS-CONTENT', ok and ok_f and ok_p, 'deterministic CHECKS content before its write (flags, map of the 21 observed digests, per-seed checks)',
               {'flags_differing': bad_flags, 'digest_map_ok': ok_f, 'per_seed_checks_ok': ok_p})

    def f_attempt_returned(self, meta, arrays):
        pass

    def f_manifest(self, meta, arrays):
        ref_m = self.a.manifests.get('reference')
        self.a.manifests['port:%s' % self.ph.name] = meta
        same = ENV.comparable(ref_m) == ENV.comparable(meta) if ref_m else False
        diff = [k for k in ENV.comparable(ref_m or {}) if ENV.comparable(ref_m or {}).get(k) != ENV.comparable(meta).get(k)] if ref_m else ['reference manifest missing']
        self.a.env_lock = dict(getattr(self.a, 'env_lock', {}) or {}, **{'reference_vs_port_%s' % self.ph.name: same, 'differing_fields_%s' % self.ph.name: diff})
        self.C('NUMERICAL-LOCK', same, 'reference and port: same interpreter, NumPy extensions, BLAS/LAPACK bytes, threadpools, SIMD dispatch, FP state, affinity, thread env',
               {'differing_fields': diff})

    def f_import_closure(self, meta, arrays):
        bound = self.a.cfg.get('bound_sha256', {})
        mods = meta['modules']
        def bkey(f):
            par = os.path.basename(os.path.dirname(f))
            return par + '/' + os.path.basename(f) if par in ('cl131', 'cl162') else os.path.basename(f)
        bad = sorted(n for n, v in mods.items() if bound.get(bkey(v['file'])) not in (v['sha256'],))
        self.a.closures = getattr(self.a, 'closures', {})
        self.a.closures[self.ph.name] = {'modules': len(mods), 'unbound': bad, 'rc': meta.get('rc'), 'observer_errors': meta.get('observer_errors')}
        self.C('IMPORT-CLOSURE', not bad and meta.get('observer_errors', 0) == 0,
               'every module loaded from the port / CL131 / CL162 trees has its bound digest; observer raised nothing', {'modules': len(mods), 'unbound': bad[:5]})

    def f_seed_stats(self, meta, arrays):
        self.ph.seed_stats = meta.get('stats')

    def f_timing_payload(self, meta, arrays):
        self.ph.timing = meta.get('payload')


ALPHAS_IDX = {a: i for i, a in enumerate(A.ALPHAS)}
LAMS_IDX = {l: i for i, l in enumerate(A.LAMS)}


def bitsz(x):
    x = np.asarray(x, dtype=np.float64)
    return x.view(np.uint64) == 0


def id_digest(ids):
    h = hashlib.sha256()
    for s in ids:
        b = s.encode('utf-8')
        h.update(len(b).to_bytes(8, 'little'))
        h.update(b)
    return h.hexdigest()


def strip_floats(x):
    return A.strip_like_v3(x)


def first_diff(a, b, path=''):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                return path + '/' + k
            d = first_diff(a[k], b[k], path + '/' + k)
            if d:
                return d
        return None
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return path + '[len]'
        for i, (x, y) in enumerate(zip(a, b)):
            d = first_diff(x, y, '%s[%d]' % (path, i))
            if d:
                return d
        return None
    return None if A.deep_bits_equal(a, b) else path


A.fbits = A.fbits
A.deep_bits_equal = deep_bits_equal
