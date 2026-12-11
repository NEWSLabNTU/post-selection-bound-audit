"""CL307 out-of-tree observer and admission hooks for the frozen CL298 v3 C driver (cl298_c.py 634a4b11..., cl298_core.py
a197e7db...).  Observation only: a sys.settrace tracer reads (never assigns) frame locals and return values at fixed
source lines of the frozen files, takes detached copies, canonicalizes them in private memory and streams frames to the
adjudicator; at seed / attempt / write boundaries it blocks until admitted and on a stop it ends this process with
os._exit before the next native write (boundary stop).  The frozen source files are not modified.

Fault-replay mode (separately rooted processes only): a named private mutation is applied at one consumer; see
cl307_faults.py.  In the clean observed triplet no mutation hook is installed.
"""
import hashlib
import json
import os
import struct
import sys
import threading
import time

import numpy as np

_STATE = {'on': False}
FULL_ATTEMPTS = ('RUN_1',)


def _canon_bytes(a):
    a = np.ascontiguousarray(np.array(a, copy=True))
    if a.dtype.byteorder == '>':
        a = a.astype(a.dtype.newbyteorder('<'))
    return a


def canon(a):
    return hashlib.sha256(_canon_bytes(a).tobytes()).hexdigest()


class Stream:
    """Unbuffered framed writer (os.write loops; no user-space buffer that a fork could duplicate)."""

    def __init__(self, fd):
        self.fd = fd
        self.lock = threading.Lock()

    def _w(self, b):
        mv = memoryview(b)
        while len(mv):
            k = os.write(self.fd, mv)
            mv = mv[k:]

    def send(self, name, meta, arrays=None):
        arrays = arrays or {}
        desc, blobs = [], []
        for k, a in arrays.items():
            a = _canon_bytes(a)
            desc.append({'k': k, 'dtype': a.dtype.str, 'shape': list(a.shape), 'n': int(a.nbytes)})
            blobs.append(a)
        head = json.dumps({'name': name, 'meta': meta, 'arrays': desc}, sort_keys=True, ensure_ascii=False,
                          default=_jdefault).encode('utf-8')
        with self.lock:
            self._w(len(head).to_bytes(8, 'little'))
            self._w(head)
            for a in blobs:
                if a.nbytes:
                    self._w(memoryview(a).cast('B'))


def _jdefault(x):
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (np.floating,)):
        return float(x)
    if isinstance(x, np.bool_):
        return bool(x)
    if isinstance(x, (set, frozenset)):
        return sorted(x)
    if isinstance(x, np.ndarray):
        return {'ndarray_sha256': canon(x), 'shape': list(x.shape)}
    return repr(type(x).__name__)


def _key(K):
    return '-'.join(str(int(x)) for x in sorted(K))


def _plain(d):
    """A JSON-safe copy of a candidate / chosen record (floats keep their binary64 value through json repr)."""
    out = {}
    for k, v in d.items():
        if k == '_x':
            out['_x'] = [v[0], float(v[1]), int(v[2]), (float(v[3]) if not isinstance(v[3], str) else v[3])]
        elif isinstance(v, (np.floating,)):
            out[k] = float(v)
        elif isinstance(v, (np.integer,)):
            out[k] = int(v)
        elif isinstance(v, np.bool_):
            out[k] = bool(v)
        else:
            out[k] = v
    return out


