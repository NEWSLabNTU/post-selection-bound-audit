"""DIAGNOSTIC ONLY (not the section-2 smoke, not evidence of a pass): the same smoke with TORCHINDUCTOR_CACHE_DIR set
in-process, to find any further real-mode-only failure beyond the getpass.getuser() KeyError.

CL308 resume 3, section 2: guard check and real-mode smoke on 241 (run inside the sandbox via stage.sh).

Not part of the pinned code: lives in work/smoke/.  Imports the deployed modules unchanged.
1. Guard check after install_guards: find_spec of the three blocked names is None; importing each raises ImportError;
   with the h5py sentinel removed `import h5py` is still blocked (by _Blocker); the sentinel is restored.
2. Real-mode smoke, seed 20261006, real checkpoint and the real load_adapter (torch deterministic algorithms):
   R path (cmd_r), V path (cmd_v) and the positive path (run_partition, N1 a0).  The adapter is wrapped so that the
   run stops right after the first real forward call returns: nothing is compared, no shard is written, no receipt.
   Recorded: the call stack at the stop, exceptions, seconds, peak GPU memory.
Writes work/smoke/SMOKE_RESULT.json (exclusive create).  Exit 0 only if every check holds.
"""
import os as _os
_os.environ['TORCHINDUCTOR_CACHE_DIR'] = '/home/thsxw/cl131/cl308_womd_noise_w1/work/smoke/diag_inductor_cache'
import argparse
import importlib
import importlib.util
import json
import os
import sys
import time
import traceback

CODE = '/home/thsxw/cl131/cl308_womd_noise_w1/code'
SMOKE = '/home/thsxw/cl131/cl308_womd_noise_w1/work/smoke'
sys.path.insert(0, CODE)
import cl308_common as C  # noqa: E402  (install_guards runs here)

SEED = '20261006'
res = {'diagnostic': 'TORCHINDUCTOR_CACHE_DIR set in-process', 'started': C.now(), 'pid': os.getpid(), 'python': sys.version.split()[0]}


# ------------------------------------------------------------------------------------------------ 1. guard check
def guard_check():
    g = {}
    for n in C.BLOCKED:
        r = {'sentinel_none': (n in sys.modules and sys.modules[n] is None)}
        r['find_spec'] = repr(importlib.util.find_spec(n))
        try:
            importlib.import_module(n)
            r['import_module'] = 'NOT BLOCKED'
        except ImportError as e:
            r['import_module'] = '%s: %s' % (type(e).__name__, e)
        try:
            exec('import %s' % n, {})
            r['import_statement'] = 'NOT BLOCKED'
        except ImportError as e:
            r['import_statement'] = type(e).__name__
        try:
            importlib.util.find_spec(n + '.sub')
            r['submodule_probe'] = 'no exception'
        except ModuleNotFoundError as e:
            r['submodule_probe'] = type(e).__name__
        g[n] = r
    saved = sys.modules.pop('h5py')
    try:
        import h5py  # noqa: F401
        g['h5py_without_sentinel'] = 'NOT BLOCKED'
    except ImportError as e:
        g['h5py_without_sentinel'] = '%s: %s' % (type(e).__name__, e)
    finally:
        sys.modules['h5py'] = saved
    g['h5py_sentinel_restored'] = 'h5py' in sys.modules and sys.modules['h5py'] is None
    g['passed'] = (all(g[n]['find_spec'] == 'None' and g[n]['sentinel_none'] and
                       g[n]['import_module'] != 'NOT BLOCKED' and g[n]['import_statement'] != 'NOT BLOCKED'
                       for n in C.BLOCKED)
                   and g['h5py_without_sentinel'].startswith('ImportError: CL308 worker: import of h5py is blocked')
                   and g['h5py_sentinel_restored'])
    return g


res['guard'] = guard_check()

# ------------------------------------------------------------------------------------------------ 2. real-mode smoke
import cl308_gpu as G  # noqa: E402
import cl308_forward as F  # noqa: E402

G.CTX['stub'] = False
G.CTX['root'] = os.path.join(SMOKE, 'diag_root')          # V's temp dir / gates dir go here, never into work/gates
os.makedirs(G.gates_dir(), exist_ok=True)


