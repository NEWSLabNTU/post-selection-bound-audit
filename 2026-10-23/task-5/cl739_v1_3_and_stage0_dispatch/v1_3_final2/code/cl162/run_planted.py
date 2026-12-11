"""CL739 v1.3: the derived entry of the planted-signal control (ADDENDUM_05 frozen dcd7b4bc..., family 2 per
ADDENDUM_06 draft v0.2 s1).  One process = one group = (policy, family, draw, form, level) on the three systems.

Order of operations (addendum 05 s1, s7):
 1. read HEADER.json once; a real table (synthetic false + REAL_MARKER) needs the CL739 unlock (UNLOCK_FORMAT below),
    checked field by field against the header bytes, the frozen addendum 05 SHA and the SHA-256 of the files passed as
    --addendum05 / --freeze-record / --feasibility-record, all BEFORE any label array is read; a v1 unlock
    (cl162-real-label-unlock-v1) is refused.  Synthetic tables open exactly as in v1.2 (no unlock consulted).
 2. derive the table in memory (cl162.planted.derive); nothing derived is written; the derived header is the opened
    header (a real table stays unmarked) plus the derivation record in CONFIG.json.
 3. the five outer folds' nested program only (no final five-fold selection, no 40-day fit), G_direct or P_del; the
    derived labels reach the training targets, the inner selection and the outer-fold scoring because the derived
    table is the only table nested() and the reporter see.
 4. writes (all new, --out must not exist): CONFIG.json, actions/<policy>_s<sys>.csv, selection/<policy>_s<sys>.json
    (nested part, as v1.2), scores/ (G_direct E-sel vector, P_del 14-slot scores per outer fold), rswap/ (per-window
    R_swap U on family-1 zero tables), report_planted.json, fits.jsonl, DONE.json, MANIFEST.json.
 stdout: nothing; stderr: step names, elapsed seconds and memory only (no number computed from gains).
"""
import argparse
import copy
import hashlib
import json
import math
import os
import platform
import sys
try:
    import resource
except ImportError:
    resource = None
import time
from contextlib import contextmanager

import numpy as np

from . import core as C
from . import labels as LB
from . import planted as P
from . import report as RP
from .run_pipeline import write_actions

UNLOCK_FORMAT = 'cl739-planted-derivation-unlock-v1'
UNLOCK_KEYS = ('label_header_sha256', 'slice_header_sha256', 'addendum05_sha256', 'freeze_record_v1_3_sha256',
               'feasibility_record_sha256', 'addendum07_sha256')
# r4 (CL739 supplement 08 s1 item 3): the frozen addendum 07 the section-3 readings follow is bound by the unlock key
# addendum07_sha256 and checked against the package copy below (at freeze: the exact frozen bytes; until then a test
# value).  Never a constant in code.
ADDENDUM07_BOUND = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'inputs', 'addendum07_bound.md')
S07_TIMEOUT_S = 3600      # basis: section-3 duration of the identity runs on 241, supp 07-09 (tools/s3_durations.py): G_direct max 214.5 s, P_del max 33.3 s; 3600 s = 16.8x the max
FEAS_LINE = 'CL739-FAMILY2 %s: '                     # machine line of the signed feasibility record (see freeze record)
DEFAULT_BUDGETS = '1000,3000,10000'
ITEM5_KEYS = ('5_ind_D<0', '5_ind_D<-Delta', '5_ind_D>Delta', '5_share_of_acted_D<0', '5_share_of_acted_D<-Delta',
              '5_share_of_acted_D>Delta')
RSWAP_SHARE_KEYS = ('share_D<0', 'share_D<-Delta', 'share_D>Delta')


class Refused(RuntimeError):
    """The derived entry refuses to run (unlock, binding, argument); nothing past the check is read or run."""


def sha256_file(path):
    return C.sha256_file(path)


def feasibility(path):
    """Parse the machine lines 'CL739-FAMILY2 G_direct: 可行|不可行' / 'CL739-FAMILY2 P_del: ...' (exactly one each)."""
    with open(path, encoding='utf-8') as f:
        lines = f.read().splitlines()
    out = {}
    for pol in ('G_direct', 'P_del'):
        hit = [ln[len(FEAS_LINE % pol):].strip() for ln in lines if ln.startswith(FEAS_LINE % pol)]
        if len(hit) != 1 or hit[0] not in ('可行', '不可行'):
            raise Refused('feasibility record: need exactly one line "%s可行|不可行"' % (FEAS_LINE % pol))
        out[pol] = hit[0] == '可行'
    return out