class Observer:
    def __init__(self, obs_fd, gate_fd, wrk_fd, sample_k, mode='clean', mutation=None, full_all=False):
        self.out = Stream(obs_fd)
        self.wrk = Stream(wrk_fd) if wrk_fd is not None else None
        self.gate_fd = gate_fd
        self.pid = os.getpid()
        self.sample_k = set(int(k) for k in sample_k)
        self.mode = mode
        self.mutation = mutation
        self.full_all = bool(full_all)
        self.attempt = None
        self.seed = None
        self.n_attempt = 0
        self.codes = {}
        self.errors = 0
        self.t0 = time.time()

    # ------------------------------------------------------------------ gates
    def gate(self, name, **meta):
        if os.getpid() != self.pid:
            return
        self.out.send('GATE', dict(meta, gate=name, attempt=self.attempt, seed=self.seed, t=round(time.time() - self.t0, 1)))
        if self.gate_fd is None:
            return
        n = b''
        while len(n) < 8:
            chunk = os.read(self.gate_fd, 8 - len(n))
            if not chunk:
                os._exit(71)                 # adjudicator gone: boundary stop
            n += chunk
        size = int.from_bytes(n, 'little')
        body = b''
        while len(body) < size:
            chunk = os.read(self.gate_fd, size - len(body))
            if not chunk:
                os._exit(71)
            body += chunk
        reply = json.loads(body.decode('utf-8'))
        if not reply.get('admit'):
            os._exit(70)                     # boundary stop before the next native write / seed / attempt

    # ------------------------------------------------------------------ helpers
    def full(self):
        return self.full_all or self.attempt in FULL_ATTEMPTS

    def send(self, name, meta=None, arrays=None):
        if os.getpid() != self.pid:
            return
        m = dict(meta or {}, attempt=self.attempt, seed=self.seed)
        self.out.send(name, m, arrays if self.full() else None)
        if arrays and not self.full():
            self.out.send(name + '#digest', m | {'digests': {k: canon(v) for k, v in arrays.items()}})

    def err(self, where, e):
        self.errors += 1
        try:
            tb = e.__traceback__
            while tb is not None and tb.tb_next is not None:
                tb = tb.tb_next
            self.out.send('OBSERVER_ERROR', {'where': where, 'type': type(e).__name__, 'line': tb.tb_lineno if tb else None,
                                             'attempt': self.attempt, 'seed': self.seed})
        except Exception:
            pass


OBS = None


def install(observer, D, X8, AD, SI):
    """Register the code objects of the frozen functions and start tracing (main thread)."""
    global OBS
    OBS = observer
    c = observer.codes
    c[D.attempt.__code__] = 'attempt'
    c[D.run_seed.__code__] = 'run_seed'
    c[D.load_seed.__code__] = 'load_seed'
    c[D.summarize.__code__] = 'summarize'
    c[D.main_run.__code__] = 'main_run'
    c[D.main_timing.__code__] = 'main_timing'
    c[X8.score_ext.__code__] = 'score_ext'
    c[X8.pass2_window.__code__] = 'pass2_window'
    c[AD.WomdLedger.load.__code__] = 'ledger_load'
    c[AD.check_sha.__code__] = 'check_sha'
    c[SI.estimate.__code__] = 'estimate'
    for name in ('fit', 's_arm', 'fields'):                       # nested functions of score_ext
        for const in X8.score_ext.__code__.co_consts:
            if hasattr(const, 'co_name') and const.co_name == name:
                c[const] = name
    missing = {'fit', 's_arm', 'fields'} - set(c.values())
    if missing:
        raise RuntimeError('observer: nested code objects not found: %s' % sorted(missing))
    _STATE['on'] = True
    sys.settrace(_global)
    threading.settrace(_global)


def _global(frame, event, arg):
    if event != 'call':
        return None
    o = OBS
    name = o.codes.get(frame.f_code)
    if name is None:
        return None
    try:
        if os.getpid() != o.pid:                                   # pass-2 worker (forked)
            if name == 'pass2_window' and int(frame.f_locals.get('k', -1)) in o.sample_k and o.wrk is not None:
                return _Worker(o, frame)
            return None
        if name == 'pass2_window':                                 # single-process pool (workers=1): sampled only
            if int(frame.f_locals.get('k', -1)) in o.sample_k and o.wrk is not None:
                return _Worker(o, frame)
            return None
        return _HANDLERS[name](o, frame)
    except Exception as e:
        o.err('call:' + name, e)
        return None


# ---------------------------------------------------------------------- per-function local tracers
class _Local:
    lines = {}

    def __init__(self, o, frame):
        self.o = o
        self.on_call(frame)

    def on_call(self, frame):
        pass

    def __call__(self, frame, event, arg):
        try:
            if event == 'line':
                f = self.lines.get(frame.f_lineno)
                if f is not None:
                    f(self, frame.f_locals)
            elif event == 'return':
                self.on_return(frame, arg)
        except Exception as e:
            self.o.err('%s:%s:%s' % (type(self).__name__, event, frame.f_lineno), e)
        return self

    def on_return(self, frame, value):
        pass


