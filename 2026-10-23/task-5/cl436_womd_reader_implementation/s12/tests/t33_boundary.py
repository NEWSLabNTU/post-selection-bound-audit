"""CL436 supplement 12 on dev33 (derived from s10/tests/t_boundary.py), test 2: boundary cases on small ledgers through the real Ledger, hook, joint module and Writer.

Every case prints expected and actual. The expected values are literals written before any run. Analytic irrational
values use the absolute tolerance 1e-10 that the implementation spec allows for synthetic tests; everything else is exact.
"""
import os
import sys
import types

import numpy as np

import tlib as L
import t33_boundary_leaves
import t33_delta as X
import t33_ref as R
from womdr import inputs as IN                                            # noqa: F401 (the real Ledger is used by the hook)
from womdr import items18 as I8
from womdr import joint_main as JM
from womdr import projection_bindings as PB
from womdr import projection_sign as PS
from womdr import projection_sign_joint as PJ
from womdr.common import Stop
from womdr.writers import Writer

D = os.environ['S10_D']
T = os.path.join(os.environ['S10_T'], 'boundary')
os.makedirs(T)
chk = L.Check('test 2, boundary cases')
with open(os.path.join(D, R.DOC_FILES['reader_spec_amendment']), encoding='utf-8') as fh:
    SCHEMA = L.Schema(fh.read())
W = R.wording(D)
IDS = ['zz0', '場景-1', 'ab2', 'q-3', 'Mq4', 'w5', 'k6', 'A7', 'm8', 'c9', 'b10', 'y11']
S06, S07, S08 = L.SEEDS
NONE3 = [None, None, None]
HIDDEN = {'valid': None, 'na': None, 'interval': None, 'suppressed_small_cell': True}


class Approx:
    def __init__(self, v):
        self.v = v


def get(doc, path):
    for k in path:
        if not isinstance(doc, dict) or k not in doc:
            return '<absent>'
        doc = doc[k]
    return doc


def expect(case, doc, table):
    for path, want in table:
        got = get(doc, path)
        what = '%s | %s' % (case, '/'.join(str(x) for x in path) or '<document>')
        if isinstance(want, Approx):
            vals = want.v if isinstance(want.v, list) else [want.v]
            have = got if isinstance(want.v, list) else [got]
            good = isinstance(have, list) and len(have) == len(vals) and \
                all(isinstance(a, float) and abs(a - b) <= 1e-10 for a, b in zip(have, vals))
            chk.ok(good, what, 'expected %r within 1e-10 | actual %r' % (want.v, got))
        else:
            chk.same(got, want, what)


def cell(l, k, p, hits, losses, cert, actions, agree):
    return dict(L=l, K=k, p=p, loss_hits=hits, losses=losses, certified=cert, actions=actions, agreement_hits=agree)


ZERO = cell(None, None, None, 0, 0, 0, 0, 0)


# ------------------------------------------------------------------------------------------------ fixtures
def blank(actions, top):
    traj = np.zeros((actions, 6, 30, 2), dtype=np.float32)
    traj[:, :, :, 0] = 20
    probs = np.zeros((actions, 6), dtype=np.float32)
    probs[:, top] = 1
    return traj, probs, np.array([0] + [1] * (actions - 1), dtype=np.int8)


def put(traj, a, m, x, y):
    traj[a, m, :, 0] = x
    traj[a, m, :, 1] = y


def tie_with_winner():
    t, p, k = blank(2, 1)
    put(t, 0, 0, 1, 0)
    put(t, 0, 1, 0, 1)                                  # ties mode 0; the probability winner is mode 1
    put(t, 1, 1, 0, 2)
    return t, p, k


def tie_without_winner():
    t, p, k = blank(2, 0)
    put(t, 0, 1, 0, 1)
    put(t, 0, 2, 1, 0)                                  # modes 1 and 2 tie; the winner 0 is at (20, 0)
    put(t, 1, 1, 0, 2)
    return t, p, k


def zero_frames():
    t, p, k = blank(3, 0)
    t[:, 0, :, 0] = 0
    t[0, 0, 10:, 0] = 1                                 # ten zero-error time steps
    for a in (1, 2):
        t[a, 0, :, 0] = t[0, 0, :, 0] + 0.5
    return t, p, k


def g_zero():
    t, p, k = blank(2, 0)
    put(t, 0, 0, 1, 0)
    put(t, 1, 0, 1, 1)
    return t, p, k


def gain_only():
    t, p, k = blank(2, 0)
    put(t, 0, 0, 1, 0)
    put(t, 1, 0, 0.5, 0)
    return t, p, k


