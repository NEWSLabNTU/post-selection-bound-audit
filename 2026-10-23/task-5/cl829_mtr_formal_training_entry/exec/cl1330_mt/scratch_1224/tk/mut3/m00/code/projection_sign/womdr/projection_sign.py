"""S1 projection-sign hook: the WOMD site adapter of registration v0.10 (CL436 supplement 10; spec amendment 01, rows
273-281 and 285).

Runs inside the single read, after item 12. Reads the formal original ledger of this seed and nothing else from disk;
takes the truth already in this process's memory and the donor draws item 12 actually made. It never calls a provider,
builds a cache, or selects or ranks anything. Every statistic comes from the frozen cl485_core (67a947f1...) and the
cl474_core / cl240_core it imports; this module only feeds inputs, counts distinct supporting scenes for the suppression
rule of spec v0.3, and serializes.

Failure isolation (registration 7.4): an exception of this analysis is caught, recorded as this analysis's failed state
with bounded labels, and written. It is never raised to the host. An abrupt end of the process cannot be caught.
"""
import os
import re

import numpy as np

from . import inputs as IN
from . import projection_bindings as PB
from .common import Stop, donor_sequence_sha256, ids_digest, sha256_file, utf8_key
from .writers import SUPPRESS_AT, _LABEL, _clean

SITE_INDEX = 1                                          # implementation spec: S1
ANALYSIS = 'projection_sign_S1'
CELL_KEYS = {'L': ('L', 'loss_hits', 'losses'), 'Kp': ('K', 'p', 'certified', 'actions', 'agreement_hits')}


def category_of(exc):
    """Bounded label only; no exception text (spec 503)."""
    if isinstance(exc, Stop) and _LABEL.fullmatch(exc.category):
        return exc.category
    name = type(exc).__name__
    return 'unexpected_' + name if re.fullmatch(r'[A-Za-z][A-Za-z0-9_]{0,39}', name) else 'unexpected_failure'


def load_core():
    """The three bound core modules, as loaded, must be the packaged bytes of the freeze record."""
    import cl485_core as K
    loaded = {'frozen/cl485_core.py': K.__file__, 'frozen/cl474_core.py': K.ref.__file__,
              'cl298/cl240_core.py': K.ref.C.__file__}
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for rel, path in loaded.items():
        if os.path.realpath(path) != os.path.realpath(os.path.join(root, rel)) or sha256_file(path) != PB.CORE[rel]:
            raise Stop('projection_binding', 'core module')
    return K


# ------------------------------------------------------------------------------------------------ suppression
def _blank(v, units):
    if isinstance(v, dict):
        return {k: _blank(x, units) for k, x in v.items()}
    if isinstance(v, list):
        return [_blank(x, units) for x in v]
    if units == 0 and type(v) is int and v == 0:
        return 0                                        # implementation spec: zero-denominator counts stay integer 0
    return None


def hide(cell, keys, units, name, suppressed):
    """Spec v0.3 small-cell rule; the key structure is kept so that a site mean over a hidden leaf is null."""
    if units > SUPPRESS_AT:
        return
    for k in keys:
        cell[k] = _blank(cell[k], units)
    suppressed[name] = int(units)


def withhold(cell, keys, units):
    """Amendment 01 revision 2, companion cells: these counts are not the cell's count of supporting scenes, and the
    reader's addendum-cell rule drops them, so a small cell gives none of them, also at zero support."""
    if units <= SUPPRESS_AT:
        for k in keys:
            cell[k] = None


class Support:
    """Distinct supporting scenes of each output cell, read off the core's own per-window results."""

    def __init__(self):
        self.n = dict.fromkeys(('primary_L', 'primary_Kp', 'gain', 'band', 'donor_gain', 'donor_loss', 'switch_L',
                                'switch_Kp', 'stay_L', 'stay_Kp', 'top1_L', 'top1_Kp'), 0)

    def add(self, seed, wid, before):
        row = seed.rows[wid]
        for name, hit in (('primary_L', row[1] > 0), ('primary_Kp', row[3] > 0), ('gain', row[3] > row[1]),
                          ('band', len(seed.band_d[-1]) > 0), ('donor_gain', row[5:8].sum() > 0),
                          ('donor_loss', row[8:11].sum() > 0)):
            self.n[name] += int(bool(hit))
        for cell in ('switch', 'stay', 'top1'):
            step = seed.extra[cell] - before[cell]
            self.n[cell + '_L'] += int(step[1] > 0)
            self.n[cell + '_Kp'] += int(step[3] > 0)

    def metric_units(self):
        tv = min(self.n['donor_gain'], self.n['donor_loss'])
        return {'L': self.n['primary_L'], 'K': self.n['primary_Kp'], 'p': self.n['primary_Kp'], 'TV_own': tv,
                'TV_donor': tv}