class _MainRun(_Local):
    def l365(self, L):                      # before save_json(CHECKS): the complete deterministic checks dict
        o = self.o
        o.send('checks_dict', {'checks': json.loads(json.dumps(L['checks'], default=_jdefault))})
        o.gate('before_CHECKS_write')
    lines = {365: l365}


class _MainTiming(_Local):
    def l394(self, L):                      # timing payload captured before its native write; boundary stop after
        o = self.o
        payload = {'seed': L['seed'], 'outer_fold': L['outer_fold'], 'counts': L['counts'],
                   'seconds_stand_in_truth': round(L['t_truth'], 1), 'seconds_donor': round(L['t_donor'], 1),
                   'stats': json.loads(json.dumps(L['st'], default=_jdefault)), 'wall_seconds': round(time.time() - L['t0'], 1)}
        o.out.send('timing_payload', {'payload': payload})
        o.gate('timing_payload_captured')
        os._exit(0)                          # the native TIMING_C.json is not written (approved timing wrapper)
    lines = {394: l394}


class _Attempt(_Local):
    def on_call(self, frame):
        o = self.o
        folder = frame.f_locals.get('folder', '')
        o.attempt = os.path.basename(folder).replace('STAND-IN_', '')
        o.seed = None
        o.n_attempt += 1
        o.gate('attempt_start', folder=os.path.basename(folder), relabel=frame.f_locals.get('relabel') is not None)

    def l259(self, L):                      # after select_womd_history (before the optional relabel)
        o = self.o
        o.send('truth', {'ids': list(L['truth'].keys()), 'per_id_sha256': {w: canon(v) for w, v in L['truth'].items()}},
               {'future': np.stack([L['truth'][w] for w in L['dev'].window_id])})

    def l261(self, L):                      # after relabel: the final table the attempt uses
        o = self.o
        if self.o.mutation is not None:
            self.o.mutation('final_table', L)
        dev = L['dev']
        o.send('final_table', {'window_id': list(dev.window_id), 'n': int(dev.n), 'cache_ids_n': len(L['cache'].ids)},
               {'fold': np.asarray(dev.fold, dtype=np.int64), 'v0': dev.v0, 'L': np.asarray(dev.L, dtype=np.int64),
                'repl': np.asarray(dev.repl), 'superset_index': np.asarray(dev.superset_index, dtype=np.int64),
                'day': np.asarray(dev.day, dtype=np.int64), 'rec': np.asarray(dev.rec, dtype=np.int64),
                'pos': np.asarray(L['pos'], dtype=np.int64), 'offsets': np.asarray(L['offsets'], dtype=np.int64),
                'common': L['common'], 'ctx': L['ctx']})

    def l262(self, L):                      # after first_donor
        self.o.send('donor', {}, {'donor': np.asarray(L['donor'], dtype=np.int64)})

    def l289(self, L):                      # before save_json(SUMMARY)
        o = self.o
        o.seed = None
        o.send('summary_dict', {'summary': json.loads(json.dumps(L['summary'], default=_jdefault))})
        o.gate('before_SUMMARY_write')
    lines = {259: l259, 261: l261, 262: l262, 289: l289}

    def on_return(self, frame, value):
        self.o.send('attempt_returned', {})


class _RunSeed(_Local):
    def on_call(self, frame):
        o = self.o
        o.seed = int(frame.f_locals['seed'])
        o.gate('seed_start')

    def on_return(self, frame, value):
        o = self.o
        if value is None:
            return
        r, st = value
        if r is None:                        # timing mode
            o.send('seed_stats', {'stats': json.loads(json.dumps(st, default=_jdefault))})
            return
        arrays = {k: np.asarray(v) for k, v in r['arrays'].items()}
        o.send('seed_result', {'params': json.loads(json.dumps(r['params'], default=_jdefault)),
                               'checks': json.loads(json.dumps(r['checks'], default=_jdefault)),
                               'stats': json.loads(json.dumps(st, default=_jdefault)), 'columns': list(r['arrays'])},
               arrays)
        o.out.send('seed_result#digest', {'attempt': o.attempt, 'seed': o.seed,
                                          'digests': {k: canon(v) for k, v in arrays.items()}})
        o.gate('before_seed_writes')        # CSV, PARAMS, SEED_CHECKS of this seed follow in attempt()