class SmokeStop(Exception):
    pass


class StopAfterFirstForward:
    """Wraps the real (Finite) adapter: the first forward runs for real, then the run is stopped."""

    def __init__(self, ad):
        self.ad, self.identity = ad, ad.identity
        self.rec = None

    @property
    def calls(self):
        return self.ad.calls

    def forward(self, *a):
        import torch
        torch.cuda.synchronize()
        t0 = time.time()
        t, p = self.ad.forward(*a)
        torch.cuda.synchronize()
        stack = [{'file': os.path.basename(f.filename), 'function': f.name, 'line': f.lineno}
                 for f in traceback.extract_stack()[:-1] if f.filename.startswith(CODE)]
        self.rec = {'forward_seconds': round(time.time() - t0, 3), 'batch_rows': int(a[0].shape[0]),
                    'out_shapes': [list(t.shape), list(p.shape)], 'stopped_after': 'first forward returned',
                    'call_stack': stack, 'max_allocated': int(torch.cuda.max_memory_allocated()),
                    'max_reserved': int(torch.cuda.max_memory_reserved())}
        raise SmokeStop()


cache = {}
real_load = G.load_adapter


def load_once(seed):
    if seed not in cache:
        t0 = time.time()
        cache[seed] = real_load(seed)
        res['load_adapter'] = {'seconds': round(time.time() - t0, 2), 'env': cache[seed][1]}
    return cache[seed]


def run_path(name, fn):
    import torch
    torch.cuda.reset_peak_memory_stats()
    ad, env = load_once(SEED)
    w = StopAfterFirstForward(ad)
    G.load_adapter = lambda seed: (w, env)
    t0 = time.time()
    r = {}
    try:
        fn(w)
        r['outcome'] = 'returned without reaching a forward call'
    except SmokeStop:
        r['outcome'] = 'stopped after the first real forward'
    except BaseException as e:  # noqa: B902
        r['outcome'] = 'exception'
        r['exception'] = '%s: %s' % (type(e).__name__, e)
        r['traceback'] = traceback.format_exc()[-3000:]
    finally:
        G.load_adapter = real_load
    r['seconds'] = round(time.time() - t0, 3)
    r['forward'] = w.rec
    r['passed'] = r['outcome'] == 'stopped after the first real forward' and w.rec is not None
    res['paths'][name] = r
    C.log('smoke %s: %s' % (name, json.dumps({k: r[k] for k in ('outcome', 'seconds', 'passed')})))


def path_r(w):
    G.cmd_r(argparse.Namespace(seed=SEED, windows=None))


def path_v(w):
    G.cmd_v(argparse.Namespace(seed=SEED, windows=None))


def path_pos(w):
    ro = C.Roster()
    out_dir = os.path.join(SMOKE, 'diag_root', 'pos', SEED, 'N1', '0')
    F.run_partition(ro, SEED, 'N1', 0, w, out_dir, {'smoke': True})


res['paths'] = {}
if res['guard']['passed']:
    try:
        import torch
        res['torch'] = torch.__version__
        res['cuda'] = torch.version.cuda
        for name, fn in (('R', path_r), ('V', path_v), ('POS_N1_a0', path_pos)):
            run_path(name, fn)
    except BaseException as e:  # noqa: B902
        res['setup_exception'] = '%s: %s' % (type(e).__name__, e)
        res['setup_traceback'] = traceback.format_exc()[-3000:]
res['blocked_in_sys_modules_not_none'] = [n for n in C.BLOCKED if sys.modules.get(n, None) is not None]
res['passed'] = bool(res['guard']['passed'] and len(res['paths']) == 3 and
                     all(r['passed'] for r in res['paths'].values()) and not res['blocked_in_sys_modules_not_none'])
res['finished'] = C.now()
p = os.path.join(SMOKE, 'SMOKE_DIAG_RESULT.json')
C.write_new(p, (json.dumps(res, indent=1, sort_keys=True, default=str) + '\n').encode('utf-8'))
C.log('SMOKE_DIAG passed=%s %s' % (res['passed'], C.sha256_file(p)))
sys.exit(0 if res['passed'] else 2)