def ledger(root, seed, ids, fixtures):
    d = os.path.join(root, 'ledger_%d' % seed)
    os.makedirs(os.path.join(d, 'w'))
    index = []
    for i, (w, fx) in enumerate(zip(ids, fixtures)):
        t, p, k = fx()
        full = np.zeros((6, 60, 5), dtype=np.float32)
        full[:, :30, :2] = t[0]
        path = os.path.join(d, 'w', '%03d.npz' % i)
        with open(path, 'xb') as f:
            np.savez(f, traj=t, probs=p, top1=np.argmax(p, axis=1).astype(np.int16), a_type=k,
                     o_slot=np.zeros(len(k), dtype=np.int16), i_index=np.zeros(len(k), dtype=np.int32),
                     order_traj=np.zeros((0, 6, 30, 2), dtype=np.float32), order_probs=np.zeros((0, 6), dtype=np.float32),
                     order_top1=np.zeros(0, dtype=np.int16), full_s0=full)
        index.append({'scenario_id': w, 'superset_index': i, 'file': 'w/%03d.npz' % i, 'sha256': L.sha_file(path),
                      'actions': len(k)})
    spec = {'dir': d}
    for name, obj, key in (('INDEX.json', index, 'index_sha256'),
                           ('HEADER.json', {'seed': seed, 'store': 'xy30', 'cache_index_sha256': '0' * 64}, 'header_sha256'),
                           ('ACTION_IDENTITIES.jsonl', {}, 'identities_sha256')):
        data = L.encode(obj)
        with open(os.path.join(d, name), 'xb') as f:
            f.write(data)
        spec[key] = L.sha(data)
    return spec


def still():
    return blank(2, 0)                                   # the deletion moves nothing: no action beyond 1 mm


def band_three():
    t, p, k = blank(4, 0)                                # one scene, three deletions in the band
    put(t, 0, 0, 1, 0)
    for a in (1, 2, 3):
        put(t, a, 0, 1, 1)
    return t, p, k


def reference(seed, fixtures, empty, marks):
    """The independent reference on the same small ledger."""
    n = len(fixtures)
    ids = IDS[:n]
    draws = [np.zeros(0, dtype=np.int64) if i in empty else np.full(20, (i + 1) % n, dtype=np.int64) for i in range(n)]
    arrays = [dict(zip(('traj', 'probs', 'a_type'), fx())) for fx in fixtures]
    rule = {'arrays': arrays, 'ys': [np.zeros((30, 2)) for _ in ids], 'draws': draws}
    co = types.SimpleNamespace(final=ids, L={w: 1 for w in ids})
    return R.expected_seed(D, co, seed, rule, marks)


def failure_only(root, seed, category, tampered=False):
    """A seed that left only its failure record."""
    writer = Writer(root)
    writer.json('seed/%d/PROJECTION_SIGN_FAILURE.json' % seed,
                {'analysis': 'projection_sign_S1', 'seed': seed, 'status': 'failed',
                 'failure': {'stage': 'write', 'category': category}}, 'GK')
    return {k: '0' * 64 if tampered else v for k, v in writer.written.items()}


def seed_run(root, seed, fixtures, empty=(), record='right'):
    """One seed through the hook. Returns (written files, donor digest, number of draws)."""
    n = len(fixtures)
    ids = IDS[:n]
    draws = [np.zeros(0, dtype=np.int64) if i in empty else np.full(20, (i + 1) % n, dtype=np.int64) for i in range(n)]
    spec = ledger(root, seed, ids, fixtures)
    cfg = {'ledgers': {str(seed): spec}, 'cache': {'index_sha256': '0' * 64}}
    cache = types.SimpleNamespace(ids=list(ids), indices=list(range(n)))
    hook = PS.ProjectionSignHook()
    writer = Writer(root)
    ctx = {'seed': seed, 'final': list(ids), 'truth': {w: np.zeros((30, 2)) for w in ids}, 'cfg': cfg, 'cache': cache,
           'scenes': {w: {'L': 1} for w in ids}, 'extra': {hook.name: hook.prepare(seed, cfg, cache, None)}, 'W': writer}
    digest = L.donor_digest(ids, draws)
    if record != 'absent':
        ctx['item12_donors'] = {'indices': draws, 'sha256': digest if record == 'right' else '0' * 64}
    hook.run(ctx)
    return dict(writer.written), digest, sum(len(d) for d in draws)


