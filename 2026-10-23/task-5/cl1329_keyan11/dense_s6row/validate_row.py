"""PC return check for rowx.py (research 11, 2026-12-23).  accepted(groups) is True only for the exact contract of
rowx.extract(): three seed rows, the pooled row and the source record; every key, type and range fixed; any other key,
type, number or text: False.  Standalone; prints nothing."""
import math
import re

SEEDS = ('20261006', '20261007', '20261008')
CELLS = ('primary', 'switch', 'stay', 'top1')
RATES = ('L', 'K', 'p')
COUNTS = ('loss_hits', 'losses', 'certified', 'actions', 'agreement_hits')
SIDES = ('own', 'donor')
SIGNS = ('gain_sign_counts', 'loss_sign_counts')
SCALARS = ('windows', 'contributing_windows', 'empty_pool_windows')
METRICS = ('L', 'K', 'p', 'TV_own', 'TV_donor')
SUPPORT = ('primary_L', 'primary_Kp', 'gain', 'band', 'donor_gain', 'donor_loss', 'switch_L', 'switch_Kp', 'stay_L',
           'stay_Kp', 'top1_L', 'top1_Kp', 'deletion')
TIERS = ('L>=0.80', '0.50<=L<0.80', 'L<0.50')
MARK = re.compile(r'[A-Za-z0-9_/]{1,120}')
SOURCE = dict(extraction='DenseTNT-CL1330-T1-a01-joinx-r2', folder='/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r2',
              result_sha256='e5cd5ae92ecb9efc65855e94da801af3f25a620735b3b7486556840a9e6638f9',
              record_sha256='3c3ab0a981ffd8bc2f937ac4f6f71899dbf1eed236c8f6e96db2575cca8d7294')
FUNCTION = 'cl485_core.site_summary via projected.site (stored by DenseTNT-CL1330-T1-a01-joinx-r2)'


class No(Exception):
    pass


def ok(b):
    if not b:
        raise No


def num(x):
    ok(type(x) in (int, float) and math.isfinite(x))


def opt(x):
    if x is not None:
        num(x)


def cnt(x):
    ok(x is None or (type(x) is int and 0 <= x <= 10 ** 7))


def keys(d, k):
    ok(type(d) is dict and set(d) == set(k))


def triple(x, f):
    if x is not None:
        ok(type(x) is list and len(x) == 3)
        for v in x:
            f(v)


def cells(c, pooled):
    keys(c, CELLS)
    for name in CELLS:
        keys(c[name], RATES + COUNTS)
        for r in RATES:
            opt(c[name][r])
        for n in COUNTS:
            (opt if pooled else cnt)(c[name][n])


def donor(d, pooled):
    keys(d, SIDES)
    for side in SIDES:
        keys(d[side], SIGNS + ('delta', 'TV'))
        for s in SIGNS:
            triple(d[side][s], opt if pooled else cnt)
        triple(d[side]['delta'], opt)
        opt(d[side]['TV'])


def intervals(iv):
    if iv is None:
        return
    keys(iv, METRICS)
    for m in METRICS:
        x = iv[m]
        if x == {'suppressed': True}:
            continue
        keys(x, ('band', 'valid', 'na'))
        b = x['band']
        if b is not None:
            ok(type(b) is list and len(b) == 2)
            num(b[0])
            num(b[1])
            ok(b[0] <= b[1])
        cnt(x['valid'])
        cnt(x['na'])


def marks(x):
    ok(type(x) is list and len(x) <= 2000 and all(type(m) is str and MARK.fullmatch(m) for m in x) and x == sorted(x))


def seed(r):
    keys(r, ('cells', 'tier', 'switch_share', 'switch_and_stay_losses_sum_to_primary', 'donor', 'scalars', 'intervals',
             'support', 'suppressed'))
    cells(r['cells'], False)
    ok(r['tier'] is None or r['tier'] in TIERS)
    keys(r['switch_share'], ('numerator', 'denominator', 'value'))
    cnt(r['switch_share']['numerator'])
    cnt(r['switch_share']['denominator'])
    opt(r['switch_share']['value'])
    ok(r['switch_and_stay_losses_sum_to_primary'] in (None, True, False))
    donor(r['donor'], False)
    keys(r['scalars'], SCALARS)
    for v in r['scalars'].values():
        cnt(v)
    intervals(r['intervals'])
    keys(r['support'], SUPPORT)
    for v in r['support'].values():
        cnt(v)
    marks(r['suppressed'])


def pooled(p):
    keys(p, ('cells', 'tier', 'seed_qualifier', 'K_seed_range', 'donor', 'scalars', 'intervals', 'suppressed', 'label',
             'windows_aligned', 'function'))
    cells(p['cells'], True)
    ok(p['tier'] is None or p['tier'] in TIERS)
    ok(p['seed_qualifier'] in (None, True, False))
    if p['K_seed_range'] is not None:
        keys(p['K_seed_range'], ('min', 'max'))
        opt(p['K_seed_range']['min'])
        opt(p['K_seed_range']['max'])
    donor(p['donor'], True)
    keys(p['scalars'], SCALARS)
    for v in p['scalars'].values():
        opt(v)
    intervals(p['intervals'])
    marks(p['suppressed'])
    ok(p['label'] is None or (type(p['label']) is str and len(p['label']) <= 300))
    ok(p['windows_aligned'] is True and p['function'] == FUNCTION)


def accepted(groups):
    try:
        keys(groups, ('seeds', 'pooled', 'source'))
        keys(groups['seeds'], SEEDS)
        for s in SEEDS:
            seed(groups['seeds'][s])
        pooled(groups['pooled'])
        src = groups['source']
        keys(src, tuple(SOURCE) + ('numpy',))
        ok(all(src[k] == v for k, v in SOURCE.items()))
        ok(type(src['numpy']) is str and re.fullmatch(r'[0-9][0-9a-z.+]{0,19}', src['numpy']))
        return True
    except Exception:
        return False