def check_unlock(header_bytes, header, a):
    """All CL739 unlock checks; called before any array is opened.  Returns the parsed unlock."""
    if not a.unlock:
        raise Refused('real label table: the CL739 derivation unlock (--unlock) is required')
    try:
        with open(a.unlock, encoding='utf-8') as f:
            u = json.load(f)
    except (OSError, ValueError) as e:
        raise Refused('unlock unreadable: %s' % e)
    if not isinstance(u, dict) or u.get('format') != UNLOCK_FORMAT or u.get('accept_real_labels') is not True:
        raise Refused('unlock is not a %s unlock (format %r)' % (UNLOCK_FORMAT, u.get('format') if isinstance(u, dict) else None))
    for k in UNLOCK_KEYS:
        if k not in u:
            raise Refused('unlock lacks %s' % k)
    if u['label_header_sha256'] != hashlib.sha256(header_bytes).hexdigest():
        raise Refused('unlock names a different label table (HEADER.json SHA)')
    sl = header.get('slices')
    if not isinstance(sl, list) or u['slice_header_sha256'] != [x.get('header_sha256') if isinstance(x, dict) else None
                                                                for x in sl]:
        raise Refused('unlock does not name the slice headers this table binds')
    if u['addendum05_sha256'] != P.ADDENDUM05_SHA256:
        raise Refused('unlock names an addendum 05 SHA other than the frozen dcd7b4bc...')
    for key, path in (('addendum05_sha256', a.addendum05), ('freeze_record_v1_3_sha256', a.freeze_record),
                      ('feasibility_record_sha256', a.feasibility_record)):
        if not path or not os.path.isfile(path):
            raise Refused('the file bound by %s was not passed' % key)
        if sha256_file(path) != u[key]:
            raise Refused('%s: the passed file differs from the unlock' % key)
    if not os.path.isfile(ADDENDUM07_BOUND):
        raise Refused('the bound addendum 07 copy %s is missing' % ADDENDUM07_BOUND)
    if sha256_file(ADDENDUM07_BOUND) != u['addendum07_sha256']:
        raise Refused('addendum07_sha256: the bound addendum 07 copy differs from the unlock')
    return u


def addendum07_binding(real, unlock):
    """The addendum 07 digest the section-3 readings record: from the unlock (real tables, already checked) or, for
    synthetic tables (no unlock consulted), the SHA-256 of the package copy marked as a test value."""
    if real:
        return {'addendum07_sha256': unlock['addendum07_sha256'], 'binding': 'CL739 unlock key addendum07_sha256'}
    sha = sha256_file(ADDENDUM07_BOUND) if os.path.isfile(ADDENDUM07_BOUND) else None
    return {'addendum07_sha256': sha, 'binding': 'synthetic table: package copy inputs/addendum07_bound.md '
                                                 '(test value until the frozen addendum 07 is bound)'}


def open_real(path, feat_dir, header_bytes, header, unlock):
    """labels.open_label_table's real branch with the CL739 unlock already checked (same checks, same order)."""
    if header.get('format') != LB.FORMAT:
        raise LB.LabelRefused('unknown label table format %r' % header.get('format'))
    if header.get('binding') != LB.feature_binding(feat_dir):
        raise LB.LabelRefused('label table is bound to a different feature table')
    out = {'header': header}
    for name in LB.ARRAYS:
        p = os.path.join(path, name + '.npy')
        spec = header['arrays'][name]
        if LB.sha256_file(p) != spec['sha256']:
            raise LB.LabelRefused('%s.npy SHA differs from the header' % name)
        arr = np.load(p, allow_pickle=False)
        if list(arr.shape) != spec['shape'] or str(arr.dtype) != spec['dtype']:
            raise LB.LabelRefused('%s.npy shape/dtype differs from the header' % name)
        out[name] = arr
    if not (np.isfinite(out['D']).all() and np.isfinite(out['Gdel']).all() and np.isfinite(out['JS0']).all()):
        raise LB.LabelRefused('non-finite label (P3: stop, no filling)')
    for name in LB.ARRAYS:
        if out[name].ndim == 0 or out[name].shape[0] != len(LB.SYSTEMS):
            raise LB.LabelRefused('real label table %s has first dimension %s' % (name, out[name].shape[:1]))
    LB._check_slice_binding(header, out, unlock)
    return out