def case(name, fixtures, table, empty=(), record='right'):
    root = os.path.join(T, name)
    os.makedirs(root)
    written, digest, draws = seed_run(root, S06, fixtures, empty, record)
    rel = L.s1_main(S06)
    chk.same(sorted(written), [rel], '%s | files written' % name)
    if rel not in written:
        return
    doc = L.jload(os.path.join(root, rel))
    chk.same(SCHEMA.check(rel, doc, IDS)[1], [], '%s | closed field list, no identifier' % name)
    if record == 'right':
        expect(name, doc, [(('status',), 'complete'), (('failure',), None),
                           (('donor_sequence',), {'item12_sha256': digest, 'hook_sha256': digest, 'equal': True,
                                                  'draws': draws})])
        expect(name, doc, table)
        n, diffs = L.exact(doc, reference(S06, fixtures, empty, {}))
        chk.ok(not diffs, '%s | adapter agrees with the reference, scalars %d' % (name, n), diffs[:8] or '')
    else:
        base = {'analysis': 'projection_sign_S1', 'status': 'failed', 'seed': S06, 'site_index': 1,
                'bindings': R.bindings(D)}
        if record == 'absent':
            base.update(failure={'stage': 'compute', 'category': 'donor_sequence_absent'},
                        donor_sequence={'item12_sha256': None, 'hook_sha256': None, 'equal': False, 'draws': None})
        else:
            base.update(failure={'stage': 'compute', 'category': 'donor_sequence_mismatch'},
                        donor_sequence={'item12_sha256': '0' * 64, 'hook_sha256': digest, 'equal': False, 'draws': draws})
        expect(name, doc, [((), base)])


P = ('point',)
OWN, DON = ('point', 'donor', 'own'), ('point', 'donor', 'donor')
DELETE = ('companion', 'min6', 'delete')
REPLACE = ('companion', 'min6', 'replace')
SIGN = DELETE + ('sign', '1', 'all')
SIX = cell(1.0, 1.0, 1.0, 6, 6, 6, 6, 6)

case('tie_with_winner', [tie_with_winner] * 6, [
    (P + ('primary',), SIX), (P + ('variants', 'stay'), SIX), (P + ('variants', 'switch'), ZERO),
    (P + ('variants', 'top1'), SIX),
    (P + ('gain_side',), {'hits': 0, 'gains': 0}), (P + ('g_zero',), 0), (P + ('zero_error_time_pairs',), 0),
    (P + ('contributing_windows',), 6), (P + ('empty_pool_windows',), 0), (P + ('windows',), 6),
    (P + ('max_bound_violation_mm',), 0.0), (P + ('band_D_mm', 'n'), 0), (P + ('band_D_mm', 'mean'), None),
    (P + ('B_mm', 'n'), 6), (P + ('B_mm', 'median'), 500.0),
    (OWN, {'gain_sign_counts': [0, 0, 0], 'loss_sign_counts': [6, 0, 0], 'delta': NONE3, 'TV': None}),
    (DON, {'gain_sign_counts': [0, 0, 0], 'loss_sign_counts': [120, 0, 0], 'delta': NONE3, 'TV': None}),
    (('support', 'primary_L'), 6), (('support', 'switch_L'), 0), (('support', 'stay_L'), 6), (('support', 'deletion'), 6),
    (('suppressed', 'point/switch/L'), 0),
    (('intervals', 'L'), {'valid': 1000, 'na': 0, 'interval': [1.0, 1.0]}), (('intervals', 'TV_own'), HIDDEN),
    (DELETE + ('actions',), 6), (DELETE + ('windows',), 6), (DELETE + ('top_windows',), 6),
    (SIGN + ('actions',), 6), (SIGN + ('action',), {'hit': 1.0, 'majority': 1.0, 'donor': 1.0}),
    (REPLACE + ('actions',), 0), (REPLACE + ('windows',), None), (REPLACE + ('top_windows',), 0),
    (REPLACE + ('pearson', 'excluded'), None), (REPLACE + ('sign', '1', 'all', 'actions'), 0)])

case('tie_without_winner_lowest_index', [tie_without_winner] * 6, [
    (P + ('primary',), SIX), (P + ('variants', 'stay'), SIX), (P + ('variants', 'switch'), ZERO),
    (P + ('variants', 'top1'), ZERO), (('suppressed', 'point/top1/L'), 0), (('support', 'top1_L'), 0)])

B_ZERO = 1000 * (10 * 1.0 + 20 * 0.125) / 30
case('zero_error_frames', [zero_frames] * 6, [
    (P + ('primary',), cell(1.0, 1.0, 1.0, 12, 12, 12, 12, 12)), (P + ('variants', 'top1'),
                                                                cell(1.0, 1.0, 1.0, 12, 12, 12, 12, 12)),
    (P + ('zero_error_time_pairs',), 60), (P + ('contributing_windows',), 6), (P + ('g_zero',), 0),
    (P + ('band_D_mm', 'n'), 0), (P + ('max_bound_violation_mm',), 0.0),
    (P + ('B_mm', 'n'), 12), (P + ('B_mm', 'min'), Approx(B_ZERO)), (P + ('B_mm', 'max'), Approx(B_ZERO)),
    (DELETE + ('actions',), 12), (DELETE + ('windows',), 6),
    (DELETE + ('pearson',), {'mean': None, 'median': None, 'q05': None, 'q25': None, 'q75': None, 'q95': None, 'n': 0,
                             'excluded': None, 'too_few': None, 'constant': None})])