class _LoadSeed(_Local):
    def l83(self, L):                       # after assemble: the actual CSV-derived rows used for X
        o = self.o
        o.send('x_assembly', {'feat_dir': os.path.basename(L['feat_dir'])},
               {'summary_rows': L['summary'], 'rep': L['rep'], 'pos': np.asarray(L['pos'], dtype=np.int64)})
    lines = {83: l83}

    def on_return(self, frame, value):
        o = self.o
        X, Y0, E, s0_ade, acts, n_act = value
        dig = {str(k): canon(v['Y']) for k, v in acts.items()}
        aux = {str(k): canon(v['M6']) + ':%d' % int(v['k0']) for k, v in acts.items()}
        rows = {str(k): int(v['row_offset']) for k, v in acts.items()}
        kinds = {str(k): canon(np.asarray(v['kind'], dtype=np.int64)) for k, v in acts.items()}
        o.out.send('load_seed_digests', {'attempt': o.attempt, 'seed': o.seed, 'menu_sha256': dig, 'M6k0': aux,
                                         'row_offset': rows, 'kind_sha256': kinds, 'n_act': int(n_act)})
        o.send('load_seed', {}, {'X': X, 'Y0': Y0, 'E': E, 'S0_ADE': s0_ade})


class _LedgerLoad(_Local):
    def on_call(self, frame):
        self.digest = None

    def on_return(self, frame, value):
        o = self.o
        L = frame.f_locals
        row = L['row']
        if value is None:
            return
        meta = {'i': int(L['i']), 'scenario_id': row['scenario_id'], 'superset_index': int(row['superset_index']),
                'file': row['file'], 'index_sha256': row['sha256'], 'actual_sha256': _LAST_SHA.get(str(L['path'])),
                'keys': list(value.keys())}
        if o.full():
            meta['array_sha256'] = {k: canon(v) for k, v in value.items()}
        o.out.send('shard_load', dict(meta, attempt=o.attempt, seed=o.seed))


_LAST_SHA = {}


class _CheckSha(_Local):
    def on_return(self, frame, value):
        if value is not None:
            _LAST_SHA.clear()
            _LAST_SHA[str(frame.f_locals['path'])] = value


class _Summarize(_Local):
    def l217(self, L):                      # single-line statement after draws (214) and same (215-216)
        self.o.send('draws', {'shape': list(L['draws'].shape), 'dtype': L['draws'].dtype.str}, {'draws': L['draws']})
        if self.o.mutation is not None:
            self.o.mutation('same', L)
        same = L['same']
        self.o.send('same_scene', {'keys': list(same)}, {k: v for k, v in same.items()})

    def l218(self, L):
        self.o.out.send('delta', {'attempt': self.o.attempt, 'delta': float(L['delta'])})
    lines = {217: l217, 218: l218}


class _Estimate(_Local):
    def l55(self, L):
        self.vals = canon(L['values'])
        self.means = canon(L['sample_means'])
        self.dr = canon(L['draws'])

    def on_return(self, frame, value):
        if value is None:
            return
        self.o.out.send('estimate', {'attempt': self.o.attempt, 'values_sha256': self.vals, 'draw_means_sha256': self.means,
                                     'draws_sha256': self.dr, 'level': float(frame.f_locals['level']),
                                     'result': {k: float(v) for k, v in value.items()}})
    lines = {55: l55}


class _Fit(_Local):
    def on_return(self, frame, value):
        L = frame.f_locals
        if 'm' not in L:                     # cached fit, no new training set
            return
        K, alpha = L['key']
        f = value
        self.o.out.send('ridge_fit', {'attempt': self.o.attempt, 'seed': self.o.seed, 'key': _key(K), 'alpha': float(alpha),
                                      'train_mask_sha256': canon(np.asarray(L['m'])), 'n_train': int(np.sum(L['m'])),
                                      'mu': canon(f.mu), 'sd': canon(f.sd), 'keep': canon(f.keep), 'ybar': canon(f.ybar),
                                      'beta': canon(f.beta)})


class _Fields(_Local):
    seen = set()

    def on_return(self, frame, value):
        o = self.o
        arm, a, alpha = frame.f_locals['key']
        sk = (o.attempt, o.seed, arm, int(a), float(alpha))
        if sk in _Fields.seen:                       # memoized return of an already observed field
            return
        _Fields.seen.add(sk)
        if arm == 'N4' and int(a) == 0 and float(alpha) == 10.0:
            o.send('N4_probe', {'a': 0, 'alpha': 10.0}, {'u': value['u'], 'g': value['g']})
        elif arm == 'N6':
            o.send('N6_field', {'a': int(a), 'alpha': float(alpha)}, {k: value[k] for k in ('V', 'mk', 'has', 'ip')})


