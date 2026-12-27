"""check_extra36.py from check_extra34.py. check_records36.py is written whole beside it."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
t = (F / 'check_extra34.py').read_text('utf-8')


def sub(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:90])
    t = t.replace(old, new)


a = t.index('import hashlib')
t = '''"""Acceptance of the joint members of supplements 02 and 04 and reply 03 in the private folder. Supersedes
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
''' + t[a:]
sub('import math\nimport sys\n', 'import math\nimport re\nimport sys\n')
sub('import projection33 as P3\n', 'import numpy as np\n\nimport fields31\nimport projection33 as P3\n')
sub('import endpoint34 as P4\n', 'import endpoint36 as P4\n')
sub("METRICS = ('L',", """KNOWN = {}
for _line in (Path(__file__).resolve().parent / 'NAMES36.txt').read_text('utf-8').split('\\n')[:-1]:
    KNOWN.setdefault(_line.split('\\t')[0], set()).add(_line.split('\\t')[1])
LONG = {'arrays': (0, 15), 'document/replicates': (1000, 2000)}           # the only lists that may be longer than five
MARK = re.compile('(point|companion|intervals)/')
METRICS = ('L',""")
sub("def leaves(x, at=''):", '''def closed(kind, x, at=''):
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
            m = re.fullmatch(re.escape(arm) + r'(?:_(\\d+))?', p.name)
            if m:
                k = int(m[1] or 1)
                if k in have:
                    raise ValueError('two files named ' + p.name)
                have[k] = p
    return have[max(have)].read_bytes() if have else None


def record(blob):
    """Header and arrays of one record; every byte must be used."""
    line, _, rest = blob.partition(b'\\n')
    h, v = json.loads(line), {}
    for k, shape in h['arrays']:
        size = 8 * int(np.prod(shape))
        v[k], rest = np.frombuffer(rest[:size], '<f8').reshape(shape), rest[size:]
    if rest:
        raise ValueError('bytes left over')
    return h, v


def leaves(x, at=''):''')
# projection: rebuilt from the sealed records, intervals included
sub('def projection(d, windows, passers):', 'def projection(d, windows, passers, sealed):')
sub("            loaded[int(s)] = dict(x, replicates=[[0.] * 5] * 1000), None\n", '''            r = (sealed[s]['F_projection'] or {}).get('document') or {}
            if r.get('status') != 'complete':
                bad.append('projection %s: no complete sealed record' % s)
            loaded[int(s)] = r, None
''')
sub('''            if k in ('site', 'final_list_sha256', 'records'):
                continue
            if again.get(k) != d.get(k):
                bad.append('joint part: ' + k)
''', '''            if k in ('site', 'seeds', 'final_list_sha256', 'records'):
                continue
            if again.get(k) != d.get(k):
                bad.append('joint part: ' + k)
        bad += ['projection %s: not what its sealed record holds' % s for s in SEEDS if again['seeds'][s] != d['seeds'][s]]
