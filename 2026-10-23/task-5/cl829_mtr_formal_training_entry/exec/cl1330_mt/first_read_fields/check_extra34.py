"""Acceptance of the three members of supplements 02 and 04 and reply 03 in the private folder. Supersedes
check_extra33.py (kept): the endpoint aggregates are new, the rest is unchanged. Opens the three members, the statistics
member (S0 FDE of the native totals), the exit record and KEYS33.txt; no seed record.
  - structure: every name NDPNet's program returns for the same cells (KEYS33.txt, made by make_keys33.py) is there;
  - every number is finite; a blank one is held back by a marker the file itself carries, or it is absent;
  - the joint part (means, ranges, tier, sentences, disclosure, labels) is rebuilt from the three seeds in the file
    with the registered program and wording, and must be the same; only the joint intervals cannot be rebuilt here;
  - endpoint aggregates: five fields, points and pooled points by the registered program, H and Hdel between 0 and E,
    E equal to the S0 FDE of the native totals;
  - identity: seed, site, donors, bindings, gates, and the digests in the exit record.
The replicates are not in these files. They are in each seed's sealed F_projection and F_endpoint, see check_records34.py.
Usage: check_extra34.py <folder> <number of windows>. Exit 0 complete; 1 something absent or wrong, each named;
2 complete, but some values are held back by the small-cell rule or a band is not defined."""
import hashlib
import json
import math
import sys
from pathlib import Path

import projection33 as P3
import profile33 as P2
import endpoint34 as P4

MEMBERS = dict(projection='MTR_F_PROJECTION_PRIVATE.json', profile='MTR_F_PROFILE_PRIVATE.json', endpoint='MTR_F_ENDPOINT_PRIVATE.json')
STATISTICS = 'MTR_F_STATISTICS_PRIVATE.json'
SEEDS = tuple(map(str, P3.C.SEEDS))
KEYS = tuple((Path(__file__).resolve().parent / 'KEYS33.txt').read_text('utf-8').split('\n')[:-1])
METRICS = ('L', 'K', 'p', 'TV_own', 'TV_donor')
RAW = ('switched', 'entered', 'left', 'either', 'deletion_top1_outside_its_six')
number = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
band = lambda x: isinstance(x, list) and len(x) == 2 and all(map(number, x)) and x[0] <= x[1]


def leaves(x, at=''):
    if isinstance(x, dict) and x:
        for k, v in x.items():
            yield from leaves(v, at + '/' + k if at else k)
    else:
        yield at, x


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


def parent(root, path):
    for k in path.split('/')[:-1]:
        root = root[k]
    return root


