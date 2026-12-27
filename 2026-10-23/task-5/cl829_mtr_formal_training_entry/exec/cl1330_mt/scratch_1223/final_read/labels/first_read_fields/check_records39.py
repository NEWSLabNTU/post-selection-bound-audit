"""Acceptance of one seed's sealed records. Supersedes check_records38.py (kept). Run it while the seed's process still
lives, before it is ended. It prints names, counts and digits of the gate, never a value.
F and C are judged apart: whatever happened to C, every F record is checked and F has its own verdict.
  F, C          journal version 2: exactly the six permitted columns per action and two per order row, nothing over;
                gains equal S0 minus the action; C names the input S chose, the same as F_statistics; the header has the fixed
                words and four digests, a row only names of agents, the counts that follow from them and one number (CV)
  every record  of this seed, of these F and C bytes and this index; the last one written under its name counts; the arrays
                listed here, all finite; every other entry at a place, of a kind and length that SHAPES39.txt knows, so
                there is no room for a number per window or action. A place that is refused only because no made-up run ever
                showed it is for a person to judge; the file stays as it is
  tied by value to other bytes of the seed, not only by the digest in the header:
    F_product     errors = S0 ADE of the F journal; W1, W2, W4 and main = differences of F_statistics' totals; second = main
                  within its own tolerance; native S0 ADE = mean error; six item 12a cells
    F_statistics  same gate as F_product; every name of the whole table; mean of E = mean error; five folds per arm;
                  the inputs S chose give the native S total
                  E, H, Hdel, Hdelall, W, CV and model_minus_CV = those worked out from the F journal
    F_projection  intervals = the registered function on the stored replicates; counts and ratios agree; losses, actions and
                  deletions of both versions = those of the F journal; what is not computed is absent, never a number
    F_profile, C_profile   every cell; the windows add up; C has F's constant velocity and C minus F is the difference
    F_endpoint    the replicates belong to the cells; E_FDE = S0 FDE of the native totals
  F_projection and F_endpoint name the ordered window list of the F journal
    C_product     locked = the five choices in the C journal; transfer = S0 minus the C-train choice
Tied to the seed by the header alone, not by value: the other arms of the table, the choices, item 12a, the executed share,
item 12b of F, and which draw each replicate row belongs to.
Usage: check_records39.py <folder with the records of one seed> [<folder of what finish() added> ...]
The folder that holds fit29 must be on PYTHONPATH.
Exit 0: F accepted, and C accepted or not due (gate failed). 1: something refused, each reason named. 3: F accepted, C is
not there (not offered, or its stream failed). HELD lines name what the registered small-cell rules keep back."""
import hashlib
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

import check_statistics31
import endpoint39 as P4
import fields31
import profile39 as P2
import projection39 as P3

HERE = Path(__file__).resolve().parent
COLUMNS = ['ADE', 'weighted64', 'min6', 'gain_ADE', 'gain_weighted64', 'gain_min6']
HEAD = {'version', 'seed', 'arm', 'source', 'order', 'index', 'formal', 'menu', 'unit', 'dtype', 'columns', 'order_columns',
        'order_slots', 'fixed_columns'}
ROW = {'sid', 'ix', 'slots', 'outs', 'rows', 'order_rows', 'cv_mm', 'selected', 'fixed'}
ARMS = ('C', 'CG', 'S', 'Sdonor', 'N1', 'N2', 'N3', 'N4', 'N5', 'N6')
CHOSEN = {a + '|F0' for a in ARMS} | {'N6-1se'}
RATIOS = {a + '|' + b for a in ('swap', 'native') for b in ('donor', 'sign', 'rot')}
ARRAYS = dict(F_product=['errors', 'W1', 'W2', 'W3', 'W4', 'main', 'second'], C_product=['locked', 'transfer'],
              F_statistics=['baseline'] + [a + '|F0' for a in ARMS] + ['N6-1se', 'M1', 'M2', 'S_choice'])
FIVE = list(P4.NATIVE + P4.PAIRS)
PLAIN = {'version', 'seed', 'arm', 'arrays', 'source', 'index'}
MORE = dict(F_product=({'gate', 'eps', 'native27', 'executed', 'item_12a'}, {'gate'}),
            F_statistics=({'gate', 'table', 'choices', 'unit', 'arms'}, {'gate', 'table'}), C_product=({'formal'}, None))