case('g_equal_zero', [g_zero] * 6, [
    (P + ('primary',), cell(0.0, 0.0, 0.0, 0, 6, 0, 6, 0)), (P + ('g_zero',), 6), (P + ('zero_error_time_pairs',), 0),
    (P + ('band_D_mm', 'n'), 6), (P + ('band_D_mm', 'min'), Approx(1000 * (1 - 2 ** 0.5))),
    (P + ('band_D_mm', 'max'), Approx(1000 * (1 - 2 ** 0.5))), (P + ('B_mm', 'median'), 500.0),
    (OWN + ('loss_sign_counts',), [0, 6, 0]), (DON + ('loss_sign_counts',), [0, 120, 0]),
    (SIGN + ('action', 'hit'), 0.0), (('intervals', 'L'), {'valid': 1000, 'na': 0, 'interval': [0.0, 0.0]})])

case('empty_pool_all', [tie_with_winner] * 6, [
    (P + ('primary',), SIX), (P + ('empty_pool_windows',), 6),
    (OWN, {'gain_sign_counts': [0, 0, 0], 'loss_sign_counts': [0, 0, 0], 'delta': NONE3, 'TV': None}),
    (DON, {'gain_sign_counts': [0, 0, 0], 'loss_sign_counts': [0, 0, 0], 'delta': NONE3, 'TV': None}),
    (('support', 'donor_loss'), 0), (('support', 'primary_L'), 6), (('intervals', 'TV_donor'), HIDDEN),
    (('intervals', 'L'), {'valid': 1000, 'na': 0, 'interval': [1.0, 1.0]}),
    (SIGN + ('action',), {'hit': 1.0, 'majority': 1.0, 'donor': None}),
    (('support', 'companion', 'min6', 'delete', '1', 'all'), {'windows': 6, 'donor_windows': 0})],
    empty=range(6))

case('empty_pool_mixed', [tie_with_winner] * 12, [
    (P + ('primary',), cell(1.0, 1.0, 1.0, 12, 12, 12, 12, 12)), (P + ('empty_pool_windows',), 6),
    (OWN + ('loss_sign_counts',), [6, 0, 0]), (DON + ('loss_sign_counts',), [120, 0, 0]),
    (('support', 'donor_loss'), 6), (('support', 'primary_L'), 12),
    (SIGN + ('action',), {'hit': 1.0, 'majority': 1.0, 'donor': 1.0}),
    (('support', 'companion', 'min6', 'delete', '1', 'all'), {'windows': 12, 'donor_windows': 6})],
    empty=range(6))

case('support_four_suppressed', [tie_with_winner] * 4, [
    (P + ('primary',), cell(None, None, None, None, None, None, None, None)), (P + ('variants', 'switch'), ZERO),
    (P + ('g_zero',), None), (P + ('zero_error_time_pairs',), None), (P + ('max_bound_violation_mm',), None),
    (P + ('contributing_windows',), 4), (P + ('windows',), 4), (P + ('gain_side',), {'hits': 0, 'gains': 0}),
    (P + ('B_mm', 'n'), None), (P + ('B_mm', 'median'), None), (P + ('band_D_mm', 'n'), 0),     # item 1: 4 -> null
    (OWN + ('loss_sign_counts',), NONE3), (DON + ('loss_sign_counts',), NONE3), (OWN + ('gain_sign_counts',), [0, 0, 0]),
    (('suppressed', 'point/primary/L'), 4), (('suppressed', 'companion/min6/delete'), 4),
    (('suppressed', 'companion/min6/delete/sign/1/all'), 4),
    (DELETE + ('actions',), None), (DELETE + ('windows',), None), (DELETE + ('top_windows',), 4),
    (DELETE + ('switch_rate',), None), (DELETE + ('pearson', 'n'), 0), (DELETE + ('pearson', 'excluded'), None),
    (SIGN + ('actions',), None), (SIGN + ('windows',), 4),
    (SIGN + ('action',), {'hit': None, 'majority': None, 'donor': None}),
    (('intervals', 'L'), HIDDEN), (('replicates',), [[None] * 5] * 1000)])

case('support_five_shown', [tie_with_winner] * 5, [
    (P + ('primary',), cell(1.0, 1.0, 1.0, 5, 5, 5, 5, 5)),
    (OWN + ('loss_sign_counts',), [5, 0, 0]), (DON + ('loss_sign_counts',), [100, 0, 0]),
    (DELETE + ('actions',), 5), (DELETE + ('windows',), 5), (SIGN + ('actions',), 5), (SIGN + ('windows',), 5),
    (('intervals', 'L'), {'valid': 1000, 'na': 0, 'interval': [1.0, 1.0]})])