def grid_check(feat_dir):
    """CL739 supplement 05 s1: every replaceable window's replacement table must be the complete o-major 14 x L_w
    grid that planted.derive's row arithmetic (row_off + pi L + rho) assumes: rows of window w are contiguous from
    row_offset, n_rows = 14 L_w with L_w >= 1, and index_oi rows read (w, o, i) = (w, 1..14 each repeated L_w times,
    0..L_w-1 tiled 14 times) - the same rule as core.variant_binding_check, read from the feature files themselves.
    Any failure refuses before any label array is read and before any derivation."""
    import csv
    with open(os.path.join(feat_dir, 'windows_index.csv'), newline='', encoding='utf-8') as f:
        win = list(csv.DictReader(f))
    idx = np.load(os.path.join(feat_dir, 'index_oi.npy'))
    off = 0
    for j, r in enumerate(win):
        n, L = int(r['n_rows']), int(r['L_w'])
        if int(r['widx']) != j or int(r['row_offset']) != off:
            raise Refused('grid check: window %d (%s) row_offset %s, expected %d' % (j, r['window_id'], r['row_offset'], off))
        if L < 1 or n != C.K * L:
            raise Refused('grid check: window %d (%s) has n_rows %d, need 14 x L_w = %d' % (j, r['window_id'], n, C.K * L))
        off += n
    if idx.ndim != 2 or idx.shape[0] != off or idx.shape[1] < 3:
        raise Refused('grid check: index_oi has shape %s, need (%d, >=3)' % (idx.shape, off))
    for j, r in enumerate(win):
        a0, L = int(r['row_offset']), int(r['L_w'])
        seg = idx[a0:a0 + C.K * L].astype(np.int64)
        if not (np.array_equal(seg[:, 0], np.full(C.K * L, j)) and
                np.array_equal(seg[:, 1], np.repeat(np.arange(1, C.K + 1), L)) and
                np.array_equal(seg[:, 2], np.tile(np.arange(L), C.K))):
            raise Refused('grid check: window %d (%s): index_oi rows are not the o-major 14 x %d grid' % (j, r['window_id'], L))
    return len(win)


def pre_checks(a):
    """Everything that can refuse, in this order, before the first label array is opened: the grid check on the
    feature files (supplement 05), the header (read once), the CL739 unlock (real tables), the feasibility record,
    budgets and test injection.  Returns a state dict."""
    grid_check(a.features)
    hp = os.path.join(a.labels, 'HEADER.json')
    if not os.path.isfile(hp):
        raise LB.LabelRefused('no HEADER.json in %s' % a.labels)
    with open(hp, 'rb') as f:
        header_bytes = f.read()
    header = json.loads(header_bytes.decode('utf-8'))
    real = isinstance(header, dict) and header.get('synthetic') is False and header.get('real_marker') == LB.REAL_MARKER
    unlock = check_unlock(header_bytes, header, a) if real else None
    feas = feasibility(a.feasibility_record) if a.feasibility_record else None
    if a.family == 2 and real and not (feas and feas[a.policy]):
        raise Refused('family 2 of %s is not recorded as 可行 in the signed feasibility record' % a.policy)
    if a.family == 2 and feas is not None and not feas[a.policy]:
        raise Refused('family 2 of %s is recorded as 不可行' % a.policy)
    # the registered budgets on real tables are enforced by the driver's real mode (driver_planted.Driver refuses a
    # 'budgets' or 'rehearsal' setting in real mode); the entry accepts --budgets so real-FORMAT test tables can run.
    if real and a.test_inject:
        raise Refused('--test-inject is for synthetic rehearsal tables only')
    return {'header_bytes': header_bytes, 'header': header, 'real': real, 'unlock': unlock, 'feas': feas}


def open_for_derivation(a, st):
    """The arrays, after pre_checks passed."""
    if st['real']:
        return open_real(a.labels, a.features, st['header_bytes'], st['header'], st['unlock'])
    return LB.open_label_table(a.labels, a.features)