class _SArm(_Local):
    def l289(self, L):
        o = self.o
        o.send('S_cands', {'arm': L['store_nm'], 'a': int(L['a']), 'cands': [_plain(c) for c in L['cands']],
                           'chosen': _plain(L['ch'])}, {'tr': L['tr'], 'te': L['te']})

    def l294(self, L):
        o = self.o
        o.send('S_outer', {'arm': L['store_nm'], 'a': int(L['a']), 'tau': float(L['ch']['tau'])},
               {'on': L['on'], 'te': L['te'], 's_lane': L['s_'], 'j_lane': L['j_'], 'u_lane': L['u_']})
    lines = {289: l289, 294: l294}


class _ScoreExt(_Local):
    def on_call(self, frame):
        o = self.o
        L = frame.f_locals
        if o.mutation is not None:
            o.mutation('score_ext_call', L)
        o.send('score_ext_args', {'workers': int(L['workers']), 'chunk': int(L['chunk']), 'folds_run': L['folds_run'],
                                  'strict_tables': bool(L['strict_tables']), 'n6_1se_units': getattr(L['n6_1se_units'], '__name__', None),
                                  'n_acts': len(L['acts'])},
               {'donor': np.asarray(L['donor'], dtype=np.int64), 'X': L['X'], 'Y0': L['Y0'], 'E': L['E'],
                'keep0': L['keep_of'](0), 'keep1': L['keep_of'](1), 'keep2': L['keep_of'](2), 'keep3': L['keep_of'](3),
                'keep4': L['keep_of'](4)})

    def l176(self, L):
        o = self.o
        for K, v in L['tables'].items():
            o.send('table', {'key': _key(K)}, {'values': v})
        for K, v in L['strata10'].items():
            o.send('strata10', {'key': _key(K)}, {'strata': v})
        for K, v in L['R_of'].items():
            o.send('R_of', {'key': _key(K)}, {'R': v})
        o.send('baseline', {}, {'Rout': L['Rout'], 'Etil': L['Etil'], 'Gc': L['Gc'],
                                'ext_gain': L['ext_gain'] if L['ext_gain'] is not None else np.zeros(0)})

    def l206(self, L):
        o = self.o
        for al, d in L['BASEB'].items():
            for a, arr in d.items():
                o.send('BASEB', {'alpha': float(al), 'a': int(a)}, {'P': arr})

    def l229(self, L):
        o = self.o
        o.send('C_CG_cands', {'a': int(L['a']), 'cC': [_plain(c) for c in L['cC']], 'cG': [_plain(c) for c in L['cG']],
                              'chC': _plain(L['chC']), 'chG': _plain(L['chG'])}, {'te': L['te']})

    def l270(self, L):
        o = self.o
        for nm, (s_, j_, u_) in L['SS'].items():
            o.send('SS', {'arm': nm}, {'score': s_, 'j': j_, 'real': u_})

    def l309(self, L):                      # 'fcache = {}' (single line) after n6fit (306) and its check (307-308)
        o = self.o
        for K, fit in L['n6fit'].items():
            layers = sorted(fit)
            o.send('N6_fit', {'key': _key(K), 'layers': layers, 'm': [float(fit[k][1]) for k in layers]},
                   {'V': np.stack([fit[k][0] for k in layers]) if layers else np.zeros((0, 30, 2))})

    def l368(self, L):
        o = self.o
        o.send('N_cands', {'arm': L['full_nm'], 'a': int(L['a']), 'cands': [_plain(c) for c in L['cands']],
                           'chosen': _plain(L['ch'])}, {'tr': L['tr'], 'te': L['te']})

    def l371(self, L):
        o = self.o
        if L['full_nm'] in ('N6|F0',):
            o.send('N_outer', {'arm': L['full_nm'], 'a': int(L['a'])}, {'c': L['c'], 'sc': L['sc'], 'gi': L['gi'], 'ga': L['ga']})
        else:
            o.send('N_outer', {'arm': L['full_nm'], 'a': int(L['a'])}, {'sc': L['sc'], 'gi': L['gi'], 'ga': L['ga']})

    def l399(self, L):
        o = self.o
        o.send('N6_1se', {'a': int(L['a']), 'D': int(L['D']), 'se': float(L['se']), 'chosen': _plain(L['ch1']),
                          'rows': [_plain(c) for c in L['x']['rows']], 'n6_chosen': _plain(L['x']['ch'])},
               {'z': L['z'], 'zu': L['zu'], 'gii': L['gii'], 'gai': L['gai'], 'keep': L['x']['keep']})

    def l401(self, L):
        self.o.send('N6_1se_outer', {'a': int(L['a'])}, {'gi1': L['gi1'], 'ga1': L['ga1']})

    def l421(self, L):
        self.o.send('M1_ops', {'a': int(L['a'])}, {'te': L['te'], 'rh': L['rh'], 'on6': L['on6'], 'g': L['g_'], 'use': L['use']})

    def l424(self, L):
        te = L['te']
        self.o.send('M1_out', {'a': int(L['a'])}, {'cM1': L['cM1'], 'incM1_te': L['incM1'][te]})

    def l432(self, L):
        self.o.send('M2_ops', {'a': int(L['a'])}, {'te': L['te'], 'dte': L['dte'], 'hasd': L['hasd'], 'rhd': L['rhd'],
                                                  'ip2': L['ip2'], 'c2': L['c2'], 'aip2': L['aip2'], 'ok2': L['ok2'],
                                                  'gi2': L['gi2'], 'ga2': L['ga2']})
    lines = {176: l176, 206: l206, 229: l229, 270: l270, 309: l309, 368: l368, 371: l371, 399: l399, 401: l401,
             421: l421, 424: l424, 432: l432}

    def on_return(self, frame, value):
        o = self.o
        if value is None:
            return
        res = value
        arrays = {}
        for grp in ('totals', 'increments', 'acted'):
            for arm, v in getattr(res, grp).items():
                arrays['%s|%s' % (grp, arm)] = np.asarray(v)
        arrays['s_choice'] = np.asarray(res.s_choice)
        arrays['donor_choice'] = np.asarray(res.donor_choice)
        o.send('score_ext_result', {'per_fold': json.loads(json.dumps(res.per_fold, default=_jdefault)),
                                    'checks': json.loads(json.dumps(res.checks, default=_jdefault))}, arrays)