def one_seed(s, x, windows, bad, held):
    part = {k: x.get(k) for k in ('point', 'companion', 'intervals')}
    have = dict(leaves(part))
    bad += ['%s: %s' % (s, k) for k in KEYS if k not in have]
    bad += ['%s: %s is not a registered name' % (s, k) for k in have if k not in KEYS and k.split('/')[-1] != 'suppressed_small_cell']
    if any(b.startswith(s + ':') for b in bad):
        return
    hidden, p = blanks(x), x['point']
    for k, v in have.items():
        top, last = k.split('/')[0], k.split('/')[-1]
        if last in ('magnitude_motion', 'sign_motion'):
            bad += [] if v is None else ['%s: %s has a value' % (s, k)]
        elif top == 'intervals':
            continue
        elif v is None and k in hidden:
            held.append('%s: %s' % (s, k))
        elif not (number(v) or (isinstance(v, list) and len(v) == 3 and all(map(number, v)))):
            bad.append('%s: %s' % (s, k))
    for k in METRICS:
        v = x['intervals'][k]
        if v.get('suppressed_small_cell') is True and 'intervals/' + k in x['suppressed'] and v['interval'] is None:
            held.append('%s: interval %s' % (s, k))
        elif not (band(v['interval']) and v['valid'] == 1000 and v['na'] == 0):
            bad.append('%s: interval %s' % (s, k))
    if p['windows'] != windows:
        bad.append('%s: %s windows instead of %d' % (s, p['windows'], windows))
    q = x['donor_sequence']
    if not (q['equal'] is True and q['item12_sha256'] == q['hook_sha256'] and len(q['hook_sha256']) == 64
            and q['draws'] == 20 * (windows - p['empty_pool_windows'])):
        bad.append(s + ': donors of item 12a')
    if x.get('seed') != int(s):
        bad.append('%s: this is the entry of seed %s' % (s, x.get('seed')))
    if x.get('absent') != P3.ABSENT:
        bad.append(s + ': list of what has no definition for MTR')
    for a, n in (('L', 'loss_hits'), ('p', 'agreement_hits')):
        c = p['primary']
        d = c['losses' if a == 'L' else 'actions']
        if None not in (c[a], c[n], d) and d and not math.isclose(c[a], c[n] / d, rel_tol=1e-12):
            bad.append('%s: %s is not its own ratio' % (s, a))
    r = x['raw_id']
    for k in RAW:
        n = r[k]['windows']
        if not number(n) or (r[k]['actions'] is None) != (0 < n <= 4 and r[k].get('suppressed_small_cell') is True):
            bad.append('%s: raw-ID count %s' % (s, k))
        elif r[k]['actions'] is None:
            held.append('%s: raw-ID actions %s' % (s, k))
    if not number(r['S0_top1_outside_its_six']['windows']) or not number(r['deletions']):
        bad.append(s + ': windows whose Top-1 is outside the six')


def projection(d, windows, passers):
    bad, held = [], []
    if d.get('status') != 'complete':
        f = d.get('failure') or {}
        if f.get('stage') == 'wording':
            bad.append('registered wording (addendum file): ' + str(f.get('category')))
        else:
            bad.append('projection, joint step' + (': %s %s' % (f['stage'], f['category']) if f else ''))
            bad += ['projection %s: %s%s' % (s, x['category'], ''.join(' (%s: %s)' % kv for kv in (d.get('records') or {}).get(s, {}).items()))
                    for s, x in (d.get('analysis_status') or {}).items() if x['status'] != 'complete' and d['gates'][s]]
        return bad, held
    if [s for s in SEEDS if d['gates'][s]] != [str(s) for s in passers] or d['passing'] != passers or d['n_passing'] != len(passers):
        bad.append('gates: not those of the exit record')
    if d.get('analysis') != 'projection_sign_S7' or d.get('site_index') != 7 or d.get('note') != P3.NOTE:
        bad.append('site S7 and its note')
    if d.get('bindings') != P3.bindings():
        bad.append('bindings: another program')
    loaded = {}
    for s in SEEDS:
        x = d['seeds'][s]
        if not d['gates'][s]:
            bad += [] if x == {'status': 'archived, not interpreted'} else [s + ': values of a seed whose gate failed']
            loaded[int(s)] = None, 'usability_gate'
        elif x['status'] != 'interpreted':
            bad.append('projection %s' % s)
        else:
            one_seed(s, x, windows, bad, held)
            loaded[int(s)] = dict(x, replicates=[[0.] * 5] * 1000), None
    if not bad:
        head = {k: d[k] for k in ('analysis', 'site_index', 'note')}
        again = P3.read(P3.PJ.wording(), ['w%05d' % i for i in range(windows)], passers, loaded, head)
        for k in sorted(set(again) | set(d)):
            if k in ('site', 'final_list_sha256', 'records'):
                continue
            if again.get(k) != d.get(k):
                bad.append('joint part: ' + k)
        for k in sorted(set(again['site']) | set(d['site'])):
            if k != 'intervals' and again['site'].get(k) != d['site'].get(k):
                bad.append('reading of the three seeds: ' + k)
        t = d['site']
        if len(passers) >= 2:
            held += ['reading of the three seeds: ' + t['reason']] if t['reason'] else []
            for k in METRICS:
                v = t['intervals'][k]
                if v.get('suppressed_small_cell') is True and 'intervals/' + k in t['suppressed']:
                    held.append('joint interval ' + k)
                elif not (band(v['interval']) and v['valid'] == 1000):
                    bad.append('joint interval ' + k)
    return bad, held


