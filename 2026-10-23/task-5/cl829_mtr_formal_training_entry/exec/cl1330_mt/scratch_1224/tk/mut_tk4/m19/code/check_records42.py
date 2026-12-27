"""Acceptance of one seed's sealed records. Supersedes check_records40.py (kept); new: F_decision, F_gain, F_pick. Run it while the seed's process still
lives, before it is ended. It prints names, counts and digits of the gate, never a value.
F and C are judged apart: whatever happened to C, every F record is checked and F has its own verdict.
  F, C          journal version 2: exactly the six permitted columns per action and two per order row, nothing over;
                gains equal S0 minus the action; C names the input S chose, the same as F_statistics; the header has the fixed
                words and four digests, a row only names of agents, the counts that follow from them and one number (CV); the rows
                of C are those of F, apart from the input S chose and the fixed columns
  every record  of this seed, of these F and C bytes and this index; the last one written under its name counts; the arrays
                listed here, all finite; every other entry at a place, of a kind and length that SHAPES42.txt knows, so
                there is no room for a number per window or action. A place that is refused only because no made-up run ever
                showed it is for a person to judge; the file stays as it is
  tied by value to other bytes of the seed, not only by the digest in the header:
    F_product     errors = S0 ADE of the F journal; W1, W2, W4 and main = differences of F_statistics' totals; second = main
                  within its own tolerance; native S0 ADE = mean error; six item 12a cells
    F_statistics  same gate as F_product, and the one the registered rule gives on its own row model_minus_CV; every name of the
                  whole table; mean of E = mean error; five folds per arm; the inputs S chose give the native S total
                  windows and mean of E, H, Hdel, Hdelall, W, CV and model_minus_CV = those worked out from the F journal
    F_acted       a flag of 0 or 1 per arm and window; the S flags = the inputs S chose, their counts = those the reader took; the S_donor
                  flags = where Sdonor_choice holds an index, which is no larger than the longest menu allows;
                  an arm that did not act has the gain of C-eval bit for bit; M1 acts where N6 does; C(F0) wherever there is an input to
                  replace, no arm elsewhere; no action where the threshold of the fold is infinite; N6-1se and N6 are nested as their
                  thresholds are; windows without an input to replace = those of the F journal; on C, S and N6 differ from
                  C-eval only where they acted. An arm other than S and S_donor said to have acted where its gain is that of C-eval bit for
                  bit cannot be refused, since an act may change nothing: the number of such windows is told in a HELD line
    F_decision    not asked for: if it is absent a HELD line says so. If it is there: windows and folds are those of the F journal; N6 acted exactly
                  where the size of the projection is above the threshold of its fold, N6-1se above its own; thresholds and choices are those
                  of F_statistics; a projection stands also where N6 did not act, so no gain can take its place, and is no longer than the
                  residual allows; where N6 and S chose one fit their lengths are equal, and N1, N2 and CG acted by that length
    F_gain, F_pick  not asked for either, and no registered table reads them: what is absent, wrong or cannot be read stands in a HELD line, 'NOT TO BE USED'
                  where it is wrong or cannot be read, and refuses nothing. F_gain: one number per replacement of the F journal; where S acted, the one at the place S
                  chose is W1 within the tolerance of the two fits; no error behind C-eval is below 0 or further from that of the journal than the largest shift the
                  header tells. F_pick: whole numbers, each a place in the menu of its window or -1; as many draws in all as in F_projection; the header says that
                  the mean gain of item 12a came out again in every window with a donor. Where the gate is not known nothing is said about the two
    F_projection  intervals = the registered function on the stored replicates; L, K and p lie where their replicates do; L, K and
                  p of every version = their own counts; losses, actions, deletions and the windows behind them = those of the F
                  journal; switch and stay add up to the primary version, no more hits than losses or actions; a value is held
                  back exactly where the rule asks for it; what is not computed is absent, never a number
    F_profile, C_profile   every cell; the windows add up; C has F's constant velocity and C minus F is the difference
    F_endpoint    the replicates belong to the cells; E_FDE = S0 FDE of the native totals
  F_projection and F_endpoint name the ordered window list of the F journal
    C_product     locked = the five choices in the C journal; transfer = S0 minus the C-train choice
Tied to the seed by the header alone, not by value: of the seven rows of the statistics table above everything but windows and mean
(the limits of model_minus_CV go through the gate), the other rows, the other arms, the choices, W3, eps and the native S FDE of
F_product, item 12a, the executed share, item 12b, H_FDE, Hdel_FDE, W4_FDE and W2_FDE of F_endpoint and the standard error of E_FDE;
which input S_donor chose where it acted; the values of F_gain but the one at the place S chose where it acted (the others only within the largest shift its header tells), and that shift; which places F_pick names, for which windows
donors were drawn, and the windows in which its mean came out again; of the projection the donor, companion and raw-ID tables, B, D and zero counts, the hits, the split into switch and stay, the gain
side, the contributing windows, the largest violation of a bound, the two TV columns with their intervals; and which draw a replicate
row belongs to. The counts in the header of F_acted are made from its flags, so they do not check the flags; an act whose gain is
exactly zero told as an abstention is seen for S and S_donor, and for N6 or M1 alone, but not for another arm.
Usage: check_records42.py <folder with the records of one seed> [<folder of what finish() added> ...]
The folder that holds fit29 must be on PYTHONPATH.
Exit 0: F accepted, and C accepted or not due (gate failed). 1: something refused, each reason named. 3: F accepted, C is
not there (not offered, or its stream failed). HELD lines name what the registered small-cell rules keep back, files in the folder that
are no records and were not looked at, and what there is to say about F_decision when it is absent and about F_gain and F_pick: 0 and 3 do not speak for these."""
import hashlib
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