KEYS = tuple((HERE / 'KEYS33.txt').read_text('utf-8').split('\n')[:-1])
SHAPES = set((HERE / 'SHAPES39.txt').read_text('utf-8').split('\n')[:-1]) if (HERE / 'SHAPES39.txt').exists() else set()
METRICS = ('L', 'K', 'p', 'TV_own', 'TV_donor')
RAW = ('switched', 'entered', 'left', 'either', 'deletion_top1_outside_its_six')
sha = lambda b: hashlib.sha256(b).hexdigest()
number = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
digest = lambda x: isinstance(x, str) and re.fullmatch('[0-9a-f]{64}', x) is not None
band = lambda x: isinstance(x, list) and len(x) == 2 and all(map(number, x)) and x[0] <= x[1]


def marks():
    """Every marker the registered publish_point, publish_companion and publish_intervals can write (projection_sign.py)."""
    cells = ['primary'] + sorted({k.split('/')[2] for k in KEYS if k.startswith('point/variants/')})
    out = {'point/%s/%s' % (c, p) for c in cells for p in P3.PS.CELL_KEYS}
    out |= {'point/donor/%s/%s' % (a, b) for a in ('own', 'donor') for b in ('gain', 'loss', 'TV')}
    out |= {'point/' + k for k in ('band_D_mm', 'B_mm', 'zero_counts', 'gain_side', 'max_bound_violation_mm')}
    out |= {'intervals/' + k for k in METRICS}
    for m in P3.METHODS:
        for g in P3.GROUPS:
            at = 'companion/%s/%s' % (m, g)
            out |= {at, at + '/pearson', at + '/spearman'}
            for a in '01':
                for b in ('all', 'switch', 'stay'):
                    s = '%s/sign/%s/%s' % (at, a, b)
                    out |= {s} | {s + w for w in ('/action', '/window', '/action/donor', '/window/donor')}
    return out


MARKS = marks()


# ------------------------------------------------------------------------------------------------ files and their structure
def latest(folders, arm):
    """The last record written under this name over the folders of one seed, as staged_r9.kept() counts. None: no file."""
    have = {}
    for folder in folders:
        for p in Path(folder).iterdir():
            m = re.fullmatch(re.escape(arm) + r'(?:_(\d+))?', p.name)
            if m:
                k = int(m[1] or 1)
                if k in have:
                    raise ValueError('two files named ' + p.name)
                have[k] = p
    return have[max(have)].read_bytes() if have else None


def record(blob):
    """Header and arrays of one record; every byte must be used."""
    line, _, rest = blob.partition(b'\n')
    h, v = json.loads(line), {}
    for k, shape in h['arrays']:
        size = 8 * int(np.prod(shape))
        v[k], rest = np.frombuffer(rest[:size], '<f8').reshape(shape), rest[size:]
    if rest:
        raise ValueError('bytes left over')
    return h, v


def shape(kind, x, at=''):
    """Every place of a header with its kind of entry. Cells of one sort share one place. A blank is always allowed here."""
    if isinstance(x, dict) and set(x) == {'nonfinite'} and x['nonfinite'] in ('inf', '-inf', 'nan'):
        yield at, 'number'
    elif isinstance(x, dict) and x:
        for k, v in x.items():
            star = (kind == 'F_statistics' and at in ('table', 'choices') and k != 'resampling') or at in ('item_12a', 'document/cells', 'document/C_minus_F')
            if at != 'document' or k != 'suppressed':
                yield from shape(kind, v, (at + '/' if at else '') + ('*' if star else k))
    elif isinstance(x, (dict, list)):
        yield at, '%s of %d' % (type(x).__name__, len(x))
        for v in x if isinstance(x, list) else ():
            yield from shape(kind, v, at + '[]')
    elif isinstance(x, str):
        # A word without a digit is a category of the statistics; a text with digits must be one that is known.
        yield at, 'digest' if re.fullmatch('[0-9a-f]{64}', x) else 'word' if len(x) <= 40 and not re.search(r'\d', x) else 'text ' + x
    elif x is not None:
        yield at, 'flag' if isinstance(x, bool) else 'number'