def spearman_window(sc, gain):
    """P8 E-sel per-window Spearman (report.Reporter.p8): finite scores only, NA with fewer than two."""
    fin = np.isfinite(sc)
    return RP.spearman(sc[fin].tolist(), gain[fin].tolist()) if fin.sum() >= 2 else math.nan


def spearman_quantity(dev, rep, lab, s, policy, scores):
    """s4 item 2: within-window Spearman of the outer-fold scores and the gains, only on windows with L_w >= 2,
    aggregated as P8 (Reporter._pt).  G_direct: over the window's 14 L_w swaps; P_del: over its 14 slots."""
    sp = np.full(dev.n, np.nan)
    for e in np.flatnonzero(dev.repl):
        if dev.L[e] < 2:
            continue
        w = int(dev.widx[e])
        if policy == 'G_direct':
            a, M = int(dev.row_off[w]), int(dev.n_rows[w])
            sp[e] = spearman_window(scores[a:a + M], lab['D'][s, 0, a:a + M])
        else:
            sp[e] = spearman_window(scores[w * C.K:(w + 1) * C.K], lab['Gdel'][s, 0, w * C.K:(w + 1) * C.K])
    return rep._pt(sp)


def parse_args(argv):
    ap = argparse.ArgumentParser(description='CL739 planted-signal derived entry (one group)')
    ap.add_argument('--features', required=True)
    ap.add_argument('--labels', required=True)
    ap.add_argument('--object-ids', required=True, help='cl739-object-ids-v1 JSON (family 2; bound in CONFIG.json)')
    ap.add_argument('--matched', required=True)
    ap.add_argument('--stat-inference', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--timing', required=True)
    ap.add_argument('--delta', required=True)
    ap.add_argument('--policy', required=True, choices=('G_direct', 'P_del'))
    ap.add_argument('--family', required=True, type=int, choices=(1, 2))
    ap.add_argument('--draw', required=True, type=int)
    ap.add_argument('--form', required=True, choices=('main', 'sparse', 'neg', 'del'))
    ap.add_argument('--level', required=True, type=int)
    ap.add_argument('--budgets', default=DEFAULT_BUDGETS)
    ap.add_argument('--device', default='cpu')
    ap.add_argument('--threads', type=int, default=8)
    ap.add_argument('--band-replicates', type=int, default=10000)
    ap.add_argument('--unlock', default=None)
    ap.add_argument('--addendum05', default=None)
    ap.add_argument('--freeze-record', default=None)
    ap.add_argument('--feasibility-record', default=None)
    ap.add_argument('--test-inject', default=None, help="rehearsal on synthetic tables only: 'fitstop:<system index>', "
                                                       "'crash:<system index>' or 's07:<load|compute|write|partial|hang|sigblock|sleep|oom>'")
    ap.add_argument('--s07-timeout-s', type=float, default=S07_TIMEOUT_S,
                    help='time limit of the section-3 phase of identity runs (basis: see S07_TIMEOUT_S)')
    return ap.parse_args(argv)


def validate_group(a):
    if a.form not in P.POLICY_FORMS[a.policy]:
        raise Refused('form %s does not belong to %s' % (a.form, a.policy))
    if a.level != 0 and a.level not in P.GRIDS[a.form]:
        raise Refused('level %d not in the %s grid' % (a.level, a.form))
    if a.level == 0 and a.form != P.LEVEL0_FORM[a.policy]:
        raise Refused('the zero level is written as form %s' % P.LEVEL0_FORM[a.policy])
    if a.draw < 0 or (a.draw == 0 and (a.level != 0 or a.family != 1)):
        raise Refused('draw 0 is the identity run: family 1, level 0 only')
    try:
        d = float(a.delta)
    except ValueError:
        raise Refused("--delta must be the registered number (not 'synthetic')")
    if d != P.DELTA_MM:
        raise Refused('--delta %r differs from the registered %r' % (a.delta, P.DELTA_MM))


@contextmanager
def atomic_output(path):
    # Each group attempt owns a fresh output directory and has a single 05 writer.
    tmp = path + '.partial'
    with open(tmp, 'x', encoding='utf-8') as stream:
        yield stream
    os.replace(tmp, path)


def main(argv=None):
    a = parse_args(argv)
    t0 = time.time()
    timing = []

    def mark(what):
        timing.append({'step': what, 'elapsed_s': round(time.time() - t0, 3),
                       'maxrss_kB': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss if resource else -1})
        tm = sys.modules.get('torch')
        if tm is not None and a.device.startswith('cuda'):
            timing[-1]['cuda_max_allocated_bytes'] = int(tm.cuda.max_memory_allocated())
        print('[cl739] %-40s %9.1f s  maxrss %d kB' % (what, timing[-1]['elapsed_s'], timing[-1]['maxrss_kB']),
              file=sys.stderr, flush=True)

    validate_group(a)
    st = pre_checks(a)                                  # every refusal happens here, before any array is read
    real = st['real']
    os.makedirs(a.out, exist_ok=False)
    lab = open_for_derivation(a, st)
    mark('label table opened')
    inject = None
    s07_inject = None
    if a.test_inject:
        kind, _, sys_i = a.test_inject.partition(':')
        if kind == 's07':                               # r4: failure injection into the section-3 phase (synthetic only)
            if sys_i not in S07_INJECTS:
                raise Refused('--test-inject %r' % a.test_inject)
            s07_inject = sys_i
        elif kind not in ('fitstop', 'crash'):
            raise Refused('--test-inject %r' % a.test_inject)
        else:
            inject = (kind, int(sys_i))
    cfg = C.Config(budgets=[int(x) for x in a.budgets.split(',')], device=a.device, threads=a.threads)
    torch = C.setup_torch(cfg)
    dev = C.Dev(a.features)
    mark('features loaded')
    surf = P.Surfaces(dev)
    plant = surf.plant(a.form, a.level)                 # LadderNotRun when A is not a positive finite number
    objects = P.ObjectTable(a.object_ids, dev)
    perms = P.Permutations(dev, a.family, a.draw, objects if a.family == 2 else None)
    derived = P.derive(dev, lab, perms, a.policy, plant)
    del lab
    mark('derived in memory')
    SI = RP.load_stat_inference(a.stat_inference)
    opts = RP.Options(replicates=a.band_replicates)
    rep = RP.Reporter(dev, derived, P.DELTA_MM, SI, opts)
    group = {'policy': a.policy, 'family': a.family, 'draw': a.draw, 'form': a.form, 'level': a.level,
             'coefficient': surf.coef[a.form].get(a.level) if a.level else 0.0}
    deriv_rec = {'group': group, 'permutation_sha256': perms.digest(), 'seed_rule': P.seed_rule(),
                 'object_ids_sha256': objects.sha256, 'object_ids_source': objects.source,
                 'amplitude': surf.amplitude_record(), 'addendum05_sha256': P.ADDENDUM05_SHA256,
                 'addendum06_draft_sha256': P.ADDENDUM06_DRAFT_SHA256}
    header = copy.deepcopy(derived['header'])
    for d in ('actions', 'selection', 'scores', 'rswap'):
        os.makedirs(os.path.join(a.out, d))
    config = {'config': cfg.as_dict(), 'options': opts.as_dict(), 'delta_mm': P.DELTA_MM, 'delta_source': a.delta,
              'label_header': header, 'real_table': real, 'derivation': deriv_rec,
              'unlock_sha256': sha256_file(a.unlock) if (real and a.unlock) else None,
              'feasibility_record_sha256': sha256_file(a.feasibility_record) if a.feasibility_record else None,
              'freeze_record_sha256': sha256_file(a.freeze_record) if a.freeze_record else None,
              'features_manifest_sha256': C.sha256_file(os.path.join(a.features, 'MANIFEST.json')),
              'test_inject': a.test_inject, 'nested_only': True,
              'platform': {'python': sys.version, 'numpy': np.__version__, 'torch': torch.__version__,
                           'cuda': torch.version.cuda, 'device': a.device,
                           'device_name': torch.cuda.get_device_name(0) if a.device.startswith('cuda') else platform.processor(),
                           'machine': platform.machine(), 'system': platform.platform(),
                           'cublas_workspace_config': os.environ.get('CUBLAS_WORKSPACE_CONFIG')}}
    with open(os.path.join(a.out, 'CONFIG.json'), 'w', encoding='utf-8') as f:
        json.dump(RP.strip_private(config), f, indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False)
        f.write('\n')
    fitlog, results, failures = [], {}, []
    fam = C.kind_of(a.policy)
    for s in range(3):
        sysv = C.SYSTEMS[s]
        try:
            if inject and inject[1] == s and inject[0] == 'crash':
                raise RuntimeError('test-inject: engineering failure in system %d' % sysv)
            if inject and inject[1] == s and inject[0] == 'fitstop':
                raise C.FitStopped('test-inject: FitStopped in system %d' % sysv)
            r = C.nested(dev, derived, s, a.policy, cfg, fitlog, keep_del_scores=(a.policy == 'P_del'))
            results[s] = r
            write_actions(os.path.join(a.out, 'actions', '%s_s%d.csv' % (a.policy, sysv)), dev, r['oof'])
            with open(os.path.join(a.out, 'selection', '%s_s%d.json' % (a.policy, sysv)), 'w', encoding='utf-8') as f:
                json.dump(RP.strip_private({'nested': r['selections'], 'final': None,
                                            'oof_actions_sha256': r['oof'].digest()}),
                          f, indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False)
                f.write('\n')
            if a.policy == 'G_direct':
                np.save(os.path.join(a.out, 'scores', 'Esel_scores_s%d.npy' % sysv), r['esel'])
            else:
                np.save(os.path.join(a.out, 'scores', 'Pdel_slot_scores_s%d.npy' % sysv), r['del_scores'])
        except C.FitStopped as exc:
            failures.append({'system': sysv, 'policy': a.policy, 'reason': str(exc)})
        mark('system %d %s' % (sysv, a.policy))
    with open(os.path.join(a.out, 'fits.jsonl'), 'w', encoding='utf-8') as f:
        for r in fitlog:
            f.write(json.dumps(RP.strip_private(r), sort_keys=True) + '\n')
    # ------------------------------------------------------------------ report (computed from the derived table)
    per, p7, rs_per = {}, [], []
    zero1 = a.family == 1 and a.level == 0
    for s in range(3):
        sysv = str(C.SYSTEMS[s])
        R_rs, wv = rep.rswap(s)
        rs_per.append(R_rs)
        if zero1:
            np.save(os.path.join(a.out, 'rswap', 'Rswap_window_U_s%s.npy' % sysv), wv['U'])
        if s not in results:
            per[sysv] = {'status': 'NA', 'reasons': [f['reason'] for f in failures if f['system'] == C.SYSTEMS[s]],
                         'rswap_shares': {k: R_rs[k] for k in RSWAP_SHARE_KEYS}}
            p7.append(None)
            continue
        acts = results[s]['oof']
        R, comp = rep.policy(s, acts, a.policy, fam)
        i9 = rep.item9(s, acts)
        scores = results[s]['esel'] if a.policy == 'G_direct' else results[s]['del_scores']
        sp = spearman_quantity(dev, rep, derived, s, a.policy, scores)
        n_act = int(np.sum(acts.g))
        per[sysv] = {'status': 'ok', 'U': R['1_U'], 'acted_windows': n_act,
                     'acted_real_mean': i9['9_real_mean_acted']['value'] if n_act else math.nan,
                     'spearman': sp, 'item5': {k: R[k] for k in ITEM5_KEYS},
                     'rswap_shares': {k: R_rs[k] for k in RSWAP_SHARE_KEYS}}
        p7.append(R)
    report = {'group': group, 'delta_mm': P.DELTA_MM, 'failures': failures, 'per_system': per, 'complete': not failures,
              'notes': {'scope': 'addendum 05 dev outer-fold diagnostic; nested only; not in theta, positive control, '
                                 'B*, E-sel, migration', 'labels': 'all quantities on the derived table'}}
    if not failures:
        m = rep.average(p7)
        report['mean_of_systems'] = {
            'U': m['1_U'],
            'acted_windows': C.fsum_mean([per[str(x)]['acted_windows'] for x in C.SYSTEMS]),
            'acted_real_mean': RP.nan_mean([per[str(x)]['acted_real_mean'] for x in C.SYSTEMS]),
            'spearman': RP.nan_mean([per[str(x)]['spearman']['value'] for x in C.SYSTEMS]),
            'item5': {k: m[k] for k in ITEM5_KEYS}}
    else:
        report['mean_of_systems'] = {'status': 'NA', 'reason': 'fit failure: the group reading is incomplete'}
    report['rswap_mean_of_systems'] = {k: RP.nan_mean([x[k]['value'] for x in rs_per]) for k in RSWAP_SHARE_KEYS}
    if a.draw == 0:                                     # s4 item 4: background within-window SD, gate in / out
        bsd = {}
        for s in range(3):
            sd = np.array([float(np.std(derived['D'][s, 0, int(dev.row_off[w]):int(dev.row_off[w] + dev.n_rows[w])]))
                           for w in range(dev.n_repl)])
            bsd[str(C.SYSTEMS[s])] = {'gate_open': C.fsum_mean(sd[surf.gate].tolist()) if surf.gate.any() else math.nan,
                                      'gate_closed': C.fsum_mean(sd[~surf.gate].tolist()),
                                      'definition': 'population SD of the Top-1 gains over the 14 L_w swaps of a '
                                                    'replaceable window; window-equal mean'}
        report['background_sd'] = bsd
    with open(os.path.join(a.out, 'report_planted.json'), 'w', encoding='utf-8') as f:
        json.dump(RP.strip_private(report), f, indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False)
        f.write('\n')
    with open(os.path.join(a.out, 'report_P7_per_system.json'), 'w', encoding='utf-8') as f:
        json.dump(RP.strip_private({str(C.SYSTEMS[s]): p7[s] for s in range(3)}), f, indent=1, sort_keys=True,
                  ensure_ascii=False, allow_nan=False)
        f.write('\n')
    mark('report written')
    rc = 1 if failures else 0
    with atomic_output(os.path.join(a.out, 'DONE.json')) as f:
        json.dump({'status': 'complete', 'rc': rc, 'n_failures': len(failures), 'fits': len(fitlog)}, f, sort_keys=True)
    man = {}
    for root, _, files in os.walk(a.out):
        for fn in sorted(files):
            pth = os.path.join(root, fn)
            rel = os.path.relpath(pth, a.out).replace(os.sep, '/')
            man[rel] = {'sha256': C.sha256_file(pth), 'bytes': os.path.getsize(pth)}
    with atomic_output(os.path.join(a.out, 'MANIFEST.json')) as f:
        json.dump(dict(sorted(man.items())), f, indent=1, sort_keys=True)
    mark('done')
    with open(a.timing, 'w', encoding='utf-8') as f:
        json.dump({'timing': timing, 'fits': len(fitlog), 'failures': failures}, f, indent=1)
    if a.family == 1 and a.draw == 0 and a.level == 0:
        # r4 (CL739 supplement 08; frozen addendum 07 s3 item 9): every addendum 05 output, DONE.json and MANIFEST.json
        # are written above; only now does any step of the section-3 readings start.  However this phase ends, the
        # group is complete for the driver (it judges by DONE.json, driver_planted.Driver.finish) and the 05 outputs
        # are already on disk.  rc stays the 05 rc (r5: if the watchdog ends the process at the time limit, the exit
        # status is that of the kill; the driver still records the group complete, as for any end after DONE.json).
        section3_phase(a, dev, derived, objects, surf, addendum07_binding(real, st['unlock']), s07_inject, mark)
    return rc


S07_INJECTS = ('load', 'compute', 'write', 'partial', 'hang', 'sigblock', 'sleep', 'oom')
S07_WATCHDOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 's07_watchdog.py')


