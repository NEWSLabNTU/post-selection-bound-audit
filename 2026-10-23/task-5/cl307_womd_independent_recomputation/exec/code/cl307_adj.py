"""CL307 adjudicator: the separate program that joins the sealed reference and the observed port (SPEC_CL307_v0_3.md
sections 4-8).  STAND-IN，仅验证流程，无科学含义.

Inputs (all through inherited pipes or the confined adjudicator view): the reference stream (sealed), the observer
streams of the timing / clean triplet / four fault replays, the fixture results, the four authenticated CL279 CSVs (for
the producer-provenance join), the authenticated historical STAND-IN_CHECKS.json (control; opaque bytes, gated), the
port's native output directories (read-only).  Protected arrays stay in RAM; every file write goes through cl307_guard.
"""
import csv
import hashlib
import io
import json
import math
import os
import struct
import sys
import threading
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl307_env as ENV  # noqa: E402
import cl307_guard as G  # noqa: E402

TAG = 'STAND-IN'
NOTE = 'STAND-IN，仅验证流程，无科学含义'
FLAG = '补充说明 04 未冻结'
SCOPE = 'Historical v3 parity only. Registration-level interval certification belongs to the unified entry.'
LEVEL = 0.9875
B_DRAWS = 2000
PERM = np.array([2, 4, 1, 0, 3])
SEEDS = (20261006, 20261007)
CONTROL_CHECKS_SHA = '4623b21fb7746eac8d47c255576ce1704c9cae27e595a6539393e949ab224993'
ARM_LABEL = (('C|F0', 'C(F0)'), ('CG|F0', 'CG(F0)'), ('S|F0', 'S(F0)'), ('N1|F0', 'N1(F0)'), ('N2|F0', 'N2(F0)'),
             ('N3|F0', 'N3(F0)'), ('N4|F0', 'N4(F0)'), ('N5|F0', 'N5(F0)'), ('N6|F0', 'N6(F0)'), ('Sdonor|F0', 'S_donor(F0)'),
             ('M1', 'M1'), ('M2', 'M2'), ('N6-1se', 'N6-1se〔%s〕' % FLAG))
ENDPOINTS = (('W1', '次要', 'S(F0)-C-eval'), ('W2', '关键次要', 'S(F0)-N6(F0)'), ('W3', '次要', 'C-train-S0'),
             ('W4', '主正面', 'N6(F0)-C-eval'))
PAIRS = ('N6(F0)-M1', 'M2-C-eval', 'N6(F0)-M2', 'N6-1se〔%s〕-N6(F0)' % FLAG)
STATES = {'jia': '甲', 'yi': '乙', 'bing': '丙', 'ding': '丁', 'wu': '戊'}
READ_W = {'jia': '收益为正（带不含 0），点值达到 Δ_W。带下端可以低于 Δ_W。',
          'yi': '收益为正，点值低于 Δ_W；带不排除 ≥Δ_W。',
          'bing': '收益为正，带上端低于 Δ_W：有收益，但小于 Δ_W。',
          'ding': '带含 0 或整个带在 0 以下，带上端低于 Δ_W：没有显示出收益，≥Δ_W 的收益被排除。',
          'wu': '分辨不了。'}
READ_W2 = {'jia': 'S 高于 N6（带不含 0），点值达到 Δ_W。',
           'yi': 'S 高于 N6，点值低于 Δ_W；≥Δ_W 的优势没有排除。',
           'bing': 'S 高于 N6，但优势的上界低于 Δ_W。',
           'ding': 'S 相对 N6 的优势的上界低于 Δ_W。',
           'wu': '分辨不了。'}
GATED = ('CG|F0', 'S|F0', 'Sdonor|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6|F0', 'M1', 'M2', 'N6-1se')
RAW_ARMS = {'N6|F0': 'N6', 'N6-1se': 'N6-1se', 'M1': 'M1', 'M2': 'M2', 'S|F0': 'S', 'Sdonor|F0': 'donor'}
ALPHAS = (0.1, 10.0, 1e3, 1e5, 1e7)
LAMS = (0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0)


def now():
    import datetime
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


# ------------------------------------------------------------------------------------------------ framing
class FrameReader:
    def __init__(self, fd, hashed=False):
        self.fd = fd
        self.h = hashlib.sha256() if hashed else None

    def _exact(self, n):
        buf = bytearray(n)
        mv = memoryview(buf)
        got = 0
        while got < n:
            k = os.readv(self.fd, [mv[got:]]) if hasattr(os, 'readv') else None
            if k is None:
                chunk = os.read(self.fd, n - got)
                k = len(chunk)
                mv[got:got + k] = chunk
            if k == 0:
                return None
            got += k
        return buf

    def read(self):
        pre = self._exact(8)
        if pre is None:
            return None
        n = int.from_bytes(pre, 'little')
        head = self._exact(n)
        if head is None:
            return None
        d = json.loads(bytes(head).decode('utf-8'))
        if self.h is not None and d['name'] != 'SEAL':
            self.h.update(pre)
            self.h.update(head)
        arrays = {}
        for a in d.get('arrays', []):
            raw = self._exact(a['n']) if a['n'] else bytearray()
            if raw is None:
                return None
            if self.h is not None:
                self.h.update(raw)
            arrays[a['k']] = np.frombuffer(bytes(raw), dtype=np.dtype(a['dtype'])).reshape(a['shape'])
        return d['name'], d.get('meta', {}), arrays