case('no_loss', [gain_only] * 6, [
    (P + ('primary',), cell(None, 1.0, 1.0, 0, 0, 6, 6, 6)), (P + ('gain_side',), {'hits': 6, 'gains': 6}),
    (P + ('band_D_mm', 'n'), 0), (P + ('B_mm', 'median'), 125.0),
    (OWN + ('gain_sign_counts',), [0, 0, 6]), (DON + ('gain_sign_counts',), [0, 0, 120]),
    (('intervals', 'L'), HIDDEN), (('suppressed', 'point/primary/L'), 0)])

case('loss_support_four_with_six_actions', [tie_with_winner] * 4 + [gain_only] * 2, [
    (P + ('primary',), cell(None, 1.0, 1.0, None, None, 6, 6, 6)), (P + ('gain_side',), {'hits': None, 'gains': None}),
    (DELETE + ('actions',), 6), (('intervals', 'L'), HIDDEN)])

case('support_one_three_actions', [band_three], [
    (P + ('band_D_mm', 'n'), None), (P + ('B_mm', 'n'), None), (P + ('band_D_mm', 'median'), None), (P + ('g_zero',), None),
    (P + ('primary', 'actions'), None), (P + ('contributing_windows',), 1), (('support', 'band'), 1),
    (('support', 'primary_Kp'), 1), (('suppressed', 'point/band_D_mm'), 1), (('suppressed', 'point/B_mm'), 1),
    (DELETE + ('actions',), None), (DELETE + ('top_windows',), 1)])

case('band_support_four', [g_zero] * 4 + [tie_with_winner] * 2, [
    (P + ('band_D_mm', 'n'), None), (P + ('band_D_mm', 'median'), None), (P + ('B_mm', 'n'), 6), (P + ('g_zero',), 4),
    (('support', 'band'), 4), (('suppressed', 'point/band_D_mm'), 4)])

case('band_support_five', [g_zero] * 5, [
    (P + ('band_D_mm', 'n'), 5), (P + ('B_mm', 'n'), 5), (('support', 'band'), 5)])

case('distribution_support_zero', [still] * 6, [
    (P + ('band_D_mm', 'n'), 0), (P + ('B_mm', 'n'), 0), (P + ('B_mm', 'median'), None), (P + ('primary',), ZERO),
    (('suppressed', 'point/band_D_mm'), 0), (('suppressed', 'point/B_mm'), 0)])

case('donor_record_absent', [tie_with_winner] * 6, [], record='absent')
case('donor_digest_unequal', [tie_with_winner] * 6, [], record='unequal')


# ------------------------------------------------------------------------------------------------ cross-seed fixtures
A = ([tie_with_winner] * 6, 'right')
G = ([g_zero] * 6, 'right')
J = ([tie_with_winner] * 4 + [gain_only] * 2, 'right')
I = ([gain_only] * 6, 'right')
BAD = ([tie_with_winner] * 6, 'unequal')


def joint(name, specs, passers, table, want_status):
    root = os.path.join(T, 'joint_' + name)
    os.makedirs(root)
    sums = {}
    docs, failed, marks = {}, {}, {}
    for s in L.SEEDS:
        if not specs[s]:
            sums[s], failed[s] = {}, 'seed_record_absent'
        elif specs[s][0] == 'failure_only':
            _, category, failed[s], tampered = specs[s]
            sums[s] = failure_only(root, s, category, tampered)
        else:
            sums[s] = seed_run(root, s, specs[s][0], (), specs[s][1])[0]
            if specs[s][1] == 'right':
                docs[s] = reference(s, specs[s][0], (), marks)
            else:
                failed[s] = 'donor_sequence_mismatch'
    products = JM.Products.__new__(JM.Products)
    products.root, products.sums = root, sums
    writer = Writer(root)
    PJ.run(writer, products, IDS[:6], list(passers))
    rel = L.s1_main()
    case_name = 'joint ' + name
    chk.same(sorted(writer.written), [rel], '%s | files written' % case_name)
    if rel not in writer.written:
        return
    doc = L.jload(os.path.join(root, rel))
    chk.same(SCHEMA.check(rel, doc, IDS)[1], [], '%s | closed field list, no identifier' % case_name)
    expect(case_name, doc, [(('status',), want_status), (('passing',), list(passers)), (('n_passing',), len(passers)),
                            (('gates',), {str(s): s in passers for s in L.SEEDS}),
                            (('disclosure',), W['disclosure'])] + table)
    n, diffs = L.exact(doc, R.expected_joint(D, IDS[:6], docs, list(passers), failed=failed, marks=marks))
    chk.ok(not diffs, '%s | adapter agrees with the reference, scalars %d' % (case_name, n), diffs[:8] or '')
    return doc


HIGH, MID = 'L>=0.80', '0.50<=L<0.80'
NO_SITE = [(('site', k), None) for k in ('mean', 'companion_mean', 'intervals', 'K_seed_range', 'tier', 'reading_text',
                                         'sentence_B_clause', 'seed_qualifier', 'qualifier_text')]