def profile_cells(who, c, names, windows, x, bad, held):
    bad += ['%s: %s' % (who, k) for k in names if k not in c] + ['%s: %s is not a registered name' % (who, k) for k in c if k not in names]
    if any(b.startswith(who + ':') for b in bad):
        return
    for k, v in c.items():
        if v['n'] <= 4:
            held.append('%s: %s n=%d' % (who, k, v['n']))
            bad += [] if set(v) == {'n'} else ['%s: %s value beside a count of four or fewer' % (who, k)]
        elif not (number(v['mean_m']) and number(v['median_m'])):
            bad.append('%s: %s' % (who, k))
        elif v['A95'] is None and v['undefined'] > 0:
            held.append('%s: band of %s, %d draws without a window' % (who, k, v['undefined']))
        elif not band(v['A95']) or v['undefined'] != 0:
            bad.append('%s: band of %s' % (who, k))
    for label in {k.split('_')[0] for k in names}:
        for t in (10, 20, 30):
            n = lambda cell: c['%s_%d_%s' % (label, t, cell)]['n']
            a0 = sum(n('p%da%d' % (i, k)) for i in range(3) for k in range(3))
            if n('all') != windows - (x['CV_missing'] if label == 'CV' else 0) or sum(n('p%d' % i) for i in range(3)) != n('all') \
                    or (label != 'CV' and a0 != windows - x['a0_missing']):
                bad.append('%s: windows of %s at %d' % (who, label, t))