def unknown(kind, x):
    """Entries at a place, of a kind or of a length that no registered program writes."""
    out = sorted({'%s: %s in %s' % (kind, what[:60], at or 'the top') for at, what in shape(kind, x)
                  if '\t'.join((kind, at, what)) not in SHAPES and not (at == 'arm' and re.fullmatch(r'text %s_\d+' % kind, what))
                  and not (at == 'arrays[][]' and what.startswith('list'))})
    marked = (x.get('document') or {}).get('suppressed')
    if marked is not None and not (isinstance(marked, dict) and all(k in MARKS and type(v) is int and 0 <= v <= 4 for k, v in marked.items())):
        out.append(kind + ': a marker of the small-cell rule that no registered program writes')
    return out


def described(r, name):
    """Kind and size of every entry of a row: nothing but names of agents, counts that follow from them, and one CV loss."""
    there = [x for x in r['slots'] if x is not None]
    m, k = len(there) - 1, len(r['outs'])
    return (all(isinstance(x, str) for x in [r['sid'], *there, *r['outs']]) and type(r['ix']) is int and len(r['slots']) == 32
            and (r['order_rows'], r['rows']) == (m, 1 + m + m * k) and (r['cv_mm'] is None or number(r['cv_mm']))
            and (r['selected'] is None and r['fixed'] is None if name == 'F' else
                 type(r['selected']) is int and 0 <= r['selected'] < r['rows'] and all(map(number, r['fixed']))))


def journal(blob, bad, name):
    at = blob.index(b'\n') + 1
    h = json.loads(blob[:at])
    if set(h) != HEAD or h['version'] != 2 or h['arm'] != name or h['columns'] != COLUMNS or h['order_columns'] != ['ADE', 'gain_ADE'] \
            or h['fixed_columns'] != ['C_eval', 'N6', 'S', 'S0', 'C_train'] or b'FDE' in blob[:at] \
            or (h['menu'], h['unit'], h['dtype'], h['order_slots']) != ('fit29.native.menu(slots,outs)', 'mm', '<f8', '1..m') \
            or not all(map(digest, (h['source'], h['order'], h['index']))) or not (h['formal'] is None if name == 'F' else digest(h['formal'])):
        bad.append(name + ': columns')
        return h, []
    rows = []
    while at < len(blob):
        try:
            end = blob.index(b'\n', at) + 1
            r = json.loads(blob[at:end])
            x = np.frombuffer(blob, '<f8', 6 * r['rows'], end).reshape(-1, 6)
            o = np.frombuffer(blob, '<f8', 2 * r['order_rows'], end + x.nbytes).reshape(-1, 2)
            assert set(r) == ROW and np.isfinite(x).all() and np.isfinite(o).all()
            assert r['fixed'] is None if name == 'F' else len(r['fixed']) == 5
        except Exception:
            bad.append('%s: layout after window %d' % (name, len(rows)))
            return h, rows
        if not (np.array_equal(x[0, :3] - x[:, :3], x[:, 3:]) and np.array_equal(x[0, 0] - o[:, 0], o[:, 1])):
            bad.append('%s: gains of window %d' % (name, len(rows)))
        if not described(r, name):
            bad.append('%s: entries of the row of window %d' % (name, len(rows)))
        rows.append((r, x))
        at = end + x.nbytes + o.nbytes
    if any(len({r[k] for r, _ in rows}) != len(rows) for k in ('sid', 'ix')):
        bad.append(name + ': a window twice')
    return h, rows


# ------------------------------------------------------------------------------------------------ projection
def leaves(x, at=''):
    if isinstance(x, dict) and x:
        for k, v in x.items():
            yield from leaves(v, at + '/' + k if at else k)
    else:
        yield at, x


def parent(root, path):
    for k in path.split('/')[:-1]:
        root = root[k]
    return root