ARCHIVED = {'status': W['archived']}
S = ('site',)
joint('three_pass', {S06: A, S07: G, S08: A}, [S06, S07, S08], [
    (S + ('tier',), MID), (S + ('reading_text',), W['reading'][MID]), (S + ('sentence_B_clause',), W['clause'][MID]),
    (S + ('seed_qualifier',), True), (S + ('qualifier_text',), W['qualifier']), (S + ('label',), None),
    (S + ('reason',), None), (S + ('windows_aligned',), True),
    (S + ('mean', 'primary', 'L'), Approx(2 / 3)), (S + ('mean', 'primary', 'losses'), 6.0),
    (S + ('mean', 'label'), '<absent>'), (S + ('K_seed_range',), {'min': 0.0, 'max': 1.0}),
    (S + ('intervals', 'L', 'interval'), Approx([2 / 3, 2 / 3])),
    (S + ('mean', 'gain_side'), {'hits': None, 'gains': None}), (S + ('mean', 'band_D_mm', 'n'), None),
    (S + ('mean', 'B_mm', 'n'), 6.0), (S + ('mean', 'donor', 'own', 'gain_sign_counts'), NONE3),
    (S + ('companion_mean', 'min6', 'replace', 'actions'), None),
    (S + ('companion_mean', 'min6', 'replace', 'top_windows'), 0.0)], 'complete')

TWO = [(S + ('tier',), HIGH), (S + ('reading_text',), W['reading'][HIGH]), (S + ('sentence_B_clause',), W['clause'][HIGH]),
       (S + ('seed_qualifier',), False), (S + ('qualifier_text',), None), (S + ('label',), W['two']),
       (S + ('reason',), None), (S + ('mean', 'label'), W['two']), (S + ('companion_mean', 'label'), W['two']),
       (S + ('K_seed_range',), {'min': 1.0, 'max': 1.0, 'label': W['two']}), (S + ('mean', 'primary', 'L'), 1.0),
       (('seeds', str(S07)), ARCHIVED), (('seeds', str(S06), 'status'), 'interpreted')] + \
      [(S + ('intervals', m, 'label'), W['two']) for m in ('L', 'K', 'p', 'TV_own', 'TV_donor')]
joint('two_pass', {S06: A, S07: G, S08: A}, [S06, S08],
      TWO + [(('analysis_status', str(S07)), {'status': 'complete', 'category': None})], 'complete')
joint('two_pass_archived_seed_failed', {S06: A, S07: BAD, S08: A}, [S06, S08],
      TWO + [(('analysis_status', str(S07)), {'status': 'failed', 'category': 'donor_sequence_mismatch'})], 'complete')
joint('two_pass_archived_seed_absent', {S06: A, S07: None, S08: A}, [S06, S08],
      TWO + [(('analysis_status', str(S07)), {'status': 'failed', 'category': 'seed_record_absent'})], 'complete')
joint('two_pass_passer_failed', {S06: A, S07: BAD, S08: A}, [S06, S07], NO_SITE + [
    (S + ('label',), W['two']), (S + ('reason',), R.REASON['failed']), (S + ('windows_aligned',), '<absent>'),
    (('seeds', str(S07)), {'status': 'failed', 'category': 'donor_sequence_mismatch'}),
    (('seeds', str(S08)), ARCHIVED)], 'failed')
joint('one_pass', {S06: A, S07: G, S08: A}, [S07], NO_SITE + [
    (S + ('label',), None), (S + ('reason',), R.REASON[1]), (('seeds', str(S06)), ARCHIVED),
    (('seeds', str(S08)), ARCHIVED), (('seeds', str(S07), 'status'), 'interpreted'),
    (('seeds', str(S07), 'point', 'primary'), cell(0.0, 0.0, 0.0, 0, 6, 0, 6, 0))], 'complete')
joint('zero_pass', {S06: A, S07: G, S08: A}, [], NO_SITE + [
    (S + ('label',), None), (S + ('reason',), R.REASON[0])] + [(('seeds', str(s)), ARCHIVED) for s in L.SEEDS], 'complete')
joint('small_loss_cell_in_one_seed', {S06: A, S07: J, S08: A}, [S06, S07, S08], [
    (S + ('tier',), None), (S + ('reading_text',), None), (S + ('reason',), R.REASON['small']),
    (S + ('mean', 'primary', 'L'), None), (S + ('mean', 'primary', 'losses'), None),
    (S + ('mean', 'primary', 'K'), 1.0), (S + ('intervals', 'L'), HIDDEN)], 'complete')