def send_json(fd, obj):
    b = json.dumps(obj, sort_keys=True, default=str).encode('utf-8')
    data = len(b).to_bytes(8, 'little') + b
    mv = memoryview(data)
    while len(mv):
        k = os.write(fd, mv)
        mv = mv[k:]


def read_json_msg(fd):
    r = FrameReader(fd)
    pre = r._exact(8)
    if pre is None:
        return None
    body = r._exact(int.from_bytes(pre, 'little'))
    return json.loads(bytes(body).decode('utf-8'))


# ------------------------------------------------------------------------------------------------ comparison primitives
def bitview(a):
    a = np.ascontiguousarray(a)
    if a.dtype.kind == 'f':
        return a.view({8: np.uint64, 4: np.uint32}[a.dtype.itemsize])
    if a.dtype.kind == 'b':
        return a.astype(np.uint8)
    return a


def bits(a, b):
    """(ok, n_diff, first_flat_index, reason) - exact binary equality including signed zero and NaN payloads."""
    a, b = np.asarray(a), np.asarray(b)
    if a.shape != b.shape:
        return False, -1, None, 'shape %s vs %s' % (list(a.shape), list(b.shape))
    if a.dtype != b.dtype:
        return False, -1, None, 'dtype %s vs %s' % (a.dtype.str, b.dtype.str)
    d = np.flatnonzero(bitview(a).reshape(-1) != bitview(b).reshape(-1))
    if len(d) == 0:
        return True, 0, None, ''
    return False, int(len(d)), int(d[0]), 'values'


def fbits(x):
    return struct.pack('<d', float(x)).hex()


def canon(a):
    a = np.ascontiguousarray(a)
    return hashlib.sha256(a.tobytes()).hexdigest()


def rows_key(rows, fields):
    out = []
    for r in rows:
        t = []
        for f in fields:
            v = r.get(f)
            if isinstance(v, float):
                t.append(('f', fbits(v)))
            elif isinstance(v, str) and v in ('inf', '-inf', 'Infinity', '-Infinity', 'NaN'):
                t.append(('f', fbits(float(v.replace('Infinity', 'inf')))))
            else:
                t.append(('o', v))
        out.append(tuple(t))
    return out


def strip_like_v3(o):
    """The serialized-contract replica of the native JSON value conversion (keys starting '_' dropped, nonfinite
    floats as their repr text)."""
    if isinstance(o, dict):
        return {str(k): strip_like_v3(v) for k, v in o.items() if not str(k).startswith('_')}
    if isinstance(o, (list, tuple)):
        return [strip_like_v3(v) for v in o]
    if isinstance(o, np.floating):
        return float(o)
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, float) and not math.isfinite(o):
        return repr(o)
    return o


def native_json_bytes(value):
    buf = io.StringIO()
    json.dump({TAG: strip_like_v3(value)}, buf, allow_nan=False, sort_keys=True, indent=1, ensure_ascii=False)
    buf.write('\n')
    return buf.getvalue().encode('utf-8')


# ------------------------------------------------------------------------------------------------ check book
class Book:
    def __init__(self):
        self.items = []
        self.first_failure = None
        self.counts = {'pass': 0, 'fail': 0, 'expected_rejection': 0}

    def add(self, cid, ok, phase, scope='', detail=None, expected=False):
        rec = {'id': cid, 'ok': bool(ok), 'phase': phase, 'scope': scope, 'detail': detail or {}}
        if expected:
            rec['expected_rejection'] = True
        self.items.append(rec)
        if ok:
            self.counts['pass'] += 1
        elif expected:
            self.counts['expected_rejection'] += 1
        else:
            self.counts['fail'] += 1
            if self.first_failure is None:
                self.first_failure = rec
        return ok


