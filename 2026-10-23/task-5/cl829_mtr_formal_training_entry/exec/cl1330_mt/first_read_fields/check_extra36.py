"""Acceptance of the joint members of supplements 02 and 04 and reply 03 in the private folder. Supersedes
check_extra34.py (kept). New: it also opens the sealed records of the three seeds. What the members show must be what
those records give, intervals and pooled bands included, so nothing more can stand in them and nothing else in its place.
  - rebuilt from the records with the registered programs and wording, and equal: the whole projection member, item 12b
    of both arms, the five endpoint aggregates; in the statistics member the table, native totals and item 12a of each seed;
  - structure: every name NDPNet's program returns for the same cells (KEYS33.txt, made by make_keys33.py) is there;
  - every number is finite; a blank one is held back by a marker the file itself carries, or it is absent;
  - closed(): no list is longer than five and no name is unknown (NAMES36.txt), so no list per window fits under any name.
    A name that is refused only because no made-up run ever showed it is for a person to judge, the file stays as it is;
  - identity: seed, site, donors, bindings, gates, the digests in the exit record, and that no second read was asked for.
Not judged here: the exit status and the main table (mtr_parent29), the statistics tables (check_statistics31.py), and
the records themselves (check_records36.py, one seed at a time, before this one).
Usage: check_extra36.py <folder> <number of windows> <records of 06> <of 07> <of 08>. If a seed was finished later in
another folder, name both, with a comma between. The folder that holds fit29 must be on PYTHONPATH. Exit 0 complete; 1 something absent or wrong, each named; 2 complete,
but some values are held back by the small-cell rule or a band is not defined."""
import hashlib
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

import fields31
import projection33 as P3
import profile33 as P2
import endpoint36 as P4

MEMBERS = dict(projection='MTR_F_PROJECTION_PRIVATE.json', profile='MTR_F_PROFILE_PRIVATE.json', endpoint='MTR_F_ENDPOINT_PRIVATE.json')
STATISTICS = 'MTR_F_STATISTICS_PRIVATE.json'
SEEDS = tuple(map(str, P3.C.SEEDS))
KEYS = tuple((Path(__file__).resolve().parent / 'KEYS33.txt').read_text('utf-8').split('\n')[:-1])
KNOWN = {}
for _line in (Path(__file__).resolve().parent / 'NAMES36.txt').read_text('utf-8').split('\n')[:-1]:
    KNOWN.setdefault(_line.split('\t')[0], set()).add(_line.split('\t')[1])
LONG = {'arrays': (0, 15), 'document/replicates': (1000, 2000)}           # the only lists that may be longer than five
MARK = re.compile('(point|companion|intervals)/')
METRICS = ('L', 'K', 'p', 'TV_own', 'TV_donor')
RAW = ('switched', 'entered', 'left', 'either', 'deletion_top1_outside_its_six')
number = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
band = lambda x: isinstance(x, list) and len(x) == 2 and all(map(number, x)) and x[0] <= x[1]


def closed(kind, x, at=''):
    """Lists too long and names not known, with their places."""
    if isinstance(x, dict):
        for k, v in x.items():
            if k not in KNOWN[kind] and not (at.endswith('suppressed') and MARK.match(k)):
                yield '%s: name %s in %s is not known' % (kind, k[:40], at or 'the top')
            yield from closed(kind, v, at + '/' + k if at else k)
    elif isinstance(x, list):
        if len(x) > 5 and not LONG.get(at, (1, 0))[0] <= len(x) <= LONG.get(at, (1, 0))[1]:
            yield '%s: a list of %d in %s' % (kind, len(x), at)
        for v in x:
            yield from closed(kind, v, at + '[]')
    elif isinstance(x, str) and len(x) > 200 and kind[1] == '_':
        yield '%s: a text of %d in %s' % (kind, len(x), at)


def latest(folders, arm):
    """The last record written under this name over the folders of one seed, as staged_r7.kept() counts. None: no file."""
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