def profile(d, windows, passers, received):
    bad, held = [], []
    if d.get('status') == 'failed':
        return ['item 12b, joint step'], held
    difference = P2.NAMES[:len(P2.NAMES) * 2 // 3]
    for side, arm in (('seeds', 'F'), ('certificate', 'C')):
        for s in SEEDS:
            who, x = 'item 12b, arm %s, %s' % (arm, s), d[side].get(s)
            ok = int(s) in passers
            if arm == 'C' and not ok:
                bad += [] if x and x['status'] == 'failed' and 'cells' not in x else [who + ': values of a seed whose gate failed']
                continue
            if not x or x['status'] != 'complete':
                why = x and x['failure']['category']
                bad.append('%s: %s' % (who, why if x else (d.get('records') or {}).get(s) or 'no record'))
                continue
            if (x['seed'], x['arm'], x['windows'], x['adapter_sha256']) != (int(s), arm, windows, P2.ADAPTER):
                bad.append(who + ': another seed, arm, window list or program')
            if x.get('gate') != ('passed' if ok else 'failed: archived, not interpreted'):
                bad.append(who + ': gate mark')
            profile_cells(who, x['cells'], P2.NAMES, windows, x, bad, held)
            if arm == 'C':
                f = d['seeds'][s]
                profile_cells(who + ', C minus F', x.get('C_minus_F') or {}, difference, windows, x, bad, held)
                if not bad and f and f['status'] == 'complete':
                    if any(x['cells'][k] != f['cells'][k] for k in P2.NAMES if k.startswith('CV')):
                        bad.append(who + ': constant velocity differs from F')
                    if any(v['n'] > 4 and abs(x['cells'][k]['mean_m'] - f['cells'][k]['mean_m'] - v['mean_m']) > 1e-9
                           for k, v in x['C_minus_F'].items()):
                        bad.append(who + ': C minus F is not the difference of the two')
    return bad, held


def endpoint(d, windows, passers, native):
    """native: per seed the totals of the statistics member."""
    bad, held, cells = [], [], {}
    if d.get('status') != 'complete':
        f = d.get('failure') or {}
        bad.append('endpoint aggregates, joint step: %s %s' % (f.get('stage'), f.get('category')))
        bad += ['endpoint %s: %s%s' % (s, x['failure']['category'], ''.join(' (%s: %s)' % kv for kv in (d.get('records') or {}).get(s, {}).items()))
                for s, x in (d.get('seeds') or {}).items() if x['status'] != 'complete']
        return bad, held
    if (d['analysis'], d['note'], d['frame'], d['passing'], sorted(d['seeds'])) != (P4.ITEM, P4.NOTE, 30, passers, sorted(SEEDS)):
        bad.append('endpoint aggregates: name, note, frame or passing seeds')
    for s in SEEDS:
        x, who, ok = d['seeds'][s], 'endpoint ' + s, int(s) in passers
        if (x['status'], x['seed'], x['arm'], x['unit'], x['windows'], x['adapter_sha256']) != ('complete', int(s), 'F', 'mm', windows, P4.ADAPTER):
            bad.append(who + ': another seed, arm, unit, window list or program')
        if x['gate'] != ('passed' if ok else 'failed: archived, not interpreted'):
            bad.append(who + ': gate mark')
        c = cells[int(s)] = x['cells']
        try:
            P4.EP.check_seed(c, windows, ok)
        except Exception:
            bad.append(who + ': fields')
            continue
        if windows <= 4:
            held += ['%s: %s' % (who, k) for k in c]
        elif not all(0 <= c[k]['point'] <= c['E_FDE']['point'] for k in ('H_FDE', 'Hdel_FDE')):
            bad.append(who + ': a gain below zero or above the error')
        elif ok and abs(c['E_FDE']['point'] - native[s]['S0_FDE30_mm']) > 1e-9:
            bad.append(who + ': E_FDE is not the S0 FDE of the native totals')
    if len({json.dumps(c, sort_keys=True) for c in cells.values()}) != len(SEEDS):
        bad.append('endpoint: the cells of one seed stand twice')
    p = d['pooled']
    if len(passers) < 2:
        bad += [] if p is None and d['reason'] else ['endpoint: a pooled value without two passing seeds']
    elif not bad:
        want = P4.pool(cells, passers, windows)
        if {k: {q: v for q, v in x.items() if q != 'ci95'} for k, x in p.items()} != want:
            bad.append('endpoint: pooled value is not the mean over the passing seeds')
        elif windows > 4:
            bad += ['endpoint: band of ' + k for k, x in p.items() if not band(x.get('ci95'))]
        if d['reason'] is not None or d['label'] != (P4.TWO if len(passers) == 2 else None):
            bad.append('endpoint: label')
    return bad, held


def verdict(folder, windows):
    folder, bad, held = Path(folder), [], []
    try:
        e = json.loads((folder / 'MTR_F_EXIT.json').read_bytes())
        passers = e['passers']
        for k, name in MEMBERS.items():
            if e[k] != hashlib.sha256((folder / name).read_bytes()).hexdigest():
                bad.append(name + ': not the bytes the exit record names')
    except Exception as x:
        return 1, ['exit record or member: ' + type(x).__name__], held
    native = lambda: json.loads((folder / STATISTICS).read_bytes())['beside_the_tables']['native_top1']
    for k, check in (('projection', lambda d: projection(d, windows, passers)), ('profile', lambda d: profile(d, windows, passers, e)),
                     ('endpoint', lambda d: endpoint(d, windows, passers, native()))):
        try:
            a, h = check(json.loads((folder / MEMBERS[k]).read_bytes()))
        except Exception as x:
            a, h = ['%s: %s' % (MEMBERS[k], type(x).__name__)], []
        bad += a
        held += h
    return 1 if bad else 2 if held else 0, bad, held


if __name__ == '__main__':
    code, bad, held = verdict(sys.argv[1], int(sys.argv[2]))
    print('\n'.join(['ABSENT ' + x for x in bad] + ['HELD ' + x for x in held]
                    + [{0: 'COMPLETE', 1: 'REFUSED', 2: 'COMPLETE, some values held back'}[code]]))
    sys.exit(code)
