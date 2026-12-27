"""Acceptance of one seed's sealed records, prints no value. Supersedes check_records34.py (kept). It can run while the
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
    at = blob.index(b'\n') + 1
    h = json.loads(blob[:at])
    if set(h) != HEAD or h['version'] != 2 or h['arm'] != name or h['columns'] != COLUMNS or h['order_columns'] != ['ADE', 'gain_ADE'] \
            or h['fixed_columns'] != ['C_eval', 'N6', 'S', 'S0', 'C_train'] or b'FDE' in blob[:at]:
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
            if (g['version'], g['seed'], g['index']) != (1, seed, head['index']) or g['arm'].rstrip('0123456789').rstrip('_') != arm \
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
    print('\n'.join(bad + ['REFUSED' if code else 'ACCEPTED']))
    sys.exit(code)