import check_statistics31
import endpoint40 as P4
import fields31
from fit29 import features, items18_k31
import profile39 as P2
import projection39 as P3

HERE = Path(__file__).resolve().parent
COLUMNS = ['ADE', 'weighted64', 'min6', 'gain_ADE', 'gain_weighted64', 'gain_min6']
HEAD = {'version', 'seed', 'arm', 'source', 'order', 'index', 'formal', 'menu', 'unit', 'dtype', 'columns', 'order_columns',
        'order_slots', 'fixed_columns'}
ROW = {'sid', 'ix', 'slots', 'outs', 'rows', 'order_rows', 'cv_mm', 'selected', 'fixed'}
INF = float('inf')
ARMS = ('C', 'CG', 'S', 'Sdonor', 'N1', 'N2', 'N3', 'N4', 'N5', 'N6')
CHOSEN = {a + '|F0' for a in ARMS} | {'N6-1se'}
RATIOS = {a + '|' + b for a in ('swap', 'native') for b in ('donor', 'sign', 'rot')}
ARRAYS = dict(F_product=['errors', 'W1', 'W2', 'W3', 'W4', 'main', 'second'], C_product=['locked', 'transfer'],
              F_statistics=['baseline'] + [a + '|F0' for a in ARMS] + ['N6-1se', 'M1', 'M2', 'S_choice', 'Sdonor_choice'],
              F_acted=[a + '|F0' for a in ARMS] + ['N6-1se', 'M1', 'M2', 'replaceable'],
              F_decision=['projection', 'residual_N6_mm', 'residual_S_mm', 'replaceable', 'axis', 'fold'],
              F_gain=['replacements', 'gain'], F_pick=['draws', 'pick'])
ALL = ('F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint', 'C_product', 'C_profile')
FIVE = list(P4.NATIVE + P4.PAIRS)
PLAIN = {'version', 'seed', 'arm', 'arrays', 'source', 'index'}
MORE = dict(F_product=({'gate', 'eps', 'native27', 'executed', 'item_12a'}, {'gate'}),
            F_statistics=({'gate', 'table', 'choices', 'unit', 'arms'}, {'gate', 'table'}),
            F_acted=({'gate', 'order_sha256', 'counts', 'arms'}, {'gate'}), F_decision=({'gate', 'order_sha256', 'counts', 'chosen', 'unit'}, {'gate'}), F_gain=({'gate', 'order_sha256', 'counts', 'meaning', 'largest_shift_mm'}, {'gate'}),
            F_pick=({'gate', 'order_sha256', 'counts', 'meaning', 'item_12a'}, {'gate'}), C_product=({'formal'}, None))