''')
sub("            if k != 'intervals' and again['site'].get(k) != d['site'].get(k):", "            if again['site'].get(k) != d['site'].get(k):")
# item 12b
sub('def profile(d, windows, passers, received):', 'def profile(d, windows, passers, sealed):')
sub('''    difference = P2.NAMES[:len(P2.NAMES) * 2 // 3]
''', '''    if set(d) != {'analysis', 'seeds', 'certificate', 'records'} or d['analysis'] != P2.ITEM:
        bad.append('item 12b: names at the top')
    difference = P2.NAMES[:len(P2.NAMES) * 2 // 3]
''')
sub('''                bad += [] if x and x['status'] == 'failed' and 'cells' not in x else [who + ': values of a seed whose gate failed']
''', '''                bad += [] if x == dict(P2.not_run(int(s), 'usability_gate'), gate='failed: archived, not interpreted') else [
                    who + ': values of a seed whose gate failed']
''')
sub('''            profile_cells(who, x['cells'], P2.NAMES, windows, x, bad, held)
''', '''            r = (sealed[s][arm + '_profile'] or {}).get('document') or {}
            if x != dict(r, gate=x.get('gate')):
                bad.append(who + ': not what its sealed record holds')
            profile_cells(who, x['cells'], P2.NAMES, windows, x, bad, held)
''')
# endpoint aggregates
a, b = t.index('def endpoint(d, windows, passers, native):'), t.index('def verdict(folder, windows):')
t = t[:a] + '''def endpoint_cells(who, x, windows, passed, native, bad, held):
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
''' + t[t.index("    folder, bad, held = Path(folder), [], []\n"):]
sub('''        passers = e['passers']
''', '''        passers = e['passers']
        if e['second_read_requested'] is not False:
            bad.append('exit record: a second read')
''')
sub("        for k, name in MEMBERS.items():\n", "        for k, name in dict(MEMBERS, statistics=STATISTICS).items():\n")
sub('''    native = lambda: json.loads((folder / STATISTICS).read_bytes())['beside_the_tables']['native_top1']
    for k, check in (('projection', lambda d: projection(d, windows, passers)), ('profile', lambda d: profile(d, windows, passers, e)),
                     ('endpoint', lambda d: endpoint(d, windows, passers, native()))):
        try:
            a, h = check(json.loads((folder / MEMBERS[k]).read_bytes()))
        except Exception as x:
            a, h = ['%s: %s' % (MEMBERS[k], type(x).__name__)], []
''', '''    sealed = {s: {} for s in SEEDS}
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
''')
sub("verdict(sys.argv[1], int(sys.argv[2]))", "verdict(sys.argv[1], int(sys.argv[2]), [x.split(',') for x in sys.argv[3:6]])")
(F / 'check_extra36.py').write_text(t, 'utf-8', newline='\n')

r = '''"""Acceptance of one seed's sealed records, prints no value. Supersedes check_records34.py (kept). It can run while the
seed's process still lives; run it before the process is ended.
  F, C          journal version 2: exactly the six permitted columns per action and two per order row, nothing over;
                gains equal S0 minus the action; C names the input S chose, the same as F_statistics
  every record  of this seed, of these F and C bytes and of this index; the last one written under its name counts;
                exactly the arrays listed here, all finite; no list longer than five except the arrays' names and the
                replicates, and no unknown name (NAMES36.txt), so no list per window or per action fits under any name
  F_product     errors equal the S0 ADE of the F journal; native totals and six item 12a cells of a seed that passed
  F_statistics  every name of the whole table; five folds of each arm's choice
  F_projection, F_profile, F_endpoint, C_profile   complete, by the present programs, every cell there (the same tests as
                check_extra36.py); the replicates finite, and those of F_endpoint belong to the cells beside them
Usage: check_records36.py <folder with the records of one seed> [<folder of what finish() added> ...]
The folder that holds fit29 must be on PYTHONPATH. Exit 0 accepted, 1 refused, each reason named."""
import hashlib
import json
import math
import sys

import numpy as np

import check_extra36 as X
import check_statistics31
import fields31

COLUMNS = ['ADE', 'weighted64', 'min6', 'gain_ADE', 'gain_weighted64', 'gain_min6']
HEAD = {'version', 'seed', 'arm', 'source', 'order', 'index', 'formal', 'menu', 'unit', 'dtype', 'columns', 'order_columns',
        'order_slots', 'fixed_columns'}
ROW = {'sid', 'ix', 'slots', 'outs', 'rows', 'order_rows', 'cv_mm', 'selected', 'fixed'}
ARMS = ('C', 'CG', 'S', 'Sdonor', 'N1', 'N2', 'N3', 'N4', 'N5', 'N6')
CHOSEN = {a + '|F0' for a in ARMS} | {'N6-1se'}
ARRAYS = dict(F_product=['errors', 'W1', 'W2', 'W3', 'W4', 'main', 'second'], C_product=['locked', 'transfer'],
              F_statistics=['baseline'] + [a + '|F0' for a in ARMS] + ['N6-1se', 'M1', 'M2', 'S_choice'])
FIVE = list(X.P4.NATIVE + X.P4.PAIRS)
PLAIN = {'version', 'seed', 'arm', 'arrays', 'source', 'index'}
MORE = dict(F_product=({'gate', 'eps', 'native27', 'executed', 'item_12a'}, {'gate'}),
            F_statistics=({'gate', 'table', 'choices', 'unit', 'arms'}, {'gate', 'table'}), C_product=({'formal'}, None))
sha = lambda b: hashlib.sha256(b).hexdigest()


def journal(blob, bad, name):
    at = blob.index(b'\\n') + 1
    h = json.loads(blob[:at])
    if set(h) != HEAD or h['version'] != 2 or h['arm'] != name or h['columns'] != COLUMNS or h['order_columns'] != ['ADE', 'gain_ADE'] \\
            or h['fixed_columns'] != ['C_eval', 'N6', 'S', 'S0', 'C_train'] or b'FDE' in blob[:at]:
        bad.append(name + ': columns')
        return h, []
    rows = []
    while at < len(blob):
        try:
            end = blob.index(b'\\n', at) + 1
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
        rows.append((r, x))
        at = end + x.nbytes + o.nbytes
    return h, rows


def replicates(who, d, shape, bad):
    r = np.array(d['replicates'], dtype=float)
    if r.shape != shape or not np.isfinite(r).all():
        bad.append(who + ': replicates')
        return None
    return r


def endpoint(d, passed, n, native, bad):
    want = FIVE if passed else FIVE[:3]
    X.endpoint_cells('F_endpoint', d, n, passed, native, bad, [])
    if d['windows'] != n or d['columns'] != want or d['unit'] != 'mm' or d['adapter_sha256'] != X.P4.ADAPTER:
        bad.append('F_endpoint: windows, columns, unit or program')
    r = replicates('F_endpoint', d, (2000, len(want)) if n > 4 else (0,), bad)
    if bad or n <= 4:
        return
    for k, x in zip(want, r.T):
        c = d['cells'][k]
        if abs(x.mean() - c['point']) > .2 * c['se_mm'] or not .8 * c['se_mm'] <= x.std() <= 1.2 * c['se_mm']:
            bad.append('F_endpoint: %s and its replicates do not belong together' % k)


def profile(arm, d, n, bad):
    if (d['analysis'], d['arm'], d['unit'], d['sign'], d['windows'], d['adapter_sha256']) != (
            X.P2.ITEM, arm, 'm', 'prediction minus truth, x forward', n, X.P2.ADAPTER) or not d['training'].startswith('not done'):
        bad.append(arm + '_profile: arm, unit, sign, windows or program')
    X.profile_cells(arm + '_profile', d['cells'], X.P2.NAMES, n, d, bad, [])
    if arm == 'C':
        X.profile_cells('C_profile, C minus F', d['C_minus_F'], X.P2.NAMES[:len(X.P2.NAMES) * 2 // 3], n, d, bad, [])


def statistics(h, passed, bad):
    seed = h['seed']
    absent, _ = fields31.missing(dict(gates={str(seed): h['table']}, beside_the_tables=dict(passers=[])), check_statistics31.NAMES)
    bad += ['F_statistics: ' + str(x[1]) for x in absent if x[0] == seed]
    if passed and (set(h['choices']) != CHOSEN or any([r['outer_fold'] for r in v] != list(range(5)) or not r['chosen'] for v in h['choices'].values() for r in v)):
        bad.append('F_statistics: choices')


def verdict(*folders):
    bad = []
    try:
        F, C = (X.latest(folders, arm) for arm in 'FC')
        head, f = journal(F, bad, 'F')
        n, seed, got = len(f), head['seed'], {}
        h, v = X.record(X.latest(folders, 'F_product'))
        passed, native = h['gate']['pass'], h.get('native27')
        for arm in ['F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint'] + ['C_product', 'C_profile'] * passed:
            blob = X.latest(folders, arm)
            if blob is None:
                bad.append(arm + ': absent')
                continue
            g, v = got[arm] = X.record(blob)
            if (g['version'], g['seed'], g['index']) != (1, seed, head['index']) or g['arm'].rstrip('0123456789').rstrip('_') != arm \\
                    or g['source'] != sha(F if arm[0] == 'F' else C) or g.get('formal', sha(F)) != sha(F):
                bad.append(arm + ': of another seed, journal or index')
            top = PLAIN | (MORE[arm][not passed] if arm in MORE else {'formal', 'document'})
            if set(g) != top:
                bad.append(arm + ': names at the top')
            allowed = ARRAYS.get(arm, []) if passed else ['errors'] if arm == 'F_product' else []
            if sorted(v) != sorted(allowed) or any(len(x) != n or not np.isfinite(x).all() for x in v.values()):
                bad.append(arm + ': arrays')
            bad += X.closed(arm, g)
            d = g.get('document')
            if d and d['status'] != 'complete' and (passed or arm != 'F_projection' or d['failure']['category'] != 'usability_gate'):
                bad.append('%s: %s' % (arm, d['failure']['category']))
        if bad:                                          # what follows takes complete records for granted
            return 1, bad
        if not np.array_equal(got['F_product'][1]['errors'], [x[0, 0] for _, x in f]):
            bad.append('F_product: errors are not the S0 ADE of the F journal')
        statistics(got['F_statistics'][0], passed, bad)
        doc = lambda arm: got[arm][0]['document']
        profile('F', doc('F_profile'), n, bad)
        endpoint(doc('F_endpoint'), passed, n, native, bad)
        if not passed:
            return int(bool(bad)), bad
        if len(h['item_12a']) != 6 or not all(set(c) >= {'n', 'used', 'empty'} and (c['used'] <= 4 or c.get('point') is not None) for c in h['item_12a'].values()):
            bad.append('F_product: item 12a')
        choice = got['F_statistics'][1]['S_choice']
        at = [0 if c < 0 else 1 + r['order_rows'] + int(c) for (r, _), c in zip(f, choice)]
        if abs(math.fsum(x[k, 3] for (_, x), k in zip(f, at)) / n - (native['S0_ADE30_mm'] - native['S_native_ADE30_mm'])) > 1e-9:
            bad.append('S_choice: not aligned with the F journal')
        d = doc('F_projection')
        X.one_seed(str(seed), d, n, bad, [])
        if d['site_index'] != 7 or d['bindings'] != X.P3.bindings():
            bad.append('F_projection: site or program')
        replicates('F_projection', d, (1000, 5), bad)
        head, c = journal(C, bad, 'C')
        if head['seed'] != seed or head['formal'] != sha(F) or [r['sid'] for r, _ in c] != [r['sid'] for r, _ in f] or [r['selected'] for r, _ in c] != at:
            bad.append('C: seed, F journal, windows or chosen inputs differ from F')
        profile('C', doc('C_profile'), n, bad)
    except Exception as e:
        bad.append('not readable: ' + type(e).__name__)
    return int(bool(bad)), bad


if __name__ == '__main__':
    code, bad = verdict(*sys.argv[1:])
    print('\\n'.join(bad + ['REFUSED' if code else 'ACCEPTED']))
    sys.exit(code)
'''
(F / 'check_records36.py').write_text(r, 'utf-8', newline='\n')
