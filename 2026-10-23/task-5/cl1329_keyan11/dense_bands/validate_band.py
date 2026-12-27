"""Response validator for the pooled candidate-range bands (research 11, 2026-12-23).  Import is inert.
accepted(groups, model) is True only for the exact shape bandcore.assemble writes: the model name; three seeds, each with
window and aligned counts, the eight difference cells ({'n'} at support <= 4, else n, mean and a two-end ci95 with
lo <= mean <= hi not required, lo <= hi required), the draw-matrix digest and the reproduce record (14 stored keys, largest
differences finite and <= 1e-9); the pooled part, either 'pooled' (eight cells, {'n'} or n, point, band; point = the
fsum of the three seed means / 3 exactly; supports equal to the seeds'; U1-D + U32-U1 + Uall-U32 = Uall-D within 1e-9
for the pooled points and for each seed's means) or 'not pooled' with the bounded reasons and the seeds' cells kept.
No value is printed by this module."""
import math
import re

SEEDS = ('20261006', '20261007', '20261008')
FLAVOURS = ('raw', 'abstain')
DIFFS = ('U1_minus_D', 'U32_minus_U1', 'Uall_minus_U32', 'Uall_minus_D')
DKEYS = tuple('alignment_%s_%s' % (f, x) for f in FLAVOURS for x in DIFFS)
REASONS = ('ordered window lists differ', 'draw matrices differ')
MODELS = ('DenseTNT', 'AutoBot', 'Wayformer')
TOL = 1e-9
HEX = re.compile('[a-f0-9]{64}')


def num(x):
    return type(x) is float and math.isfinite(x)


def count(x):
    return type(x) is int and not isinstance(x, bool) and x >= 0


def band(x):
    return type(x) is list and len(x) == 2 and all(num(v) for v in x) and x[0] <= x[1]


def seed_ok(g):
    if type(g) is not dict or set(g) != {'windows', 'aligned', 'cells', 'matrix_sha256', 'reproduce'}:
        return False
    if not (count(g['windows']) and g['windows'] > 4 and count(g['aligned']) and g['aligned'] <= g['windows']):
        return False
    if type(g['matrix_sha256']) is not str or not HEX.fullmatch(g['matrix_sha256']):
        return False
    r = g['reproduce']
    if type(r) is not dict or set(r) != {'stored_keys', 'ci95_largest_difference', 'replicate_band_largest_difference'}:
        return False
    if r['stored_keys'] != 14 or not all(num(r[k]) and 0 <= r[k] <= TOL for k in r if k != 'stored_keys'):
        return False
    c = g['cells']
    if type(c) is not dict or set(c) != set(DKEYS):
        return False
    for key in DKEYS:
        x = c[key]
        if type(x) is not dict or not count(x.get('n')) or x['n'] > g['windows']:
            return False
        if x['n'] <= 4:
            if set(x) != {'n'}:
                return False
        elif set(x) != {'n', 'mean', 'ci95'} or not num(x['mean']) or not band(x['ci95']):
            return False
    for f in FLAVOURS:
        names = ['alignment_%s_%s' % (f, d) for d in DIFFS]
        if len({c[x]['n'] for x in names}) != 1:
            return False
        if 'mean' in c[names[0]]:
            if abs(math.fsum(c[x]['mean'] for x in names[:3]) - c[names[3]]['mean']) > TOL:
                return False
    return c['alignment_raw_U1_minus_D']['n'] == g['aligned'] == c['alignment_abstain_U1_minus_D']['n']


def pooled_ok(p, seeds):
    if type(p) is not dict or p.get('status') not in ('pooled', 'not pooled'):
        return False
    if p['status'] == 'not pooled':
        return (set(p) == {'status', 'reasons'} and type(p['reasons']) is list and 0 < len(p['reasons']) <= 2 and
                len(set(p['reasons'])) == len(p['reasons']) and all(r in REASONS for r in p['reasons']))
    if set(p) != {'status', 'cells', 'windows', 'aligned'} or type(p['cells']) is not dict or set(p['cells']) != set(DKEYS):
        return False
    if any(p[k] != seeds[s][k] for s in SEEDS for k in ('windows', 'aligned')):
        return False
    for key in DKEYS:
        x = p['cells'][key]
        if type(x) is not dict or any(x.get('n') != seeds[s]['cells'][key]['n'] for s in SEEDS):
            return False
        if x['n'] <= 4:
            if set(x) != {'n'}:
                return False
            continue
        if set(x) != {'n', 'point', 'band'} or not num(x['point']) or not band(x['band']):
            return False
        if x['point'] != math.fsum(seeds[s]['cells'][key]['mean'] for s in SEEDS) / len(SEEDS):
            return False
    for f in FLAVOURS:
        names = ['alignment_%s_%s' % (f, d) for d in DIFFS]
        if 'point' in p['cells'][names[0]]:
            if abs(math.fsum(p['cells'][x]['point'] for x in names[:3]) - p['cells'][names[3]]['point']) > TOL:
                return False
    return True


def accepted(groups, model):
    try:
        g = groups
        if model not in MODELS or type(g) is not dict or \
                set(g) != {'model', 'source', 'pooled', 'seeds', 'ordered_ids_same'} or g['model'] != model:
            return False
        if type(g['source']) is not dict or type(g['ordered_ids_same']) is not bool:
            return False
        if type(g['seeds']) is not dict or set(g['seeds']) != set(SEEDS):
            return False
        if not all(seed_ok(g['seeds'][s]) for s in SEEDS):
            return False
        if not pooled_ok(g['pooled'], g['seeds']):
            return False
        if g['pooled']['status'] == 'pooled' and not g['ordered_ids_same']:
            return False
        return True
    except Exception:
        return False