joint('no_loss_in_one_seed', {S06: A, S07: I, S08: A}, [S06, S07, S08], [
    (S + ('tier',), None), (S + ('reason',), R.REASON['no_loss']), (S + ('mean', 'primary', 'L'), None),
    (S + ('mean', 'primary', 'losses'), None),                        # item 2: 4.0 -> null
    (S + ('mean', 'primary', 'loss_hits'), None), (S + ('mean', 'gain_side'), {'hits': None, 'gains': None}),
    (S + ('mean', 'variants', 'switch', 'actions'), None), (S + ('mean', 'band_D_mm', 'n'), None),
    (S + ('mean', 'donor', 'own', 'loss_sign_counts'), NONE3), (S + ('mean', 'primary', 'actions'), 6.0),
    (S + ('mean', 'B_mm', 'n'), 6.0), (S + ('mean', 'windows'), 6.0),
    (S + ('companion_mean', 'min6', 'replace', 'actions'), None),
    (S + ('companion_mean', 'min6', 'replace', 'windows'), None),
    (S + ('companion_mean', 'min6', 'replace', 'top_windows'), 0.0),
    (S + ('companion_mean', 'min6', 'delete', 'actions'), 6.0),
    (S + ('companion_mean', 'min6', 'delete', 'pearson', 'n'), 0.0)], 'complete')

BAND4 = ([g_zero] * 4 + [tie_with_winner] * 2, 'right')
joint('small_band_in_one_seed', {S06: G, S07: BAND4, S08: G}, [S06, S07, S08], [
    (S + ('mean', 'band_D_mm', 'n'), None), (S + ('mean', 'band_D_mm', 'median'), None), (S + ('mean', 'B_mm', 'n'), 6.0),
    (('seeds', str(S06), 'point', 'band_D_mm', 'n'), 6), (('seeds', str(S07), 'point', 'band_D_mm', 'n'), None)],
    'complete')

# item 4 (D1): (marker, category in the failure record, category expected in the cross-seed file, digest tampered)
for tag, written, want, tampered in (('import', 'unexpected_failure', 'unexpected_failure', False),
                                     ('write', 'unexpected_RuntimeError', 'unexpected_RuntimeError', False),
                                     ('stop', 'writer_exists', 'writer_exists', False),
                                     ('unbounded', 'Free text, not a label', 'unexpected_failure', False),
                                     ('not_text', 7, 'unexpected_TypeError', False),
                                     ('tampered', 'unexpected_failure', 'seed_products', True)):
    only = ('failure_only', written, want, tampered)
    joint('two_pass_archived_failure_only_' + tag, {S06: A, S07: only, S08: A}, [S06, S08],
          TWO + [(('analysis_status', str(S07)), {'status': 'failed', 'category': want})], 'complete')
    joint('two_pass_passer_failure_only_' + tag, {S06: A, S07: only, S08: A}, [S06, S07], NO_SITE + [
        (S + ('reason',), R.REASON['failed']), (('seeds', str(S07)), {'status': 'failed', 'category': want})], 'failed')

# ------------------------------------------------------------------------------------------------ gate, guard, import
for name, stat, want in (('absent', {}, False), ('null', {'model_minus_CV': None}, False),
                         ('interval null', {'model_minus_CV': {'n': 9, 'ci95': None}}, False),
                         ('upper null', {'model_minus_CV': {'n': 9, 'ci95': [-1.0, None]}}, False),
                         ('upper NaN', {'model_minus_CV': {'n': 9, 'ci95': [-1.0, float('nan')]}}, False),
                         ('upper zero', {'model_minus_CV': {'n': 9, 'ci95': [-1.0, 0.0]}}, False),
                         ('upper below zero', {'model_minus_CV': {'n': 9, 'ci95': [-1.0, -1e-12]}}, True)):
    chk.same(I8.usability_gate(stat)['pass'], want, 'usability gate | %s' % name)

root = os.path.join(T, 'writer_guard')
os.makedirs(root)
guard = Writer(root)
try:
    guard.json(L.s1_main(S06), {'bindings': PB.release_identity()}, 'GK')
    got = 'written'
except Stop as e:
    got = e.category
chk.same(got, 'forbidden_field', 'real Writer | release identity as bindings is refused')
try:
    guard.json(L.s1_main(S07), {'bindings': PB.product_bindings()}, 'GK')
    got = 'written'
except Stop as e:
    got = e.category
chk.same(got, 'written', 'real Writer | product bindings are written')
chk.same(sorted(guard.written), [L.s1_main(S07)], 'real Writer | files')

root = os.path.join(T, 'writer_class')                  # item 5 (D2)
os.makedirs(root)
guard = Writer(root)
FAILED_DOC = {'analysis': 'projection_sign_S1', 'status': 'failed'}
JOINT_FAILURE = 'joint/PROJECTION_SIGN_FAILURE.json'
for rel, classes, want in ((JOINT_FAILURE, 'GKL', 'writer_class'), (JOINT_FAILURE, 'L', 'writer_class'),
                           (JOINT_FAILURE, 'GK', 'written'), (L.s1_main(), 'GKL', 'written'),
                           ('seed/%d/PROJECTION_SIGN_FAILURE.json' % S06, 'GKL', 'writer_class'),
                           (L.s1_main(S06), 'GKL', 'writer_class'), (L.s1_main(S06), 'GK', 'written')):
    try:
        guard.json(rel, FAILED_DOC, classes)
        got = 'written'
    except Stop as e:
        got = e.category
    chk.same(got, want, 'real Writer | %s with classes %s' % (rel, classes))