class _Worker(_Local):
    """Forked pass-2 worker, sampled recipient only: order of executed lines and digests of the consumed operands."""

    def on_call(self, frame):
        self.seq = []

    def __call__(self, frame, event, arg):
        try:
            if event == 'line':
                if not self.seq or self.seq[-1] != frame.f_lineno:
                    self.seq.append(frame.f_lineno)
            elif event == 'return' and arg is not None:
                L = frame.f_locals
                k, s_, d_ = arg
                rec = {'k': int(k), 'd': int(L['d']), 'lines': self.seq[:40], 'attempt': self.o.attempt, 'seed': self.o.seed, 'menu': canon(L['Y'])[:32],
                       'donor_menu': canon(L['Yd'])[:32] if 'Yd' in L else None, 'res5': canon(L['res5'])[:32],
                       'sS': canon(s_[0])[:32], 'jS': canon(s_[1])[:32], 'uS': canon(s_[2])[:32],
                       'sD': canon(d_[0])[:32], 'jD': canon(d_[1])[:32], 'uD': canon(d_[2])[:32], 'pid': os.getpid()}
                b = json.dumps(rec, sort_keys=True).encode()
                frame_bytes = len(b).to_bytes(8, 'little') + b
                if len(frame_bytes) <= 4000:
                    os.write(self.o.wrk.fd, frame_bytes)          # one write <= PIPE_BUF: atomic among workers
        except Exception:
            pass
        return self


_HANDLERS = {'attempt': _Attempt, 'run_seed': _RunSeed, 'load_seed': _LoadSeed, 'summarize': _Summarize,
             'main_run': _MainRun, 'main_timing': _MainTiming, 'score_ext': _ScoreExt, 'ledger_load': _LedgerLoad,
             'check_sha': _CheckSha, 'estimate': _Estimate, 'fit': _Fit, 's_arm': _SArm, 'fields': _Fields,
             'pass2_window': _Worker}