def publish_point(out, sup, deletion_windows, suppressed):
    point = _clean(out)
    point['zero_error_time_pairs'] = point.pop('zero_error_window_frames')          # amendment 01, row 278
    n = sup.n
    cells = [('primary', point['primary'])] + [(k, v) for k, v in point['variants'].items()]
    for name, cell in cells:
        for part, keys in CELL_KEYS.items():
            hide(cell, keys, n['%s_%s' % (name, part)], 'point/%s/%s' % (name, part), suppressed)
    tv = min(n['donor_gain'], n['donor_loss'])
    for side in ('own', 'donor'):
        cell = point['donor'][side]
        hide(cell, ('gain_sign_counts',), n['donor_gain'], 'point/donor/%s/gain' % side, suppressed)
        hide(cell, ('loss_sign_counts',), n['donor_loss'], 'point/donor/%s/loss' % side, suppressed)
        hide(cell, ('delta', 'TV'), tv, 'point/donor/%s/TV' % side, suppressed)
    for name, units in (('band_D_mm', n['band']), ('B_mm', n['primary_Kp'])):
        hide(point[name], list(point[name]), units, 'point/' + name, suppressed)        # n counts actions, not scenes
    hide(point, ('g_zero', 'zero_error_time_pairs'), n['primary_Kp'], 'point/zero_counts', suppressed)
    hide(point['gain_side'], ('hits', 'gains'), n['gain'], 'point/gain_side', suppressed)
    hide(point, ('max_bound_violation_mm',), deletion_windows, 'point/max_bound_violation_mm', suppressed)
    return point


def publish_companion(seed, tables, suppressed):
    out, support = _clean(tables), {}
    for method, groups in out.items():
        support[method] = {}
        for part, t in groups.items():
            comp = seed.companions[method][part]
            name = 'companion/%s/%s' % (method, part)
            hide(t, ('actions', 'switch_rate', 'top_agreement', 'pooled', 'magnitude_motion', 'sign_motion'),
                 t['top_windows'], name, suppressed)
            withhold(t, ('windows',), t['top_windows'])
            for corr in ('pearson', 'spearman'):
                hide(t[corr], ('mean', 'median', 'q05', 'q25', 'q75', 'q95'), t[corr]['n'], '%s/%s' % (name, corr),
                     suppressed)
                withhold(t[corr], ('excluded', 'too_few', 'constant'), t[corr]['n'])
            support[method][part] = {'0': {}, '1': {}}
            for (cut, split), stat in comp.support.items():
                cell = t['sign'][cut][split]
                where = '%s/sign/%s/%s' % (name, cut, split)
                support[method][part][cut][split] = {'windows': int(cell['windows']), 'donor_windows': int(stat.windows)}
                hide(cell, ('actions',), cell['windows'], where, suppressed)
                for weight in ('action', 'window'):
                    hide(cell[weight], ('hit', 'majority'), cell['windows'], '%s/%s' % (where, weight), suppressed)
                    hide(cell[weight], ('donor',), stat.windows, '%s/%s/donor' % (where, weight), suppressed)
    return out, support


def publish_intervals(K, reps, sup, suppressed):
    units = sup.metric_units()
    ivs = _clean(K.intervals(reps))
    shown = np.array(reps, copy=True)
    for j, name in enumerate(K.METRICS):
        if units[name] <= SUPPRESS_AT:
            shown[:, j] = np.nan
            ivs[name] = {'valid': None, 'na': None, 'interval': None, 'suppressed_small_cell': True}
            suppressed['intervals/' + name] = int(units[name])
    return ivs, [[float(x) if np.isfinite(x) else None for x in row] for row in shown]