def blanks(x):
    """Paths that a marker in the seed's own list holds back."""
    out = set()
    for mark in x['suppressed']:
        if not mark.startswith('intervals/'):
            cell, fields = P3.PJ.marked_cell(x['point'], x['companion'], mark)
            head = 'point/' if mark.startswith('point') else 'companion/'
            root = x['point'] if mark.startswith('point') else x['companion']
            out |= {head + p for p, v in leaves(root) for f in fields if parent(root, p) is cell and p.split('/')[-1] == f}
    return out


def window_list(who, d, ids, bad):
    if d['order_sha256'] != P3.C.ids_digest(ids):
        bad.append(who + 'another window list than the F journal')


def counted(f):
    """Losses and actions over 1 mm, minADE then Top-1, and the number of deletions: from the F journal."""
    x = np.concatenate([x[1:1 + r['order_rows']] for r, x in f])
    return [int(v) for k in (5, 3) for v in ((x[:, k] < -1).sum(), (abs(x[:, k]) > 1).sum())] + [len(x)]


def projection(d, ids, f, seed, bad, held):
    who, n = 'F_projection: ', len(ids)
    window_list(who, d, ids, bad)
    part = {k: d.get(k) for k in ('point', 'companion', 'intervals')}
    have = dict(leaves(part))
    wrong = [k for k in KEYS if k not in have] + [k + ' is not a registered name' for k in have if k not in KEYS and k.split('/')[-1] != 'suppressed_small_cell']
    if wrong:
        bad += [who + k for k in wrong]
        return
    hidden, p = blanks(d), d['point']
    blank = lambda v: v is None or isinstance(v, list) and all(x is None for x in v)
    for k, v in have.items():
        if k.split('/')[-1] in ('magnitude_motion', 'sign_motion'):
            bad += [] if v is None else [who + k + ' has a value']
        elif k.startswith('intervals/'):
            continue
        elif blank(v) and (k in hidden or re.fullmatch('companion/[^/]+/[^/]+/pooled', k)):          # or: all values equal
            held.append(who + k)
        elif not (number(v) or (isinstance(v, list) and len(v) == 3 and all(map(number, v)))):
            bad.append(who + k)
    # The registered function on the stored replicates gives the stored intervals; a marked metric has neither.
    r = np.array(d['replicates'], dtype=float)
    if r.shape != (1000, 5):
        bad.append(who + 'replicates')
    else:
        again = P3.PS.load_core().intervals(r)
        for j, k in enumerate(METRICS):
            v = d['intervals'][k]
            if 'intervals/' + k in d['suppressed']:
                held.append(who + 'interval ' + k)
                ok = v == dict(valid=None, na=None, interval=None, suppressed_small_cell=True) and np.isnan(r[:, j]).all()
            else:
                ok = v == again[k]
                if ok and v['na']:
                    held.append(who + 'interval %s, defined in %d of 1000 draws' % (k, v['valid']))
            if not ok:
                bad.append(who + 'interval %s and its replicates' % k)
    small = lambda have, want: have == want or have is None                 # None: held back, checked above
    a, b, last = p['primary'], p['variants']['top1'], d['raw_id']['deletions']
    if not all(map(small, (a['losses'], a['actions'], b['losses'], b['actions'], last), counted(f))):
        bad.append(who + 'losses, actions or deletions are not those of the F journal')
    if p['windows'] != n:
        bad.append(who + '%s windows instead of %d' % (p['windows'], n))
    q = d['donor_sequence']
    if not (q['equal'] is True and q['item12_sha256'] == q['hook_sha256'] and len(q['hook_sha256']) == 64
            and q['draws'] == 20 * (n - p['empty_pool_windows'])):
        bad.append(who + 'donors of item 12a')
    if d['seed'] != seed or d['site_index'] != 7 or d['bindings'] != P3.bindings() or d['absent'] != P3.ABSENT:
        bad.append(who + 'seed, site, program, or what is not computed')
    for a, m in (('L', 'loss_hits'), ('p', 'agreement_hits')):
        c = p['primary']
        k = c['losses' if a == 'L' else 'actions']
        if None not in (c[a], c[m], k) and k and not math.isclose(c[a], c[m] / k, rel_tol=1e-12):
            bad.append(who + a + ' is not its own ratio')
    r = d['raw_id']
    for k in RAW:
        m = r[k]['windows']
        if not number(m) or (r[k]['actions'] is None) != (0 < m <= 4 and r[k].get('suppressed_small_cell') is True):
            bad.append(who + 'raw-ID count ' + k)
        elif r[k]['actions'] is None:
            held.append(who + 'raw-ID actions ' + k)
    if not number(r['S0_top1_outside_its_six']['windows']) or not number(r['deletions']):
        bad.append(who + 'windows whose Top-1 is outside the six')