chk.same(sorted(guard.written), sorted([JOINT_FAILURE, L.s1_main(), L.s1_main(S06)]), 'real Writer classes | files')

root = os.path.join(T, 'marker_map')                    # item 2: every marker the seed hook can set
os.makedirs(root)
plain_fns = PS.hide, PS.withhold, PS.publish_point, PS.publish_companion
seen, trees, unpaired = [], {}, []


def spy_hide(cell, keys, units, name, suppressed):
    keys = tuple(keys)
    seen.append([cell, set(keys), name])
    return plain_fns[0](cell, keys, units, name, suppressed)


def spy_withhold(cell, keys, units):
    if seen and seen[-1][0] is cell:
        seen[-1][1] |= set(keys)
    else:
        unpaired.append(sorted(keys))
    return plain_fns[1](cell, keys, units)


def spy_point(*a, **kw):
    trees['point'] = plain_fns[2](*a, **kw)
    return trees['point']


def spy_companion(*a, **kw):
    out = plain_fns[3](*a, **kw)
    trees['companion'] = out[0]
    return out


PS.hide, PS.withhold, PS.publish_point, PS.publish_companion = spy_hide, spy_withhold, spy_point, spy_companion
written = seed_run(root, S06, [band_three])[0]
PS.hide, PS.withhold, PS.publish_point, PS.publish_companion = plain_fns
chk.same(sorted(written), [L.s1_main(S06)], 'marker map | files written')
chk.same(unpaired, [], 'marker map | every withheld field belongs to the cell marked just before')
chk.same([len(seen), len({x[2] for x in seen})], [316, 316], 'marker map | markers of the seed hook, all different')
if L.s1_main(S06) in written and len(trees) == 2:
    doc = L.jload(os.path.join(root, L.s1_main(S06)))
    chk.same(sorted(k for k in doc['suppressed'] if not k.startswith('intervals/')), sorted(x[2] for x in seen),
             'marker map | at one scene every cell is marked')
    bad = []
    for cell, keys, marker in seen:
        got_cell, fields = PJ.marked_cell(trees['point'], trees['companion'], marker)
        if got_cell is not cell or set(fields) != keys:
            bad.append(marker)
    chk.ok(not bad, 'marker map | site cell and fields equal what the seed hook hides, markers %d' % len(seen), bad[:8] or '')
try:
    PJ.marked_cell({}, {}, 'unknown/cell')
    got = 'mapped'
except Stop as e:
    got = e.category
chk.same(got, 'projection_identity', 'marker map | an unknown marker stops the S1 reading')

root = os.path.join(T, 'import_failure')                # last: the module is made unimportable in this process
os.makedirs(root)
import womdr.hooks as HK                                # noqa: E402
sys.modules['womdr.projection_sign'] = None
hooks = HK.default_hooks({'stages': ['projection_sign']})
chk.same([type(h).__name__ for h in hooks], ['ProjectionSignUnavailable'], 'import failure | substitute hook')
writer = Writer(root)
hooks[0].prepare(S06, {}, None, None)
hooks[0].run({'seed': S06, 'W': writer})
rel = 'seed/%d/PROJECTION_SIGN_FAILURE.json' % S06
chk.same(sorted(writer.written), [rel], 'import failure | files written')
if rel in writer.written:
    chk.same(L.jload(os.path.join(root, rel)), {'analysis': 'projection_sign_S1', 'seed': S06, 'status': 'failed',
                                               'failure': {'stage': 'import', 'category': 'unexpected_failure'}},
             'import failure | record')

changes = X.binding_changes(os.environ['S12_D32'], D)     # what dev32 wrote for the same small ledgers
count = [0, 0, 0]
for rel, (digest, rows) in sorted(t33_boundary_leaves.LEAVES.items()):
    stored, here = os.path.join(os.environ['S12_T32'], 'boundary', rel), os.path.join(T, rel)
    chk.same(L.sha_file(stored), digest, 'against dev32 | %s | stored digest as listed' % rel)
    if not chk.ok(os.path.isfile(here), 'against dev32 | %s | written by dev33' % rel):
        continue
    n, bad = X.delta(L.jload(stored), L.jload(here), rows, changes)
    chk.ok(not bad, 'against dev32 | %s | only the %d listed leaves and the binding digests differ, scalars %d' % (
        rel, len(rows), n), bad[:8] or '')
    count = [count[0] + 1, count[1] + n, count[2] + len(rows)]
chk.note('against dev32: files %d | scalars %d | listed leaves %d' % tuple(count))
chk.finish()