def projection(d, windows, passers, sealed):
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
            r = (sealed[s]['F_projection'] or {}).get('document') or {}
            if r.get('status') != 'complete':
                bad.append('projection %s: no complete sealed record' % s)
            loaded[int(s)] = r, None
    if not bad:
        head = {k: d[k] for k in ('analysis', 'site_index', 'note')}
        again = P3.read(P3.PJ.wording(), ['w%05d' % i for i in range(windows)], passers, loaded, head)
        for k in sorted(set(again) | set(d)):
            if k in ('site', 'seeds', 'final_list_sha256', 'records'):
                continue
            if again.get(k) != d.get(k):
                bad.append('joint part: ' + k)
        bad += ['projection %s: not what its sealed record holds' % s for s in SEEDS if again['seeds'][s] != d['seeds'][s]]
        for k in sorted(set(again['site']) | set(d['site'])):
            if again['site'].get(k) != d['site'].get(k):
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


def profile(d, windows, passers, sealed):
    bad, held = [], []
    if d.get('status') == 'failed':
        return ['item 12b, joint step'], held
    if set(d) != {'analysis', 'seeds', 'certificate', 'records'} or d['analysis'] != P2.ITEM:
        bad.append('item 12b: names at the top')
    difference = P2.NAMES[:len(P2.NAMES) * 2 // 3]
    for side, arm in (('seeds', 'F'), ('certificate', 'C')):
        for s in SEEDS:
            who, x = 'item 12b, arm %s, %s' % (arm, s), d[side].get(s)
            ok = int(s) in passers
            if arm == 'C' and not ok:
                bad += [] if x == dict(P2.not_run(int(s), 'usability_gate'), gate='failed: archived, not interpreted') else [
                    who + ': values of a seed whose gate failed']
                continue
            if not x or x['status'] != 'complete':
                why = x and x['failure']['category']
                bad.append('%s: %s' % (who, why if x else (d.get('records') or {}).get(s) or 'no record'))
                continue
            if (x['seed'], x['arm'], x['windows'], x['adapter_sha256']) != (int(s), arm, windows, P2.ADAPTER):
                bad.append(who + ': another seed, arm, window list or program')
            if x.get('gate') != ('passed' if ok else 'failed: archived, not interpreted'):
                bad.append(who + ': gate mark')
            r = (sealed[s][arm + '_profile'] or {}).get('document') or {}
            if x != dict(r, gate=x.get('gate')):
                bad.append(who + ': not what its sealed record holds')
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


def endpoint_cells(who, x, windows, passed, native, bad, held):
    """One seed. native: its totals from the main pass, for a seed that passed."""
    c = x['cells']
    try:
        P4.EP.check_seed(c, windows, passed)
    except Exception:
        bad.append(who + ': fields')
        return
    if windows <= 4:
        held += ['%s: %s' % (who, k) for k in c]
    elif not all(0 <= c[k]['point'] <= c['E_FDE']['point'] for k in ('H_FDE', 'Hdel_FDE')):
        bad.append(who + ': a gain below zero or above the error')
    elif passed and abs(c['E_FDE']['point'] - native['S0_FDE30_mm']) > 1e-9:
        bad.append(who + ': E_FDE is not the S0 FDE of the native totals')


def endpoint(d, windows, passers, sealed):
    bad, held = [], []
    if d.get('status') != 'complete':
        f = d.get('failure') or {}
        bad.append('endpoint aggregates, joint step: %s %s' % (f.get('stage'), f.get('category')))
        bad += ['endpoint %s: %s%s' % (s, x['failure']['category'], ''.join(' (%s: %s)' % kv for kv in (d.get('records') or {}).get(s, {}).items()))
                for s, x in (d.get('seeds') or {}).items() if x['status'] != 'complete']
        return bad, held
    docs = {int(s): (sealed[s]['F_endpoint'] or {}).get('document') for s in SEEDS}
    again = P4.together(docs, passers)
    if again['status'] != 'complete':
        bad.append('endpoint aggregates: a sealed record is absent, failed or of another seed')
    bad += ['endpoint aggregates: %s is not what the sealed records give' % k for k in sorted(set(d) | set(again)) if k != 'records' and d.get(k) != again.get(k)]
    for s in SEEDS:
        x, who, ok = d['seeds'][s], 'endpoint ' + s, int(s) in passers
        if (x['status'], x['seed'], x['arm'], x['unit'], x['windows'], x['adapter_sha256']) != ('complete', int(s), 'F', 'mm', windows, P4.ADAPTER):
            bad.append(who + ': another seed, arm, unit, window list or program')
        endpoint_cells(who, x, windows, ok, (sealed[s]['F_product'] or {}).get('native27'), bad, held)
    p = d['pooled']
    if len(passers) < 2:
        bad += [] if p is None and d['reason'] else ['endpoint: a pooled value without two passing seeds']
    elif windows > 4:
        bad += ['endpoint: band of ' + k for k, x in (p or {}).items() if not band(x.get('ci95'))]
    return bad, held


def statistics(d, passers, sealed):
    """Only what supplement 1's own program does not ask: that nothing more stands here than the records hold."""
    bad, more = list(closed('statistics', d)), d['beside_the_tables']
    if set(d) != {'line', 'content', 'small_cells', 'seeds', 'gates', 'beside_the_tables'}:
        bad.append('statistics: names at the top')
    if set(more) != {'passers', 'threshold', 'item_12a', 'native_top1', 'certificate_received', 'certificate_failed', 'certificate_pairs'}:
        bad.append('statistics: names beside the tables')
        return bad, []
    for s in SEEDS:
        f, t = sealed[s]['F_product'] or {}, sealed[s]['F_statistics'] or {}
        if d['gates'].get(s) != t.get('table'):
            bad.append('statistics %s: table is not what the sealed record holds' % s)
        if int(s) in passers and ((more['native_top1'] or {}).get(s) != f.get('native27')
                                  or any(v['per'].get(s) != f.get('item_12a', {}).get(k) for k, v in more['item_12a'].items())):
            bad.append('statistics %s: native totals or item 12a' % s)
    if set(more['native_top1'] or {}) != set(map(str, passers)):
        bad.append('statistics: native totals of another set of seeds')
    return bad, []


def verdict(folder, windows, seeds):
    """seeds: for 06, 07 and 08 the list of folders with its records."""
    folder, bad, held = Path(folder), [], []
    try:
        e = json.loads((folder / 'MTR_F_EXIT.json').read_bytes())
        passers = e['passers']
        if e['second_read_requested'] is not False:
            bad.append('exit record: a second read')
        for k, name in dict(MEMBERS, statistics=STATISTICS).items():
            if e[k] != hashlib.sha256((folder / name).read_bytes()).hexdigest():
                bad.append(name + ': not the bytes the exit record names')
    except Exception as x:
        return 1, ['exit record or member: ' + type(x).__name__], held
    sealed = {s: {} for s in SEEDS}
    for s, folders in zip(SEEDS, seeds):
        for arm in ('F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint', 'C_profile'):
            try:
                blob = latest(folders, arm)
                sealed[s][arm] = h = record(blob)[0] if blob is not None else None
                if h and h['seed'] != int(s):
                    raise ValueError('another seed')
            except Exception as x:
                sealed[s][arm] = None
                bad.append('sealed record %s of %s: %s' % (arm, s, type(x).__name__))
    for k, check in (('projection', projection), ('profile', profile), ('endpoint', endpoint), ('statistics', statistics)):
        name = dict(MEMBERS, statistics=STATISTICS)[k]
        try:
            d = json.loads((folder / name).read_bytes())
            a, h = check(d, passers, sealed) if k == 'statistics' else check(d, windows, passers, sealed)
            if k != 'statistics':
                a += closed(k, d)
        except Exception as x:
            a, h = ['%s: %s' % (name, type(x).__name__)], []
        bad += a
        held += h
    return 1 if bad else 2 if held else 0, bad, held


if __name__ == '__main__':
    code, bad, held = verdict(sys.argv[1], int(sys.argv[2]), [x.split(',') for x in sys.argv[3:6]])
    print('\n'.join(['ABSENT ' + x for x in bad] + ['HELD ' + x for x in held]
                    + [{0: 'COMPLETE', 1: 'REFUSED', 2: 'COMPLETE, some values held back'}[code]]))
    sys.exit(code)