# ------------------------------------------------------------------------------------------------ item 12b, endpoint aggregates
def cells(who, c, names, n, x, bad, held):
    wrong = [k for k in names if k not in c] + ['%s is not a registered name' % k for k in c if k not in names]
    if wrong:
        bad += ['%s: %s' % (who, k) for k in wrong]
        return
    for k, v in c.items():
        if v['n'] <= 4:
            held.append('%s: %s' % (who, k))
            bad += [] if set(v) == {'n'} else ['%s: %s value beside a count of four or fewer' % (who, k)]
        elif not (number(v['mean_m']) and number(v['median_m'])):
            bad.append('%s: %s' % (who, k))
        elif v['A95'] is None and v['undefined'] > 0:
            held.append('%s: band of %s, %d draws without a window' % (who, k, v['undefined']))
        elif not band(v['A95']) or v['undefined'] != 0:
            bad.append('%s: band of %s' % (who, k))
    for label in {k.split('_')[0] for k in names}:
        for t in (10, 20, 30):
            m = lambda cell: c['%s_%d_%s' % (label, t, cell)]['n']
            a0 = sum(m('p%da%d' % (i, k)) for i in range(3) for k in range(3))
            if m('all') != n - (x['CV_missing'] if label == 'CV' else 0) or sum(m('p%d' % i) for i in range(3)) != m('all') \
                    or (label != 'CV' and a0 != n - x['a0_missing']):
                bad.append('%s: windows of %s at %d' % (who, label, t))


def profile(arm, d, n, seed, bad, held):
    who = arm + '_profile'
    if (d['analysis'], d['arm'], d['unit'], d['sign'], d['windows'], d['adapter_sha256'], d['seed']) != (
            P2.ITEM, arm, 'm', 'prediction minus truth, x forward', n, P2.ADAPTER, seed) or not d['training'].startswith('not done'):
        bad.append(who + ': seed, arm, unit, sign, windows or program')
    cells(who, d['cells'], P2.NAMES, n, d, bad, held)