def start_watchdog(final, timeout_s, template):
    """r5: the time limit runs in a separate process (cl162/s07_watchdog.py), so it holds whatever this process is
    doing (C code holding the GIL, blocking calls) and whatever signal dispositions it inherited."""
    import subprocess
    wd = subprocess.Popen([sys.executable, '-I', '-B', S07_WATCHDOG, str(os.getpid()), final, repr(float(timeout_s))],
                          stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, close_fds=True)
    wd.stdin.write((json.dumps(template, sort_keys=True, ensure_ascii=False) + '\n').encode('utf-8'))
    wd.stdin.flush()
    return wd


def stop_watchdog(wd):
    """The phase ended by itself (complete or recorded failure): tell the watchdog and let it exit."""
    if wd is None:
        return
    try:
        wd.stdin.write(b'done\n')
        wd.stdin.flush()
        wd.stdin.close()
    except OSError:
        pass
    try:
        wd.wait(timeout=30)
    except Exception:                                    # noqa: BLE001 - it exits on 'done' or EOF in any case
        pass


def section3_phase(a, dev, derived, objects, surf, binding, inject, mark):
    """The section-3 readings and their status record (one file, written last by an atomic rename):
    status 'complete' with the readings, or 'failed' with the stage (load / compute / write / timeout) and the error;
    a missing final file means the phase was killed or did not finish (missing or incomplete).
    r5 (CL739 supplement 09): the time limit S07_TIMEOUT_S (or --s07-timeout-s) is enforced by a separate watchdog
    process (s07_watchdog.py): at the limit it ends this group process and writes the 'timeout' record.  The 05
    outputs, DONE.json and MANIFEST.json are already final, so the driver records the group complete.  Nothing about
    the readings goes to stdout; stderr gets the step name only.  Test injections (synthetic tables only): load,
    compute, write, partial, hang (Python sleep loop), sigblock (SIGALRM, SIGINT and SIGTERM blocked, then a busy
    loop: no in-process signal handler ever runs), sleep, oom.  The phase runs in this process, so its stderr (e.g. an
    out-of-memory message) goes to the group's stderr as before; the watchdog inherits the same stderr."""
    import traceback
    name = 'supp07_readings.json'
    final, tmp = os.path.join(a.out, name), os.path.join(a.out, name + '.partial')
    t0 = time.time()
    stage = 'load'
    template = dict(RP.strip_private(dict(binding, format='cl739-supp07-readings-v1', policy=a.policy, status='failed')),
                    _t0=t0)
    wd = None
    mark('section 3 start')
    rec = None
    try:
        wd = start_watchdog(final, a.s07_timeout_s, template)
        if inject == 'load':
            raise ImportError('test-inject: section-3 module load failure')
        from . import supp07 as S7
        stage = 'compute'
        if inject == 'compute':
            raise RuntimeError('test-inject: section-3 compute failure')
        if inject in ('hang', 'sleep'):
            while True:                                  # Python-level wait; only the watchdog or a signal ends it
                time.sleep(0.2)
        if inject == 'sigblock':                         # supplement 09 r3: a hang no signal handler ever ends
            import signal
            if hasattr(signal, 'pthread_sigmask'):
                signal.pthread_sigmask(signal.SIG_BLOCK, {signal.SIGALRM, signal.SIGINT, signal.SIGTERM})
            while True:
                pass
        if inject == 'oom':
            sys.stderr.write('RuntimeError: CUDA out of memory (test-inject, section 3)\n')
            sys.stderr.flush()
            if os.name == 'posix':
                import signal
                os.kill(os.getpid(), signal.SIGKILL)
            os._exit(137)
        rec = S7.compute(dev, derived, objects, surf, a.policy)
        rec.update(binding)
        stage = 'write'
        if inject == 'write':
            raise OSError('test-inject: section-3 write failure')
        data = (json.dumps(RP.strip_private(rec), indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False) + '\n').encode('utf-8')
        with open(tmp, 'wb') as f:
            if inject == 'partial':
                f.write(data[:len(data) // 2])
                f.flush()
                raise OSError('test-inject: section-3 write failed half way')
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, final)
        mark('section 3 complete')
        stop_watchdog(wd)
        return
    except BaseException as exc:                         # noqa: BLE001 - recorded; 05 outputs already final
        reason, etype = stage, type(exc).__name__
        err, tb = '%s: %s' % (type(exc).__name__, exc), traceback.format_exc()[-4000:]
    fail = dict(binding, format='cl739-supp07-readings-v1', policy=a.policy, status='failed', failed_stage=reason,
                error_type=etype, error=err, traceback=tb, elapsed_s=round(time.time() - t0, 3),
                timeout_s=float(a.s07_timeout_s))
    try:
        data = (json.dumps(RP.strip_private(fail), indent=1, sort_keys=True, ensure_ascii=False) + '\n').encode('utf-8')
        with open(final + '.failrec', 'wb') as f:
            f.write(data)
        os.replace(final + '.failrec', final)
    except OSError:
        pass                                             # status record missing = missing or incomplete
    mark('section 3 failed (%s)' % reason)
    stop_watchdog(wd)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (Refused, LB.LabelRefused, P.LadderNotRun) as exc:
        print('[cl739] REFUSED: %s' % exc, file=sys.stderr)
        sys.exit(3)
