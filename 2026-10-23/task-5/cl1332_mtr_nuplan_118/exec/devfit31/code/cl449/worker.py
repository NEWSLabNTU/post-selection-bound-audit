"""CL449 blind-fit worker (spec v0.2 'To write' item 1).  Started only by cl449/supervisor.py:

    python -I -B cl449/worker.py RUN_ROOT LAUNCH_ID SYSTEM PIPE_FD BINDING_FD LOCK_FD BINDING_SHA256 T0 DELAY PERIOD

The supervisor has taken the system lock (LOCK_FD, inherited: the exclusion survives either process), done the recovery
under it and created the private pending directory.  The binding arrives as the unnamed snapshot BINDING_FD (one read by
the supervisor; its SHA-256 is checked here).
Order of work (the phase boundary decides REFUSED versus FAILED):
  pre-truth  binding schema; code table; real mode: fixed identities and the release file (before any truth reader);
             imports; frozen grid literals; every label-free input (inputs.LabelFree); runtime / device check.
  truth      real: check_split gate, H5 byte hash, cl131.scoring.H5Truth; stand-in: synthetic labels.  One get per window;
             mask and shape checked, then the required 30 target xy must be finite (typed non-finite stop) before the
             scorer is called.
  fit        fitcore.run_section2 (section 2), pdiff.fit (section 5), seal.serialize, written into an UNNAMED file of the
             private pending directory, read back through the descriptor and verified, read permission removed.
  publish    at the first bound slot t_k = T0 + DELAY + k * PERIOD not earlier than now, the file is linked as
             pending/HANDOFF.bin and the record (with k) is written.  The supervisor commits.
Outward: exactly one wire record on PIPE_FD and the exit status.  stdout / stderr are /dev/null from the first statement;
warnings are ignored; tracebacks go nowhere; the process ends with os._exit.  A handled failure also waits for the next
slot before it exits.
"""
import os
import sys


def _quiet():
    """Process setup, first thing when run as the worker: fds 0-2 on /dev/null, Python streams on /dev/null, warnings and
    logging off, no traceback or unraisable hook output, core limit 0, umask 077."""
    fd = os.open(os.devnull, os.O_RDWR)
    for k in (0, 1, 2):
        os.dup2(fd, k)
    if fd > 2:
        os.close(fd)
    import logging
    import resource
    import warnings
    warnings.simplefilter('ignore')
    logging.disable(logging.CRITICAL)
    logging.raiseExceptions = False
    sys.stdout = sys.stderr = open(os.devnull, 'w')
    sys.excepthook = lambda *a: None
    sys.unraisablehook = lambda *a: None
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    os.umask(0o077)


if __name__ == '__main__':
    _quiet()

import hashlib  # noqa: E402
import json  # noqa: E402
import logging  # noqa: E402
import signal  # noqa: E402
import time  # noqa: E402
import warnings  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FROZEN = os.path.join(ROOT, 'frozen')
sys.path[:0] = [ROOT, os.path.join(FROZEN, 'cl259'), os.path.join(FROZEN, 'cl162v12'), os.path.join(FROZEN, 'cl131'),
                os.path.join(FROZEN, 'wfledger')]
SCORER_DIR = os.path.join(FROZEN, 'scorer')

from cl449 import codefiles, wire, realbind  # noqa: E402

FIXTURES = ('controlled_failure', 'nonfinite', 'library_exception', 'library_warning', 'partial_write',
            'force_1se_undefined', 'kill_after_link', 'segv', 'truth_nan', 'late_completion',
            'pause_before_commit', 'kill_supervisor_before_receipt', 'kill_supervisor_after_receipt')   # stand-in only
FULL_RECORDINGS_SHA256 = '8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df'


class Refuse(Exception):
    pass


class RefuseNonFinite(Exception):
    pass


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def need(cond):
    if not cond:
        raise Refuse()


def sleep_until(t):
    while True:
        d = t - time.time()
        if d <= 0:
            return
        time.sleep(min(d, 30.0))


def noise():
    """Fixture only: text on every channel a library could use; all of it must end in /dev/null."""
    import numpy as np
    print('fixture stdout text')
    print('fixture stderr text', file=sys.__stderr__)
    warnings.warn('fixture warning')
    np.float64(1.0) / np.float64(0.0)
    os.write(1, b'fixture fd1 text\n')
    os.write(2, b'fixture fd2 text\n')
    logging.getLogger('fixture').error('fixture log record')