KEYS = tuple((HERE / 'KEYS33.txt').read_text('utf-8').split('\n')[:-1])
SHAPES = set((HERE / 'SHAPES42.txt').read_text('utf-8').split('\n')[:-1]) if (HERE / 'SHAPES42.txt').exists() else set()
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
    """The last record written under this name over the folders of one seed, as staged_r11.kept() counts. None: no file."""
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
    return (type(r['slots']) is type(r['outs']) is list and all(isinstance(x, str) for x in [r['sid'], *there, *r['outs']]) and type(r['ix']) is int and len(r['slots']) == 32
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
    """Paths that a marker in the seed's own list holds back -> the number of windows it states."""
    out = {}
    for mark, units in x['suppressed'].items():
        if not mark.startswith('intervals/'):
            cell, fields = P3.PJ.marked_cell(x['point'], x['companion'], mark)
            head = 'point/' if mark.startswith('point') else 'companion/'
            root = x['point'] if mark.startswith('point') else x['companion']
            out.update({head + p: units for p, v in leaves(root) for f in fields if parent(root, p) is cell and p.split('/')[-1] == f})
    return out


def due_markers(d):
    """Where publish_point, publish_companion and publish_intervals must hold back, from the numbers of windows the record states."""
    n, c = d['support'], d['companion']
    tv = min(n['donor_gain'], n['donor_loss'])
    out = {'point/%s/%s' % (a, b): n['%s_%s' % (a, b)] for a in ('primary', 'switch', 'stay', 'top1') for b in ('L', 'Kp')}
    out |= {'point/donor/%s/%s' % (a, b): u for a in ('own', 'donor') for b, u in (('gain', n['donor_gain']), ('loss', n['donor_loss']), ('TV', tv))}
    out |= {'point/band_D_mm': n['band'], 'point/B_mm': n['primary_Kp'], 'point/zero_counts': n['primary_Kp'], 'point/gain_side': n['gain'],
            'point/max_bound_violation_mm': n['deletion']}
    out |= {'intervals/' + k: u for k, u in zip(METRICS, (n['primary_L'], n['primary_Kp'], n['primary_Kp'], tv, tv))}
    for m in P3.METHODS:
        for g in P3.GROUPS:
            at, t = 'companion/%s/%s' % (m, g), c[m][g]
            out |= {at: t['top_windows'], at + '/pearson': t['pearson']['n'], at + '/spearman': t['spearman']['n']}
            for a, x in n['companion'][m][g].items():
                for b, u in x.items():
                    k = '%s/sign/%s/%s' % (at, a, b)
                    out |= {k + w: u['windows'] for w in ('', '/action', '/window')} | {k + w + '/donor': u['donor_windows'] for w in ('/action', '/window')}
    return {k: u for k, u in out.items() if u <= 4}


def window_list(who, d, ids, bad):
    if d['order_sha256'] != P3.C.ids_digest(ids):
        bad.append(who + 'another window list than the F journal')


def counted(f):
    """Losses and actions over 1 mm, minADE then Top-1, and the number of deletions: from the F journal."""
    x = np.concatenate([x[1:1 + r['order_rows']] for r, x in f])
    return [int(v) for k in (5, 3) for v in ((x[:, k] < -1).sum(), (abs(x[:, k]) > 1).sum())] + [len(x)]


def behind(f):
    """The windows behind the same numbers."""
    d = [x[1:1 + r['order_rows']] for r, x in f]
    return dict({'%s_%s' % (a, b): sum(bool(t(x[:, k]).any()) for x in d) for a, k in (('primary', 5), ('top1', 3))
                 for b, t in (('L', lambda v: v < -1), ('Kp', lambda v: abs(v) > 1))}, deletion=sum(len(x) > 0 for x in d))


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
    kept_back = lambda v, units: all(x is None or units == 0 and x == 0 for x in (v if isinstance(v, list) else [v]))
    lone = lambda k: re.fullmatch('companion/[^/]+/[^/]+/pooled', k) and not any(parent(part, k)[q]['n'] for q in ('pearson', 'spearman'))
    if d['suppressed'] != due_markers(d):
        bad.append(who + 'what is held back is not what the small-cell rule holds back')
    if {k: d['support'][k] for k in behind(f)} != behind(f):
        bad.append(who + 'the windows behind the losses, actions or deletions are not those of the F journal')
    for k, v in have.items():
        if k.split('/')[-1] in ('magnitude_motion', 'sign_motion'):
            bad += [] if v is None else [who + k + ' has a value']
        elif k.startswith('intervals/'):
            continue
        elif blank(v) and (k in hidden or lone(k)):                      # lone: equal values, no window has a correlation of its own
            held.append(who + k)
        elif k in hidden and not kept_back(v, hidden[k]):
            bad.append(who + k + ' has a value beside its marker')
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
            elif k in 'LKp' and not v.get('na') and v['interval'] and abs(r[:, j].mean() - p['primary'][k]) > r[:, j].std() + 1e-12:
                bad.append(who + k + ' and its replicates do not belong together')
    small = lambda have, want: have == want or have is None                 # None: held back where the rule asks for it, see above
    a, b, last = p['primary'], p['variants']['top1'], d['raw_id']['deletions']
    if not all(map(small, (a['losses'], a['actions'], b['losses'], b['actions'], last), counted(f))):
        bad.append(who + 'losses, actions or deletions are not those of the F journal')
    if p['windows'] != n:
        bad.append(who + '%s windows instead of %d' % (p['windows'], n))
    q = d['donor_sequence']
    if not (q['equal'] is True and q['item12_sha256'] == q['hook_sha256'] and len(q['hook_sha256']) == 64
            and q['draws'] == 20 * (n - p['empty_pool_windows'])):
        bad.append(who + 'donors of item 12a')
    if d['seed'] != seed or d['site_index'] != 7 or d['bindings'] != P3.bindings() or d['absent'] != P3.ABSENT \
            or d['bootstrap_order_sha256'] != P3.C.ids_digest(sorted(ids, key=P3.C.utf8_key)):
        bad.append(who + 'seed, site, program, order of the draws, or what is not computed')
    for at, c in [('primary', p['primary']), *p['variants'].items()]:
        for a, m in (('L', 'loss_hits'), ('K', 'certified'), ('p', 'agreement_hits')):
            k = c['losses' if a == 'L' else 'actions']
            if None not in (c[a], c[m], k) and k and not math.isclose(c[a], c[m] / k, rel_tol=1e-12):
                bad.append(who + '%s of %s is not its own ratio' % (a, at))
    a, b, c = p['variants']['switch'], p['variants']['stay'], p['primary']
    for k in ('losses', 'actions', 'loss_hits', 'certified', 'agreement_hits'):
        if None not in (a[k], b[k], c[k]) and a[k] + b[k] != c[k]:
            bad.append(who + 'switch and stay do not add up to the primary version: ' + k)
    for at, c in [('primary', c), *p['variants'].items()]:
        if any(None not in (c[x], c[y]) and c[x] > c[y] for x, y in (('loss_hits', 'losses'), ('certified', 'actions'), ('agreement_hits', 'actions'))):
            bad.append(who + 'more hits than losses or actions in ' + at)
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
    if t and t['model_minus_CV']['n'] > 4 and h['gate'] != fields31.gate(items18_k31.usability_gate(t)):
        bad.append(who + 'the gate is not the one its own row model_minus_CV gives')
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


def acted(h, v, s, p, ids, f, bad, held):
    """The decisions against everything else the seed has sealed. s, p: F_statistics and F_product, or None."""
    who = 'F_acted: '
    if any(x is not None and x[0]['gate'] != h['gate'] for x in (s, p)):
        bad.append(who + 'another gate than F_product or F_statistics')
    if not h['gate']['pass']:
        return
    window_list(who, h, ids, bad)
    if not all(np.isin(x, (0, 1)).all() for x in v.values()):
        bad.append(who + 'a flag that is neither 0 nor 1')
        return
    on = {k: x == 1 for k, x in v.items()}
    can = on.pop('replaceable')
    if not np.array_equal(can, [r['rows'] > 1 + r['order_rows'] for r, _ in f]):
        bad.append(who + 'windows with an input to replace are not those of the F journal')
    if set(h['counts']) != set(on):
        bad.append(who + 'counts of every arm')
        return
    for k, x in on.items():
        if h['counts'][k] != dict(acted=int(x.sum()), abstained=int((can & ~x).sum()), not_replaceable=int((~can).sum())):
            bad.append(who + k + ': its counts are not those of its flags')
        if (x & ~can).any():
            bad.append(who + k + ' acts without an input to replace')
    if not np.array_equal(on['C|F0'], can) or not np.array_equal(on['M1'], on['N6|F0']):
        bad.append(who + 'C(F0) must act wherever it can, and M1 where N6 does')
    if p is not None:
        c = p[0]['native27']
        if h['counts']['S|F0'] != dict(acted=c['acted'], abstained=c['abstain_nonempty'], not_replaceable=c['empty_swap']):
            bad.append(who + 'S|F0: its counts are not those of the native totals')
    if s is None:
        return
    t, fold = s[1], np.array([features.scenario_fold(x) for x in ids])
    if not np.array_equal(on['S|F0'], t['S_choice'] >= 0):
        bad.append(who + 'S|F0 and the inputs S chose are not the same decisions')
    j, most = t['Sdonor_choice'], max(r['rows'] - 1 - r['order_rows'] for r, _ in f)     # it counts the replacements of the donor window, which no record names
    if not np.array_equal(on['Sdonor|F0'], j >= 0) or not np.isin(j, np.arange(-1, most)).all():
        bad.append(who + 'Sdonor|F0 and Sdonor_choice are not the same decisions')
    bad += [who + k + ' has a gain of its own in a window where it is said not to have acted' for k, x in on.items() if (t[k] != t['baseline'])[~x].any()]
    tau = {k: {r['outer_fold']: fields31.back(r['chosen'])['tau'] for r in x} for k, x in s[0]['choices'].items() if k != 'C|F0'}
    bad += [who + '%s acts in fold %d, whose threshold is infinite' % (k, a) for k, x in tau.items() for a, y in x.items() if y == INF and on[k][fold == a].any()]
    for k, x in on.items():
        same = int((x & (t[k] == t['baseline'])).sum())
        if same and k not in ('C|F0', 'S|F0', 'Sdonor|F0'):                   # these three are tied window by window above
            held.append(who + '%s is said to have acted in %d windows where its gain is that of C-eval bit for bit: acts that changed nothing, or abstentions told as acts' % (k, same))
    one, six = on['N6-1se'], on['N6|F0']
    for a in range(5):
        x, y, at = tau['N6-1se'][a], tau['N6|F0'][a], fold == a
        if x >= y and (one & ~six)[at].any() or x <= y and (six & ~one)[at].any():
            bad.append(who + 'N6-1se and N6 in fold %d do not follow their thresholds' % a)
    if (one & ~six).any():
        held.append(who + 'N6-1se acts in %d windows where N6 does not: its loss on C cannot be put together there' % (one & ~six).sum())


def decision(h, v, s, flags, p, ids, f, bad):
    """The quantities N6 and S decided by, against the decisions and thresholds the seed has sealed elsewhere. s, flags, p: F_statistics, F_acted
    and F_product, or None. A projection worked out from the gains is 0 wherever N6 did not act, or breaks the rule below in some window."""
    who = 'F_decision: '
    if any(x is not None and x[0]['gate'] != h['gate'] for x in (s, flags, p)):
        bad.append(who + 'another gate than the other records')
    if not h['gate']['pass']:
        return
    window_list(who, h, ids, bad)
    x, fold = v['projection'], np.array([features.scenario_fold(k) for k in ids])
    if not all(np.isin(v[k], (0, 1)).all() for k in ('replaceable', 'axis')) or not np.array_equal(v['fold'], fold):
        bad.append(who + 'a flag that is neither 0 nor 1, or another fold')
        return
    can, axis = v['replaceable'] == 1, v['axis'] == 1
    if not np.array_equal(can, [r['rows'] > 1 + r['order_rows'] for r, _ in f]) or (axis & ~can).any():
        bad.append(who + 'windows with an input to replace are not those of the F journal')
    if any((v[k][~can] != 0).any() for k in ('projection', 'residual_N6_mm', 'residual_S_mm')) or (x[~axis] != 0).any():
        bad.append(who + 'a quantity where there is none')
    if any((v[k][can] <= 0).any() for k in ('residual_N6_mm', 'residual_S_mm')):
        bad.append(who + 'a predicted residual without a length')
    if (abs(x) > .9 * v['residual_N6_mm']).any():        # an axis of mean length 1 over thirty frames is at most 30 long in one of them
        bad.append(who + 'a projection longer than its residual allows: another unit, or another quantity')
    zero = int((axis & (x == 0)).sum())
    if zero or h['counts'] != dict(replaceable=int(can.sum()), without_axis=int((can & ~axis).sum()), projection_zero=zero, not_scored_by_N6=int((can & (x == 0)).sum())):
        bad.append(who + 'projections of exactly 0, or counts that are not those of the arrays: N6 scored other windows')
    tau = np.array([fields31.back(r)['tau'] for r in h['chosen']['N6']])
    on = axis & (x != 0) & (abs(x) > tau[fold])
    if flags is not None and not np.array_equal(on, flags[1]['N6|F0'] == 1):
        bad.append(who + 'N6 did not act where its projection is above the threshold of the fold, and only there')
    if s is not None:
        for arm in ('N6', 'S'):
            there = [dict(r['chosen'], outer_fold=r['outer_fold']) for r in s[0]['choices'][arm + '|F0']]
            if [r['outer_fold'] for r in h['chosen'][arm]] != list(range(5)) or any(r != {k: q[k] for k in r} for r, q in zip(h['chosen'][arm], there)):
                bad.append(who + 'the choices of ' + arm + ' are not those of F_statistics')
    if s is None or flags is None:
        return
    chosen = {k: [fields31.back(r['chosen']) for r in x] for k, x in s[0]['choices'].items()}
    t = np.array([c['tau'] for c in chosen['N6-1se']])
    if not np.array_equal(axis & (x != 0) & (abs(x) > t[fold]), flags[1]['N6-1se'] == 1):
        bad.append(who + 'N6-1se did not act where the projection is above its own threshold, and only there')
    for a in range(5):                                   # one fit has one length, and N1, N2 and CG decide by it
        at, long = can & (fold == a), {chosen['N6|F0'][a]['alpha']: v['residual_N6_mm']}
        if chosen['S|F0'][a]['alpha'] in long and not np.array_equal(v['residual_S_mm'][at], v['residual_N6_mm'][at]):
            bad.append(who + 'one fit and two lengths in fold %d' % a)
        long[chosen['S|F0'][a]['alpha']] = v['residual_S_mm']
        for k in ('N1|F0', 'N2|F0', 'CG|F0'):
            if chosen[k][a]['alpha'] in long:
                d = chosen[k][a].get('lam', 1.) * long[chosen[k][a]['alpha']] - chosen[k][a]['tau']
                clear = at & (abs(d) > 1e-6)             # lambda before or after the mean: the last digits
                if not np.array_equal(flags[1][k][clear] == 1, d[clear] > 0):
                    bad.append(who + '%s did not act in fold %d where the length of its fit is above its threshold, and only there' % (k, a))


def beside(who, h, got, ids, bad):
    """Gate and windows of a record that stands beside the registered ones. False: there is nothing more to look at."""
    if any(x is not None and x[0]['gate'] != h['gate'] for x in map(got.get, ('F_product', 'F_statistics', 'F_acted'))):
        bad.append(who + 'another gate than the other records')
    if h['gate']['pass']:
        window_list(who, h, ids, bad)
    return h['gate']['pass']


def every_gain(h, v, got, ids, f, bad, held):
    who = 'F_gain: '
    if not beside(who, h, got, ids, bad):
        return
    size = np.array([r['rows'] - 1 - r['order_rows'] for r, _ in f])
    if not np.array_equal(v['replacements'], size) or h['counts'] != dict(replaceable=int((size > 0).sum()), replacements=int(size.sum())):
        bad.append(who + 'the numbers of replacements are not those of the F journal')
        return
    p, s = got.get('F_product'), got.get('F_statistics')
    if p is None or s is None:
        held.append(who + 'its values are compared with nothing, F_product or F_statistics is not there or was refused')
        return
    eps, first, j = p[0]['eps'], np.cumsum(size) - size, s[1]['S_choice']
    at = np.flatnonzero(j >= 0)
    if not len(at):
        held.append(who + 'no value could be compared with W1')
    off = abs(v['gain'][first[at] + j[at].astype(int)] - p[1]['W1'][at]) > eps
    if off.any():
        bad.append(who + 'its gain at the place S chose is not W1')
    left = np.repeat(p[1]['errors'] - s[1]['baseline'], size) - v['gain']                      # the error of each replacement behind C-eval, mm
    own = np.concatenate([x[1 + r['order_rows']:, 0] for r, x in f])
    if (left < -eps).any() or (abs(left - own) > h['largest_shift_mm'] + eps).any():
        bad.append(who + 'an error behind C-eval below 0, or further from that of the F journal than the shift can move it')


def every_pick(h, v, got, ids, f, bad, held):
    who = 'F_pick: '
    if not beside(who, h, got, ids, bad):
        return
    size, x, d = np.array([r['rows'] - 1 - r['order_rows'] for r, _ in f]), v['pick'], v['draws']
    if x.shape != (len(f), 20) or not np.isin(d, (0, 20)).all():
        bad.append(who + 'twenty draws per window, or none')
        return
    if (x != np.floor(x)).any() or (x < -1).any() or (x >= size[:, None]).any() or (x[d == 0] != -1).any():
        bad.append(who + 'a place that the menu of its window does not have')
    drawn = int((d > 0).sum())
    if h['counts'] != dict(replaceable=int((size > 0).sum()), empty_pool=len(f) - drawn) or h['item_12a'] != dict(windows=drawn, same_mean=drawn):
        bad.append(who + 'counts, or windows in which the mean of item 12a did not come out again')
    q = got.get('F_projection')
    if q is None or q[0]['document']['status'] != 'complete':
        held.append(who + 'its number of draws is compared with nothing, F_projection is not there or was refused')
    elif q[0]['document']['donor_sequence']['draws'] != d.sum():
        bad.append(who + 'other draws than item 12a')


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
        self.passed = None                                                   # from the first record that says it and can be read
        for arm in ('F_product', 'F_statistics', 'F_acted'):
            try:
                self.passed = bool(json.loads(latest(folders, arm).partition(b'\n')[0])['gate']['pass'])
                break
            except Exception:
                pass
        other = sorted({p.name for x in folders for p in Path(x).iterdir() if p.is_file() and not re.fullmatch(r'(F|C|F_decision|F_gain|F_pick|%s)(_\d+)?' % '|'.join(ALL), p.name)})
        if other:
            self.held.append('%d files in the folder that are no records, not looked at: %s' % (len(other), ', '.join(other[:5])))

    def open(self, arm, source, allowed, top, bad):
        """allowed: its arrays, one value per window and more only where main, second, locked and pick have columns; gain has one per replacement."""
        size = {'gain': sum(r['rows'] - 1 - r['order_rows'] for r, _ in self.rows)} if arm == 'F_gain' else {}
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
            if sorted(v) != sorted(allowed) or any(len(x) != size.get(k, self.n) or not np.isfinite(x).all() for k, x in v.items()):
                wrong.append(arm + ': arrays, ' + ', '.join(sorted(set(v) ^ set(allowed) | {k for k, x in v.items() if len(x) != size.get(k, self.n) or not np.isfinite(x).all()})))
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
        passed = self.passed
        if passed is None:
            bad.append('gate not known: no record that states it can be read, so the others are not judged')
            bad += [arm + ': absent' for arm in ALL[:6] if latest(self.folders, arm) is None]
            return bad
        for arm in ALL[:6]:
            self.open(arm, self.pin, ARRAYS.get(arm, []) if passed else ['errors'] if arm == 'F_product' else [],
                      PLAIN | (MORE[arm][not passed] if arm in MORE else {'formal', 'document'}), bad)
        p, s = self.got.get('F_product'), self.got.get('F_statistics')
        doc = lambda arm: self.got[arm][0]['document']
        self.ask(bad, 'F_product', lambda: product(*p, s, self.rows, n, bad, held))
        self.ask(bad, 'F_statistics', lambda: statistics(*s, p, self.rows, n, bad, held))
        self.ask(bad, 'F_acted', lambda: acted(*self.got['F_acted'], s, p, self.ids, self.rows, bad, held))
        if latest(self.folders, 'F_decision') is None:   # asked for by nobody but a later table: named, no reason to refuse
            held.append('F_decision: absent, the three quantities per window were not kept')
        else:
            self.open('F_decision', self.pin, ARRAYS['F_decision'] if passed else [], PLAIN | MORE['F_decision'][not passed], bad)
            self.ask(bad, 'F_decision', lambda: decision(*self.got['F_decision'], s, self.got.get('F_acted'), p, self.ids, self.rows, bad))
        for arm, check in (('F_gain', every_gain), ('F_pick', every_pick)):              # beside everything: they refuse nothing
            own = []
            try:
                if latest(self.folders, arm) is None:
                    held.append(arm + ': absent, not in these folders')
                    continue
                self.open(arm, self.pin, ARRAYS[arm] if passed else [], PLAIN | MORE[arm][not passed], own)
                self.ask(own, arm, lambda: check(*self.got[arm], self.got, self.ids, self.rows, own, held))
            except Exception as e:                       # the disk does not give this one file back
                own.append('%s: not readable, %s' % (arm, type(e).__name__))
            held += ['NOT TO BE USED, ' + x for x in own]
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
        if self.passed is None:
            return 'not judged', ['the gate is not known']
        if not self.passed:
            return ('refused', ['C: records of a seed whose gate failed']) if there or blob is not None else ('not due', [])
        if blob is None:
            return ('refused', ['C: absent, but ' + ' and '.join(there) + ' there']) if there else ('not there', ['no journal: not offered'])
        try:
            head, c = journal(blob, bad, 'C')
        except Exception as e:
            head, c = {}, []
            bad.append('C: not readable, ' + type(e).__name__)
        if not there and any(not re.match('C: layout after window', x) for x in bad):
            return 'refused', bad
        if not there and (bad or len(c) != self.n):
            return 'not there', ['its journal ends after %d of %d windows' % (len(c), self.n)]
        if not there:
            return 'refused', ['C: every window is there, and nothing beside it. Look at receipts and unfinished(): without a receipt of C its '
                               'stream failed at the end and C is not there, F stands; with one, finish() can still write the two records']
        for arm in ('C_product', 'C_profile'):
            self.open(arm, sha(blob), ARRAYS.get(arm, []), PLAIN | (MORE[arm][0] if arm in MORE else {'formal', 'document'}), bad)

        def beside():
            at = selected(self.got['F_statistics'][1], self.rows)
            same = lambda rows: [{k: v for k, v in r.items() if k not in ('selected', 'fixed')} for r, _ in rows]
            if head['seed'] != self.seed or head['formal'] != self.pin or same(c) != same(self.rows) or [r['selected'] for r, _ in c] != at:
                bad.append('C: seed, F journal, windows with their agents, CV loss or chosen inputs differ from F')

        def locked():
            v = self.got['C_product'][1]
            if not np.array_equal(v['locked'], [r['fixed'] for r, _ in c]) or not np.allclose(v['locked'][:, 3], [x[0, 0] for _, x in c], rtol=0, atol=1e-6):
                bad.append('C_product: locked is not what the C journal holds')
            if not np.allclose(v['transfer'], v['locked'][:, 3] - v['locked'][:, 4], rtol=0, atol=1e-6):
                bad.append('C_product: transfer is not S0 minus the C-train choice')

        def decisions():
            v, x = self.got['F_acted'][1], np.array([r['fixed'] for r, _ in c])                        # C-eval, N6, S, S0, C-train
            if (x[:, 1] != x[:, 0])[v['N6|F0'] == 0].any() or (x[:, 2] != x[:, 0])[v['S|F0'] == 0].any():
                bad.append('C: N6 or S differs from C-eval in a window where F_acted says it did not act')
        if 'F_statistics' in self.got:
            self.ask(bad, 'F_statistics', beside)
        self.ask(bad, 'F_acted', decisions)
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
    line = 'seed %d, %d windows, gate %s' % (s.seed, s.n, {True: 'passed', False: 'failed', None: 'not known'}[s.passed])
    return 1 if f or state == 'refused' else 3 if state == 'not there' else 0, f, state, c, s.held, line


if __name__ == '__main__':
    code, f, state, c, held, line = verdict(*sys.argv[1:])
    print('\n'.join([line] + ['REFUSED ' + x for x in f] + ['C: ' + x for x in c] + ['HELD ' + x for x in held]
                    + ['F %s, C %s' % ('REFUSED' if f else 'ACCEPTED', state)]))
    sys.exit(code)