# ------------------------------------------------------------------------------------------------ computation
def compute(K, seed_id, ctx, donor_seq):
    """One seed. `donor_seq` receives both sequence digests as soon as each is known."""
    final, truth, cfg = list(ctx['final']), ctx['truth'], ctx['cfg']
    rec = ctx.get('item12_donors')
    if not isinstance(rec, dict) or len(rec.get('indices', ())) != len(final):
        raise Stop('donor_sequence_absent', 'item 12 draws')
    donor_seq['item12_sha256'] = rec['sha256']
    n = len(final)
    ledger = IN.Ledger(dict(cfg['ledgers'][str(seed_id)], cache_index_sha256=cfg['cache']['index_sha256']),
                       ctx['cache'], seed_id)
    base = np.empty((n, 6, 30, 2), dtype=np.float64)
    modes = np.empty(n, dtype=np.int64)
    ys = np.empty((n, 30, 2), dtype=np.float64)
    for i, w in enumerate(final):                       # pass 1: every donor's baseline and in-memory truth
        arrays, _ = ledger.load(w)
        base[i] = arrays['traj'][0, :, :30, :2]
        modes[i] = K.ref.C.top1_xy(arrays['traj'][:1], arrays['probs'][:1])[1][0]
        ys[i] = truth[w]
    if not np.isfinite(ys).all():
        raise Stop('projection_input', 'non-finite target')
    ys.setflags(write=False)
    best = K.ref.best_mode(K.ref.C.ade_mm(base, ys[:, None]), modes)        # as cl474_run.py:119-121
    ix = np.arange(n)
    dirs = {'top1': K.ref.unit(base[ix, modes] - ys), 'min6': K.ref.unit(base[ix, best] - ys)}
    seed, sup, used = K.Seed(), Support(), []
    for i, w in enumerate(final):                       # pass 2: ledger order within a window, final order across windows
        arrays, _ = ledger.load(w)
        draws = np.array(rec['indices'][i], dtype=np.int64, copy=True)
        if draws.ndim != 1 or len(draws) not in (0, 20) or (len(draws) and (draws.min() < 0 or draws.max() >= n)):
            raise Stop('donor_sequence', 'malformed draw')
        used.append(draws)
        before = {k: v.copy() for k, v in seed.extra.items()}
        seed.add(w, arrays['traj'], arrays['probs'], ys[i], arrays['a_type'], int(ctx['scenes'][w]['L']),
                 {m: d[draws] for m, d in dirs.items()})
        sup.add(seed, w, before)
    donor_seq['hook_sha256'] = donor_sequence_sha256(final, used)
    donor_seq['equal'] = donor_seq['hook_sha256'] == donor_seq['item12_sha256']
    donor_seq['draws'] = int(sum(len(d) for d in used))
    if not donor_seq['equal']:
        raise Stop('donor_sequence_mismatch', 'item 12 and hook sequences differ')
    out, tables = seed.finish()
    boot_ids, reps = K.bootstrap(seed.rows, SITE_INDEX)
    if boot_ids != sorted(final, key=utf8_key):
        raise Stop('projection_identity', 'bootstrap roster')
    suppressed = {}
    deletion_windows = int(seed.companions['min6']['delete'].full.best_n)
    point = publish_point(out, sup, deletion_windows, suppressed)
    companion, comp_support = publish_companion(seed, tables, suppressed)
    ivs, replicates = publish_intervals(K, reps, sup, suppressed)
    return {'point': point, 'companion': companion, 'intervals': ivs, 'replicates': replicates,
            'support': dict(sup.n, deletion=deletion_windows, companion=comp_support), 'suppressed': suppressed,
            'order_sha256': ids_digest(final), 'bootstrap_order_sha256': ids_digest(boot_ids)}


class ProjectionSignHook:
    name = 'projection_sign'

    def prepare(self, seed, cfg, cache, metas):
        try:
            return {'core': load_core(), 'category': None}
        except Exception as e:
            return {'core': None, 'category': category_of(e)}

    def run(self, ctx):
        """Never raises to the host."""
        doc = {'analysis': ANALYSIS, 'status': 'failed'}
        donor_seq = {'item12_sha256': None, 'hook_sha256': None, 'equal': False, 'draws': None}
        stage = 'prepare'
        try:
            seed = int(ctx['seed'])
            doc.update(seed=seed, site_index=SITE_INDEX, bindings=PB.product_bindings())
            ex = ctx['extra'][self.name]
            if ex['core'] is None:
                doc['failure'] = {'stage': stage, 'category': ex['category'] or 'unexpected_failure'}
            else:
                stage = 'compute'
                body = compute(ex['core'], seed, ctx, donor_seq)
                doc.update(body, status='complete', failure=None)
        except Exception as e:
            doc['failure'] = {'stage': stage, 'category': category_of(e)}
        doc['donor_sequence'] = donor_seq
        try:
            ctx['W'].json('seed/%d/PROJECTION_SIGN.json' % ctx['seed'], doc, 'GK')
            return
        except Exception as e:
            fail = {'analysis': ANALYSIS, 'seed': ctx.get('seed'), 'status': 'failed',
                    'failure': {'stage': 'write', 'category': category_of(e)}}
        try:
            ctx['W'].json('seed/%d/PROJECTION_SIGN_FAILURE.json' % ctx['seed'], fail, 'GK')
        except Exception:
            pass                                        # the joint consumer records an absent seed file as a failure