class Adj:
    def __init__(self, cfg):
        self.cfg = cfg
        self.book = Book()
        self.REF = {'seed': {s: {'table': {}, 'R_of': {}, 'BASEB': {}, 'SS': {}, 'S_arm': {}, 'N6_fit': {}, 'N6_field': {}}
                             for s in SEEDS}}
        self.guard = G.Guard(cfg['out_dir'], reserve_bytes=int(cfg.get('reserve_bytes', 0)), home=cfg.get('home_path', '/home'))
        self.log = G.AppendLog(self.guard, 'STAND-IN_adjudicator.log')
        self.phase = None
        self.port = {}
        self.coverage = []
        self.native = {}
        self.permits = {}
        self.fault = {}
        self.fixtures = None
        self.timing = None
        self.worker_recs = []
        self.manifests = {}
        self.t0 = time.time()
        self.hist = None
        self.small = []
        self.observer_errors = []

    def L(self, msg):
        self.log.add('CL307-ADJ %s' % msg)

    # ------------------------------------------------------------------ reference stream
    def read_reference(self, fd):
        r = FrameReader(fd, hashed=True)
        n = 0
        seal = None
        while True:
            fr = r.read()
            if fr is None:
                break
            name, meta, arrays = fr
            n += 1
            if name == 'SEAL':
                seal = meta
                break
            self._ref_frame(name, meta, arrays)
        ok = seal is not None and seal.get('stream_sha256') == r.h.hexdigest() and seal.get('frames') == n - 1
        self.ref_seal = {'frames': n - 1, 'stream_sha256': r.h.hexdigest() if seal else None, 'sealed': bool(ok),
                         'elapsed_s': seal.get('elapsed_s') if seal else None}
        self.book.add('REF-SEAL', ok, 'reference', 'reference stream complete and sealed before any port trace')
        self.L('reference sealed=%s frames=%d' % (ok, n - 1))
        return ok

    def _ref_frame(self, name, meta, arrays):
        R = self.REF
        if name in ('manifest',):
            self.manifests['reference'] = meta
            return
        if name in ('population', 'donors', 'sample'):
            R[name] = (meta, arrays)
            return
        s = meta.get('seed')
        if s is None:
            R.setdefault('other', []).append(name)
            return
        S = R['seed'][int(s)]
        if name == 'seed_head':
            S['head'] = (meta, arrays)
        elif name == 'table':
            S['table'][meta['key']] = (meta, arrays)
        elif name == 'R_of':
            S['R_of'][meta['key']] = arrays['R']
        elif name == 'BASEB':
            S['BASEB'][(float(meta['alpha']), int(meta['a']))] = arrays['P']
        elif name == 'SS':
            S['SS'][meta['arm']] = arrays
        elif name == 'S_arm':
            S['S_arm'][meta['arm']] = (meta, arrays)
        elif name == 'N6_fit':
            S['N6_fit'][meta['key']] = (meta, arrays)
        elif name == 'N6_field':
            S['N6_field'][(int(meta['a']), float(meta['alpha']))] = arrays
        elif name in ('ext', 'N6', 'N6-1se', 'M1', 'M2'):
            S[name] = (meta, arrays)
        elif name == 'seed_done':
            S['done'] = True

    # ------------------------------------------------------------------ CSV provenance join (adjudicator's own)
    def provenance_join(self):
        cfg = self.cfg
        pm, pa = self.REF['population']
        ids = pm['ids']
        idx = {w: i for i, w in enumerate(ids)}
        files = {}
        for name, (path, want) in sorted(cfg['csv'].items()):
            got = hashlib.sha256(open(path, 'rb').read()).hexdigest()
            ok = got == want
            self.book.add('CSV-AUTH:%s' % name, ok, 'provenance', 'authenticated CL279 CSV (bound remote entry)')
            with open(path, newline='', encoding='utf-8') as f:
                files[name] = list(csv.DictReader(f))
        folds = files['FOLDS_WOMD.csv']
        ok = [r['scenario_id'] for r in folds] == ids and all(int(r['fold']) == int(pa['fold'][i]) for i, r in enumerate(folds)) \
            and all(int(r['superset_index']) == int(pa['sidx'][i]) for i, r in enumerate(folds))
        self.book.add('CSV-FOLDS', ok, 'provenance', 'fold table rows = independent fold / stored index for all cached IDs',
                      {'rows': len(folds)})
        hist = files['FEATURES_WOMD_HISTORY.csv']
        ctx_pos = pa['ctx_pos'].tolist()
        ctx = pa['ctx']
        hist_ok = [r['scenario_id'] for r in hist] == ids
        n_bad, first = 0, None
        names = None
        for j, p in enumerate(ctx_pos):
            r = hist[p]
            if names is None:
                names = [c for c in r if c.startswith('ctx_')]
            got = np.array([float(r[c]) for c in names], dtype=np.float64)
            ok_, _, _, _ = bits(got, ctx[j])
            n_w, l_w = int(r['N_w']), int(r['L_w'])
            cnt = np.array([float(r['N_w_div_100']), float(r['L_w_div_100']), float(r['v0'])])
            exp_cnt = np.array([int(pa['N'][p]) / 100.0, int(pa['L'][p]) / 100.0, float(pa['v0'][p])])
            ok2 = bits(cnt, exp_cnt)[0] and n_w == int(pa['N'][p]) and l_w == int(pa['L'][p])
            if not (ok_ and ok2):
                n_bad += 1
                first = first or ids[p]
        ego_ok = all(bits(np.array([float(hist[i]['ego_speed_last2']), float(hist[i]['ego_path_len'])]), pa['ego'][i])[0]
                     for i in range(len(ids)))
        self.book.add('CSV-HISTORY-JOIN', hist_ok and n_bad == 0 and ego_ok, 'provenance',
                      'history/context CSV rows joined by ID/stored index = raw-derived F0 columns 1-21 (every R) and ego columns (every row)',
                      {'R_rows': len(ctx_pos), 'mismatched_rows': n_bad, 'first_mismatch_id': first, 'ego_all_rows': bool(ego_ok)})
        self.csv_rows = files
        self.csv_ctx_names = names

    def provenance_join_s0(self, seed):
        """Per-seed S0 CSV rows joined by ID to the reference's raw shard-derived columns 22-36 (every R)."""
        S = self.REF['seed'][seed]
        hm, ha = S['head']
        pm, pa = self.REF['population']
        rows = self.csv_rows['FEATURES_WOMD_S0_s%d.csv' % seed]
        ids = pm['ids']
        ok_order = [r['scenario_id'] for r in rows] == ids
        F0 = ha['X']
        final_pos = pa['final_pos']
        r_idx = ha['r_idx']
        names = [c for c in rows[0] if c != 'scenario_id']
        bad, first = 0, None
        for k in r_idx:
            p = int(final_pos[k])
            got = np.array([float(rows[p][c]) for c in names])
            if not bits(got, F0[k, 21:36])[0]:
                bad += 1
                first = first or ids[p]
        self.book.add('CSV-S0-JOIN:%d' % seed, ok_order and bad == 0, 'provenance',
                      'per-seed S0 CSV rows joined by ID = raw shard-derived F0 columns 22-36 (every R, donors included)',
                      {'R_rows': int(len(r_idx)), 'mismatched_rows': bad, 'first_mismatch_id': first})

    # ------------------------------------------------------------------ historical control (opaque bytes, gated)
    def load_control(self):
        path = self.cfg['control_checks']
        raw = open(path, 'rb').read()
        ok = hashlib.sha256(raw).hexdigest() == self.cfg.get('control_checks_sha256', CONTROL_CHECKS_SHA)
        self.book.add('CONTROL-AUTH', ok, 'control', 'historical STAND-IN_CHECKS.json authenticated as opaque bytes (SHA256SUMS_CL298.txt:73)')
        d = json.loads(raw.decode('utf-8'))['STAND-IN']
        fmap = d['file_sha256']
        ok7 = all(sorted(fmap[a]) == sorted(self.native_names()) for a in ('RUN_1', 'RUN_2', 'RELABEL')) and sorted(fmap) == ['RELABEL', 'RUN_1', 'RUN_2']
        self.book.add('CONTROL-MAP', ok7, 'control', 'exactly seven native filenames per attempt in the authenticated map')
        self.hist = {'map': fmap, 'raw_sha': hashlib.sha256(raw).hexdigest()}      # held in RAM only

    @staticmethod
    def native_names():
        return ['STAND-IN_PARAMS_s20261006.json', 'STAND-IN_PARAMS_s20261007.json', 'STAND-IN_PER_WINDOW_s20261006.csv',
                'STAND-IN_PER_WINDOW_s20261007.csv', 'STAND-IN_SEED_CHECKS_s20261006.json', 'STAND-IN_SEED_CHECKS_s20261007.json',
                'STAND-IN_SUMMARY.json']

    # ------------------------------------------------------------------ helpers on reference
    def ref_dev(self):
        pm, pa = self.REF['population']
        fp = pa['final_pos']
        ids = [pm['ids'][int(p)] for p in fp]
        return {'ids': ids, 'pos': fp, 'fold': pa['fold'][fp], 'v0': pa['v0'][fp], 'L': pa['L'][fp], 'repl': pa['L'][fp] >= 1,
                'sidx': pa['sidx'][fp], 'n': len(fp)}

    def cmp(self, cid, a, b, phase, scope, ids=None, row_len=None):
        ok, nd, first, why = bits(a, b)
        det = {'mismatches': nd, 'reason': why} if not ok else {'elements': int(np.asarray(a).size)}
        if not ok and first is not None:
            shp = np.asarray(a).shape
            per = int(np.prod(shp[1:])) if len(shp) > 1 else 1
            det['first_row'] = int(first // per)
            det['first_component'] = int(first % per)
            if ids is not None and det['first_row'] < len(ids):
                det['first_scene'] = ids[det['first_row']]
        return self.book.add(cid, ok, phase, scope, det)