def difference(c, f, n, bad, held):
    names = P2.NAMES[:len(P2.NAMES) * 2 // 3]
    cells('C_profile, C minus F', c['C_minus_F'], names, n, c, bad, held)
    if any(c['cells'][k] != f['cells'][k] for k in P2.NAMES if k.startswith('CV')):
        bad.append('C_profile: constant velocity differs from F')
    if any(v['n'] > 4 and abs(c['cells'][k]['mean_m'] - f['cells'][k]['mean_m'] - v['mean_m']) > 1e-9 for k, v in c['C_minus_F'].items()):
        bad.append('C_profile: C minus F is not the difference of the two')


def endpoint(d, ids, seed, passed, native, bad, held):
    want, who, n = FIVE if passed else FIVE[:3], 'F_endpoint: ', len(ids)
    window_list(who, d, ids, bad)
    P4.EP.check_seed(d['cells'], n, passed)
    if (d['windows'], d['columns'], d['unit'], d['adapter_sha256'], d['seed'], d['arm']) != (n, want, 'mm', P4.ADAPTER, seed, 'F'):
        bad.append(who + 'seed, windows, columns, unit or program')
    if n <= 4:
        held += [who + k for k in d['cells']]
        return
    c = d['cells']
    if not all(0 <= c[k]['point'] <= c['E_FDE']['point'] for k in ('H_FDE', 'Hdel_FDE')):
        bad.append(who + 'a gain below zero or above the error')
    if passed and native and abs(c['E_FDE']['point'] - native['S0_FDE30_mm']) > 1e-9:
        bad.append(who + 'E_FDE is not the S0 FDE of the native totals')
    r = np.array(d['replicates'], dtype=float)
    if r.shape != (2000, len(want)) or not np.isfinite(r).all():
        bad.append(who + 'replicates')
        return
    for k, x in zip(want, r.T):
        if abs(x.mean() - c[k]['point']) > .2 * c[k]['se_mm'] or not .8 * c[k]['se_mm'] <= x.std() <= 1.2 * c[k]['se_mm']:
            bad.append(who + k + ' and its replicates do not belong together')


# ------------------------------------------------------------------------------------------------ products and statistics
def product(h, v, s, f, n, bad, held):
    """s: header and arrays of F_statistics, or None."""
    who, e = 'F_product: ', v['errors']
    if not np.array_equal(e, [x[0, 0] for _, x in f]):
        bad.append(who + 'errors are not the S0 ADE of the F journal')
    if not h['gate']['pass']:
        return
    native = h['native27']
    if abs(math.fsum(e) / n - native['S0_ADE30_mm']) > 1e-9:
        bad.append(who + 'native S0 ADE is not the mean error')
    if v['main'].shape != (n, 8) or v['second'].shape != v['main'].shape or not np.allclose(v['main'], v['second'], rtol=0, atol=h['eps']):
        bad.append(who + 'the two computations of the main columns')
    if set(h['item_12a']) != RATIOS or not all(set(c) >= {'n', 'used', 'empty'} and c['n'] <= n and (c['used'] <= 4 or c.get('point') is not None)
                                               for c in h['item_12a'].values()):
        bad.append(who + 'item 12a')
    else:
        held += [who + 'item 12a, ' + k for k, c in h['item_12a'].items() if c['used'] <= 4]
    if not h['executed'] or 'absent' in h['executed']:
        held.append(who + 'executed share, ' + str((h['executed'] or {}).get('absent', 'null')))
    if s is None:
        return
    b, n6, one = s[1]['baseline'], s[1]['N6|F0'], s[1]['S|F0']
    if not all(np.array_equal(v[k], x) for k, x in (('W1', one - b), ('W4', n6 - b), ('W2', one - n6), ('main', np.column_stack(
            (b, v['W3'], v['W4'], n6, v['W2'], v['W1'], one, b - v['W3']))))):
        bad.append(who + 'W1, W2, W4 or main are not the differences of the totals in F_statistics')


def totals(f):
    """Seven rows of the table worked out from the F journal, mm."""
    best = lambda v: max(0., float(v.max())) if len(v) else 0.
    m = [r['order_rows'] for r, _ in f]
    drop, swap = [x[1:1 + k, 3] for (_, x), k in zip(f, m)], [x[1 + k:, 3] for (_, x), k in zip(f, m)]
    cv = np.array([np.nan if r['cv_mm'] is None else r['cv_mm'] for r, _ in f], dtype=float)
    e = np.array([x[0, 0] for _, x in f])
    out = dict(E=e, H=[best(b) for b in swap], Hdel=[best(a) if len(b) else 0. for a, b in zip(drop, swap)], Hdelall=[best(a) for a in drop],
               W=[best(-b) for b in swap], CV=cv, model_minus_CV=e - cv)
    return {k: (int(np.isfinite(x).sum()), float(np.nanmean(x)) if np.isfinite(x).any() else None) for k, x in out.items()}


def statistics(h, v, p, f, n, bad, held):
    """p: header and arrays of F_product, or None."""
    who, seed, t = 'F_statistics: ', h['seed'], h['table']
    absent, small = fields31.missing(dict(gates={str(seed): t}, beside_the_tables=dict(passers=[])), check_statistics31.NAMES)
    bad += [who + str(x[1]) for x in absent if x[0] == seed]
    held += [who + str(x[1]) for x in small if x[0] == seed]
    bad += [who + '%s is not a registered name' % k for k in t or {} if k not in check_statistics31.NAMES + fields31.KEYS]
    for k, (size, mean) in totals(f).items():
        if t and (t[k]['n'] != size or size > 4 and abs(t[k]['mean'] - mean) > 1e-9):
            bad.append(who + k + ' is not that of the F journal')
    if p is not None and h['gate'] != p[0]['gate']:
        bad.append(who + 'another gate than F_product')
    if p is not None and t and abs(t['E']['mean'] - math.fsum(p[1]['errors']) / n) > 1e-9:
        bad.append(who + 'E is not the mean error')
    if not h['gate']['pass']:
        return
    if set(h['choices']) != CHOSEN or any([r['outer_fold'] for r in x] != list(range(5)) or not all(r['chosen'] for r in x) for x in h['choices'].values()):
        bad.append(who + 'choices')
    if p is not None:
        at = selected(v, f)
        native = p[0]['native27']
        if abs(math.fsum(x[k, 3] for (_, x), k in zip(f, at)) / n - (native['S0_ADE30_mm'] - native['S_native_ADE30_mm'])) > 1e-9:
            bad.append(who + 'S_choice does not give the native S total')


selected = lambda v, f: [0 if c < 0 else 1 + r['order_rows'] + int(c) for (r, _), c in zip(f, v['S_choice'])]


# ------------------------------------------------------------------------------------------------ the two verdicts
class Seed:
    """The records of one seed. got holds those that can be read and have the right structure."""

    def __init__(self, folders):
        self.folders, self.got, self.held = folders, {}, []
        self.F = latest(folders, 'F')
        self.bad = []
        self.head, self.rows = journal(self.F, self.bad, 'F')
        self.n, self.seed, self.pin = len(self.rows), self.head['seed'], sha(self.F)
        self.ids = [r['sid'] for r, _ in self.rows]

    def open(self, arm, source, allowed, top, bad):
        """allowed: its arrays, one value per window and more only where main, second and locked have columns."""
        blob = latest(self.folders, arm)
        if blob is None:
            bad.append(arm + ': absent')
            return
        try:
            h, v = record(blob)
            wrong = []
            if (h['version'], h['seed'], h['index']) != (1, self.seed, self.head['index']) or not re.fullmatch(arm + r'(_\d+)?', h['arm']) \
                    or h['source'] != source or h.get('formal', self.pin) != self.pin:
                wrong.append(arm + ': of another seed, journal or index')
            if set(h) != top:
                wrong.append(arm + ': names at the top')
            if sorted(v) != sorted(allowed) or any(len(x) != self.n or not np.isfinite(x).all() for x in v.values()):
                wrong.append(arm + ': arrays')
            wrong += unknown(arm, h)
            d = h.get('document')
            if d and d['status'] == 'complete' and d.get('failure') is not None:
                wrong.append(arm + ': complete and failed')
            if d and d['status'] != 'complete' and d != P3.not_run(self.seed, 'usability_gate'):
                wrong.append('%s: %s' % (arm, d['failure']['category']))
        except Exception as e:
            wrong = ['%s: not readable, %s' % (arm, type(e).__name__)]
        bad += wrong
        if not wrong:
            self.got[arm] = h, v

    def ask(self, bad, arm, check, *args):
        """One check on a record that could be opened. A fault names the record and leaves the others."""
        if arm in self.got:
            try:
                check(*args)
            except Exception as e:
                bad.append('%s: %s' % (arm, type(e).__name__))

    def formal(self):
        bad, held, n = self.bad, self.held, self.n
        first = latest(self.folders, 'F_product') or latest(self.folders, 'F_statistics')
        passed = self.passed = bool(first and json.loads(first.partition(b'\n')[0])['gate']['pass'])
        for arm in ('F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint'):
            self.open(arm, self.pin, ARRAYS.get(arm, []) if passed else ['errors'] if arm == 'F_product' else [],
                      PLAIN | (MORE[arm][not passed] if arm in MORE else {'formal', 'document'}), bad)
        p, s = self.got.get('F_product'), self.got.get('F_statistics')
        doc = lambda arm: self.got[arm][0]['document']
        self.ask(bad, 'F_product', lambda: product(*p, s, self.rows, n, bad, held))
        self.ask(bad, 'F_statistics', lambda: statistics(*s, p, self.rows, n, bad, held))
        self.ask(bad, 'F_profile', lambda: profile('F', doc('F_profile'), n, self.seed, bad, held))
        self.ask(bad, 'F_endpoint', lambda: endpoint(doc('F_endpoint'), self.ids, self.seed, passed, p and p[0].get('native27'), bad, held))
        if passed:
            if 'F_projection' in self.got and doc('F_projection')['status'] != 'complete':
                bad.append('F_projection: not run, although the gate was passed')
            else:
                self.ask(bad, 'F_projection', lambda: projection(doc('F_projection'), self.ids, self.rows, self.seed, bad, held))
        elif 'F_projection' in self.got and doc('F_projection')['status'] == 'complete':
            bad.append('F_projection: values of a seed whose gate failed')
        return bad

    def certificate(self):
        """(state, reasons). state: accepted, refused, not due, or not there."""
        bad, there = [], [arm for arm in ('C_product', 'C_profile') if latest(self.folders, arm) is not None]
        blob = latest(self.folders, 'C')
        if not self.passed:
            return ('refused', ['C: records of a seed whose gate failed']) if there or blob is not None else ('not due', [])
        if blob is None:
            return ('refused', ['C: absent, but ' + ' and '.join(there) + ' there']) if there else ('not there', ['no journal: not offered'])
        try:
            head, c = journal(blob, bad, 'C')
        except Exception as e:
            head, c = {}, []
            bad.append('C: not readable, ' + type(e).__name__)
        if not there and (bad or len(c) != self.n):
            return 'not there', ['its journal ends after %d of %d windows' % (len(c), self.n)]
        if not there:
            return 'refused', ['C: every window is there, and nothing beside it. Look at receipts and unfinished(): without a receipt of C its '
                               'stream failed at the end and C is not there, F stands; with one, finish() can still write the two records']
        for arm in ('C_product', 'C_profile'):
            self.open(arm, sha(blob), ARRAYS.get(arm, []), PLAIN | (MORE[arm][0] if arm in MORE else {'formal', 'document'}), bad)

        def beside():
            at = selected(self.got['F_statistics'][1], self.rows)
            if head['seed'] != self.seed or head['formal'] != self.pin or [r['sid'] for r, _ in c] != [r['sid'] for r, _ in self.rows] \
                    or [r['selected'] for r, _ in c] != at:
                bad.append('C: seed, F journal, windows or chosen inputs differ from F')

        def locked():
            v = self.got['C_product'][1]
            if not np.array_equal(v['locked'], [r['fixed'] for r, _ in c]) or not np.allclose(v['locked'][:, 3], [x[0, 0] for _, x in c], rtol=0, atol=1e-6):
                bad.append('C_product: locked is not what the C journal holds')
            if not np.allclose(v['transfer'], v['locked'][:, 3] - v['locked'][:, 4], rtol=0, atol=1e-6):
                bad.append('C_product: transfer is not S0 minus the C-train choice')
        if 'F_statistics' in self.got:
            self.ask(bad, 'F_statistics', beside)
        self.ask(bad, 'C_product', locked)
        self.ask(bad, 'C_profile', lambda: profile('C', self.got['C_profile'][0]['document'], self.n, self.seed, bad, self.held))
        if 'F_profile' in self.got:
            self.ask(bad, 'C_profile', lambda: difference(self.got['C_profile'][0]['document'], self.got['F_profile'][0]['document'], self.n, bad, self.held))
        return 'refused' if bad else 'accepted', bad


def verdict(*folders):
    """(exit code, reasons of F, state of C, its reasons, what is held back, first line)."""
    try:
        s = Seed(folders)
        f = s.formal()
        state, c = s.certificate()
    except Exception as e:
        return 1, ['not readable: ' + type(e).__name__], 'not judged', [], [], 'no seed could be read'
    line = 'seed %d, %d windows, gate %s' % (s.seed, s.n, 'passed' if s.passed else 'failed')
    return 1 if f or state == 'refused' else 3 if state == 'not there' else 0, f, state, c, s.held, line


if __name__ == '__main__':
    code, f, state, c, held, line = verdict(*sys.argv[1:])
    print('\n'.join([line] + ['REFUSED ' + x for x in f] + ['C: ' + x for x in c] + ['HELD ' + x for x in held]
                    + ['F %s, C %s' % ('REFUSED' if f else 'ACCEPTED', state)]))
    sys.exit(code)