# ================================================================================================ binding / release
def load_binding(raw, system, run_root):
    b = json.loads(raw.decode('utf-8'))
    need(b.get('schema') == 'cl449-blindfit-binding-v1' and int(b['system']) == system)
    need(b['mode'] in ('standin', 'real'))
    lab = b['labels']
    if b['mode'] == 'real':
        need(lab['kind'] == 'real' and b.get('fixture') is None and realbind.real_binding_ok(b, run_root))
    else:
        need(lab['kind'] == 'standin' and lab['family'] in ('A', 'B', 'C', 'D') and int(lab['label_seed']) >= 0)
        need(b.get('fixture') is None or b['fixture'] in FIXTURES)
    return b


def slot_time(slots, k):
    t0, delay, period = slots
    return t0 + delay + k * period


def next_slot(slots, t):
    t0, delay, period = slots
    if t <= t0 + delay:
        return 0
    return int(-(-(t - t0 - delay) // period))


def read_snapshot(fd):
    size = os.fstat(fd).st_size
    data = b''
    while len(data) < size:
        chunk = os.pread(fd, size - len(data), len(data))
        if not chunk:
            break
        data += chunk
    return data


def truth_pass(tr, window_ids, Y0, ES, np, fitcore):
    """One get per window.  Mask: 1-D, >= 30 binary bits, the first 30 all valid; target: 2-D, >= 30 rows, >= 2 columns;
    the required first-30 xy must be finite (typed non-finite stop, review finding 5) before the scorer is called."""
    n = len(window_ids)
    E = np.empty((n, 30, 2))
    J0 = np.empty(n)
    for k, w in enumerate(window_ids):
        gt, mask = tr.get(w)
        m = np.asarray(mask)
        if m.ndim != 1 or len(m) < 30 or not np.all(np.isin(m[:30], [0, 1])) or not m[:30].astype(bool).all():
            raise fitcore.FitStop('scoring mask')
        g = np.asarray(gt)
        if g.ndim != 2 or g.shape[0] < 30 or g.shape[1] < 2:
            raise fitcore.FitStop('target shape')
        y = g[:30, :2].astype(np.float64)
        if not np.all(np.isfinite(y)):
            raise fitcore.NonFiniteStop()
        E[k] = Y0[k] - y
        J0[k] = ES.ade(Y0[k], np.asarray(gt, dtype=np.float64), m[:30])      # Y0 is the Top-1 of all 64 queries
    return E, J0


class NanTruth:
    """Stand-in fixture: one window's target comes back writer-shaped (60 x 4, mask 60) with NaN in valid xy."""

    def __init__(self, tr, wid):
        self.tr, self.wid, self.gets, self.gate = tr, wid, 0, tr.gate

    def get(self, w):
        import numpy as np
        gt, mask = self.tr.get(w)
        self.gets += 1
        if w != self.wid:
            return gt, mask
        g = np.zeros((60, 4), dtype=np.float32)
        g[:30, :2] = np.asarray(gt)[:30, :2]
        g[7, 0] = np.nan
        return g, np.ones(60, dtype=np.float32)

    def close(self):
        self.tr.close()


def check_release(b, bsha, code_sha, system):
    """Real mode only.  The release file must exist and name this binding, this code manifest and this system."""
    p = b['labels']['release_path']
    need(os.path.isfile(p))
    with open(p, 'rb') as f:
        rel = json.loads(f.read().decode('utf-8'))
    need(rel.get('schema') == 'cl449-release-v1' and int(rel.get('system', 0)) == system
         and rel.get('binding_sha256') == bsha and rel.get('code_manifest_sha256') == code_sha
         and rel.get('phrase') == 'RELEASE-CL449-BLIND-FIT:%d:%s' % (system, bsha))


# ================================================================================================ the run
def run(st, braw, bsha, run_root, launch_id, system, slots):
    need(sha256_bytes(braw) == bsha)
    b = load_binding(braw, system, run_root)
    code_sha, code_table = codefiles.manifest(ROOT)
    need(b['code'] == code_table)
    pending = os.path.join(run_root, 'private', 'pending_s%d' % system)
    need(os.path.isdir(pending) and not os.path.lexists(os.path.join(pending, 'HANDOFF.bin')))
    if b['mode'] == 'real':
        check_release(b, bsha, code_sha, system)                   # before any truth reader
    fixture = b.get('fixture')
    hooks = {}
    if fixture == 'force_1se_undefined':
        hooks['force_1se_undefined'] = True
    if fixture == 'partial_write':
        hooks['partial_write'] = lambda: os.kill(os.getpid(), signal.SIGKILL)
    if fixture == 'late_completion':
        hooks['after_section2'] = lambda: time.sleep(100)
    # ---------------------------------------------------------------- imports (all text sinks already closed)
    import numpy as np
    from cl162 import core as PC
    from cl162 import features_v1 as FV
    from wfledger import ledger as LG
    from wfledger import history as HC
    from cl131 import common as CM
    from cl131 import scoring as SC
    from cl449 import fitcore, inputs, pdiff, seal, truth as TR
    ES = SC.load_ego_scorer(SCORER_DIR)
    fitcore.check_grids(PC)
    # ---------------------------------------------------------------- label-free inputs
    try:
        lf = inputs.LabelFree(PC, FV, LG, HC, b, system)
    except inputs.InputNonFinite:
        raise RefuseNonFinite()
    except inputs.InputRefused:
        raise Refuse()
    dev = lf.dev
    rt = b['runtime']
    import torch
    need(torch.__version__ == rt['torch'] and str(torch.version.cuda) == rt['cuda'] and np.__version__ == rt['numpy'])
    if rt['device'].startswith('cuda'):
        need(torch.cuda.is_available())
        torch.zeros(1, device=rt['device']).sum().item()
        device_name = torch.cuda.get_device_name(torch.device(rt['device']))
    else:
        device_name = 'cpu'
    need(device_name == rt['device_name'])
    # Check the original group map and the final-fit use before any H5 access.
    h5sha = None
    access = None
    if b['mode'] == 'real':
        lab = b['labels']
        with open(lab['unlock_path'], 'rb') as f:
            uraw = f.read()
        if sha256_bytes(uraw) != lab['unlock_sha256']:
            raise fitcore.FitStop('unlock')
        unlock = json.loads(uraw.decode('utf-8'))
        CM.check_split('dev', realbind.FIT_PURPOSE, unlock)                    # gate before the H5 is touched
        with open(lab['groups_path'], 'rb') as f:
            graw = f.read()
        if sha256_bytes(graw) != lab['groups_sha256']:
            raise Refuse()
        groups = json.loads(graw)
        need(sorted(groups) == sorted(dev.window_id) and len(set(groups.values())) == dev.n)
        need(lf.cache_header.get('h5_sha256') == lab['h5_sha256'])
        access = open(os.path.join(run_root, 'private', launch_id + '.access.jsonl'), 'xb', buffering=0)
        access.write(realbind._wire(dict(event='begin', system=system, purpose=realbind.FIT_PURPOSE,
                                         binding_sha256=bsha, code_sha256=code_sha, time_ns=time.time_ns())))
        os.fsync(access.fileno())
    st['phase'] = 'truth'
    tr = None
    try:
        if b['mode'] == 'real':
            if CM.sha256_file(CM.guard_path(lab['h5_path'])) != lab['h5_sha256']:
                raise fitcore.FitStop('h5')
            h5sha = lab['h5_sha256']
            tr = TR.RealTruth(SC, CM, lab['h5_path'], groups, dev.window_id, unlock)
        else:
            tr = TR.StandinTruth(b['labels'], system, dev.window_id, lf.Y0, dev.v0, lf.F0, lf.r_idx)
        if fixture == 'truth_nan':
            tr = NanTruth(tr, dev.window_id[int(lf.r_idx[0])])
        E, J0 = truth_pass(tr, dev.window_id, lf.Y0, ES, np, fitcore)
    finally:
        if tr is not None:
            tr.close()
        if access is not None:
            access.write(realbind._wire(dict(event='closed', gets=tr.gets if tr is not None else 0,
                                             h5_sha256=h5sha, time_ns=time.time_ns())))
            os.fsync(access.fileno())
            access.close()
    if tr.gets != dev.n:
        raise fitcore.FitStop('gets')
    del tr
    if not np.all(np.isfinite(E)) or not np.all(np.isfinite(J0)):
        raise fitcore.NonFiniteStop()
    if fixture == 'segv':
        os.kill(os.getpid(), signal.SIGSEGV)
    if fixture == 'nonfinite':
        E[int(lf.r_idx[0]), 0, 0] = np.nan          # caught by the fit's own finiteness checks (calibration medians)
    if fixture in ('library_warning', 'library_exception'):
        noise()
    if fixture == 'library_exception':
        np.linalg.solve(np.zeros((2, 2)), np.ones(2))
    # ---------------------------------------------------------------- section 2
    fd = fitcore.FitData(PC, dev, E, lf.F0, lf.YALL, lf.KIND)
    res = fitcore.run_section2(fd, hooks)
    if fixture == 'controlled_failure':
        raise fitcore.FitStop('fixture')
    # ---------------------------------------------------------------- section 5
    r_idx = lf.r_idx
    X20 = np.ascontiguousarray(lf.F0[:, :pdiff.N_COLS])
    p = pdiff.shares(dev, r_idx)
    pd = pdiff.fit(PC, X20, J0[r_idx], p, system, rt['device'], int(rt['threads']))
    # ---------------------------------------------------------------- handoff
    wids = [dev.window_id[int(k)] for k in r_idx]
    identity = {
        'entry_version': 'cl829-mtr-blindfit-1.1-cg', 'system': system, 'mode': b['mode'],
        'standin': {'family': b['labels']['family'], 'label_seed': int(b['labels']['label_seed'])} if b['mode'] == 'standin' else None,
        'checkpoint': {'run_id': b['inputs']['run_id'], 'sha256': b['inputs']['checkpoint_sha256']},
        'code_manifest_sha256': code_sha, 'code_files': code_table, 'binding_sha256': bsha,
        'inputs': {'features_manifest': b['inputs']['features_manifest_sha256'], 'features_files': b['inputs']['features_files'],
                   'folds_csv': b['inputs']['folds_csv_sha256'], 'ledger_header': b['inputs']['ledger_header_sha256'],
                   'ledger_index': b['inputs']['ledger_index_sha256'], 'cache_index': b['inputs']['cache_index_sha256'],
                   'input_list': b['inputs']['input_list_sha256'], 'groups': b['labels'].get('groups_sha256'),
                   'window_manifest_sha256': lf.cache_header.get('window_manifest_sha256'),
                   'full_recordings_sha256_bound_not_opened': FULL_RECORDINGS_SHA256, 'h5_sha256': h5sha,
                   'source_request_sha256': b.get('source_request_sha256'),
                   'unlock_sha256': b['labels'].get('unlock_sha256'), 'scorer_sha256': {
                       'ego_scorer.py': SC.EGO_SCORER_SHA256, 'reference_predictors.py': SC.REFERENCE_PREDICTORS_SHA256}},
        'f0_columns': lf.f0_names, 'pdiff_columns': lf.f0_names[:pdiff.N_COLS],
        'frame_order': 'output frames +0.1..+3.0 s (30), (x, y) in m, predictor output frame',
        'fold_derivation': "folds.csv: per city stratum, days ordered by SHA-256 of UTF-8 'selector-fold-v1|'+vehicle_day, "
                           "folds 0..4 cyclic from 0; verified against the evaluation table",
        'weights': 'U and rates: window -> recording -> day equal (PC.agg3, fsum) over all evaluation windows, zero-extended; '
                   'C-med and ridge: equal training windows; P_diff: 1/(recordings of day x windows of recording) on the full '
                   'evaluated population, normalized once over the retained rows (fsum)',
        'grids': {'alpha': list(fitcore.ALPHAS), 'kappa': list(fitcore.KAPPAS), 'lambda': list(fitcore.LAM8),
                  'rho': list(fitcore.RHOS), 'sel_tol_mm': fitcore.SEL_TOL_MM},
        'pdiff_training': {'rows': int(len(r_idx)), 'window_ids_sha256': sha256_bytes('\n'.join(wids).encode('utf-8')),
                           'normalized_weights_sha256': sha256_bytes(np.ascontiguousarray(p).tobytes()),
                           'x20_sha256': sha256_bytes(X20.tobytes()), 'derived_seed': pd['seed'],
                           'init_seed': pd['init_seed'], 'sampling': 'PCG64(SeedSequence([seed, 2]))',
                           'init': 'SeedSequence([seed, 1]) uint64 mod 2^63 -> torch.manual_seed in fork_rng on CPU',
                           'optimizer': 'AdamW lr 1e-3 betas (0.9, 0.999) eps 1e-8 weight_decay 1e-4, no clipping',
                           'updates': pd['n_updates'], 'batch': pd['batch'], 'draw': 'PC.weighted_draw on cumsum(p)',
                           'loss': 'batch mean squared error, FP32', 'target': 'native S0 Top-1 J (mm) / 100 -> FP32'},
        'runtime': {'python': sys.version.split()[0], 'numpy': np.__version__, 'torch': torch.__version__,
                    'cuda': str(torch.version.cuda), 'cudnn': int(torch.backends.cudnn.version() or 0),
                    'device': rt['device'], 'device_name': device_name, 'threads': int(rt['threads']),
                    'cublas_workspace_config': rt['cublas_workspace_config']},
        'first_round_references': 'bound separately by the label-free apply entry (spec 6.7); not part of this fit',
        'apply_and_analysis_code': 'bound separately in the 7b release binding (CL449 supplement 01, item 1); not part of '
                                   'this fit',
    }
    arrays = seal.handoff_arrays(res, pd)
    data = seal.serialize(arrays, identity)
    fd = os.open(pending, os.O_TMPFILE | os.O_RDWR, 0o600)          # unnamed: no name, no length, no time outside
    seal.write_fd(fd, data, hooks)
    back = seal.read_fd(fd, len(data))
    if back != data:
        raise seal.SealError('read-back bytes')
    digest = seal.verify(back, arrays, identity, res, pd)
    os.fsync(fd)
    os.fchmod(fd, 0)                                                 # read permission goes before the file gets a name
    k = next_slot(slots, time.time())
    sleep_until(slot_time(slots, k))
    dfd = os.open(pending, os.O_PATH | os.O_DIRECTORY)              # O_PATH: pending is write-only (0300)
    try:                                                             # linkat(AT_SYMLINK_FOLLOW) via dst_dir_fd
        os.link('/proc/self/fd/%d' % fd, 'HANDOFF.bin', dst_dir_fd=dfd, follow_symlinks=True)
    finally:
        os.close(dfd)
    os.close(fd)
    seal.fsync_dir(pending)
    if fixture == 'kill_after_link':
        os.kill(os.getpid(), signal.SIGKILL)                        # linked, no record: the supervisor retains it unread
    return {'counts': lf.fold_counts, 'fallbacks': res['fallbacks'], 'm': res['n6_1se']['m'], 'handoff': digest,
            'h5': h5sha, 'slot': k}

def main(argv):
    run_root, launch_id, system = argv[1], argv[2], int(argv[3])
    wfd, bfd, lockfd, bsha = int(argv[4]), int(argv[5]), int(argv[6]), argv[7]
    slots = (int(argv[8]), int(argv[9]), int(argv[10]))
    st = {'phase': 'pre', 'lock': lockfd}
    try:
        out = run(st, read_snapshot(bfd), bsha, run_root, launch_id, system, slots)
        rec, code = wire.pack(0, system, out['counts'], out['fallbacks'], 0, out['m'], out['handoff'], out['h5'],
                              out['slot']), 0
    except BaseException as e:                                       # noqa: B902 - every stop maps to the bound status
        nonfinite = None
        if st['phase'] == 'pre':
            code = 2
            if isinstance(e, RefuseNonFinite):
                nonfinite = 1
        else:
            code = 3
            if type(e).__name__ == 'NonFiniteStop':
                nonfinite = 1
            try:
                sleep_until(slot_time(slots, next_slot(slots, time.time())))
            except BaseException:                                    # noqa: B902
                pass
        rec = wire.pack(code, system, nonfinite=nonfinite)
    try:
        os.write(wfd, rec)
    except BaseException:                                            # noqa: B902
        pass
    return code

if __name__ == '__main__':
    try:
        c = main(sys.argv)
    except BaseException:                                            # noqa: B902
        c = 3
    os._exit(c)
