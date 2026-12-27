"""Acceptance of one seed's sealed records: layout only, prints no value. Supersedes check_records33.py (kept), whose
per-window FDE number supplement 04 withdrew.
  F, C          journal version 2: exactly the six permitted columns per action and two per order row, nothing over;
                gains equal S0 minus the action; C names the input S chose, the same as F_statistics
  every other record   exactly the arrays listed here, so one more column anywhere is refused; no name holds FDE
                except the two native totals and the five aggregates
  F_endpoint    2,000 replicate means of the aggregates and nothing longer; they belong to the points and errors beside
                them; E_FDE is the S0 FDE of the native totals
  F_projection  the 1000 x 5 replicates    F_profile, C_profile   present
Usage: check_records34.py <folder with the records of one seed>. Exit 0 accepted, 1 refused, each reason named."""
import json
import math
import sys
from pathlib import Path

import numpy as np

COLUMNS = ['ADE', 'weighted64', 'min6', 'gain_ADE', 'gain_weighted64', 'gain_min6']
ROW = {'sid', 'ix', 'slots', 'outs', 'rows', 'order_rows', 'cv_mm', 'selected', 'fixed'}
ARMS = ('C', 'CG', 'S', 'Sdonor', 'N1', 'N2', 'N3', 'N4', 'N5', 'N6')
ARRAYS = dict(F_product=['errors', 'W1', 'W2', 'W3', 'W4', 'main', 'second'], C_product=['locked', 'transfer'],
              F_statistics=['baseline'] + [a + '|F0' for a in ARMS] + ['N6-1se', 'M1', 'M2', 'S_choice'])
FIVE = ['E_FDE', 'H_FDE', 'Hdel_FDE', 'W4_FDE', 'W2_FDE']
NAMED = {'S0_FDE30_mm', 'S_native_FDE30_mm', *FIVE}


def journal(blob, bad, name):
    line, _, rest = blob.partition(b'\n')
    h = json.loads(line)
    if h['version'] != 2 or h['columns'] != COLUMNS or h['order_columns'] != ['ADE', 'gain_ADE'] or b'FDE' in line:
        bad.append(name + ': columns')
        return []
    rows = []
    while rest:
        line, _, rest = rest.partition(b'\n')
        try:
            r = json.loads(line)
            a, b = 8 * 6 * r['rows'], 8 * 2 * r['order_rows']
            x, o = np.frombuffer(rest[:a], '<f8').reshape(-1, 6), np.frombuffer(rest[a:a + b], '<f8').reshape(-1, 2)
            assert set(r) == ROW and len(x) == r['rows'] and len(o) == r['order_rows']
            assert r['fixed'] is None or len(r['fixed']) == 5
        except Exception:
            bad.append('%s: layout after window %d' % (name, len(rows)))
            return rows
        if not (np.array_equal(x[0, :3] - x[:, :3], x[:, 3:]) and np.array_equal(x[0, 0] - o[:, 0], o[:, 1])):
            bad.append('%s: gains of window %d' % (name, len(rows)))
        rows.append((r, x))
        rest = rest[a + b:]
    return rows


def record(blob):
    line, _, rest = blob.partition(b'\n')
    h, v = json.loads(line), {}
    for k, shape in h['arrays']:
        size = 8 * int(np.prod(shape))
        v[k], rest = np.frombuffer(rest[:size], '<f8').reshape(shape), rest[size:]
    assert not rest
    return h, v


def names(x):
    if isinstance(x, dict):
        for k, v in x.items():
            yield k
            yield from names(v)
    elif isinstance(x, list):
        for v in x:
            yield from names(v)


def endpoint(d, passed, n, native, bad):
    if d['status'] != 'complete':
        bad.append('F_endpoint: ' + d['failure']['category'])
        return
    want = FIVE if passed else FIVE[:3]
    r = np.array(d['replicates'], dtype=float)
    if d['windows'] != n or d['columns'] != want or sorted(d['cells']) != sorted(want) or r.shape != (2000, len(want)):
        bad.append('F_endpoint: fields, windows or replicates')
        return
    for k, x in zip(want, r.T):
        c = d['cells'][k]
        if set(c) != {'point', 'unit', 'support', 'se_mm'} or abs(x.mean() - c['point']) > .2 * c['se_mm'] \
                or not .8 * c['se_mm'] <= x.std() <= 1.2 * c['se_mm']:
            bad.append('F_endpoint: %s and its replicates do not belong together' % k)
    if passed and abs(d['cells']['E_FDE']['point'] - native['S0_FDE30_mm']) > 1e-9:
        bad.append('F_endpoint: E_FDE is not the S0 FDE of the native totals')


def verdict(folder):
    folder, bad = Path(folder), []
    read = lambda arm: next(((folder / x).read_bytes() for x in (arm + '_2', arm) if (folder / x).exists()), None)
    try:
        f = journal(read('F'), bad, 'F')
        h, _ = record(read('F_product'))
        passed, n = h['gate']['pass'], len(f)
        got = {}
        for arm in ['F_product', 'F_statistics', 'F_projection', 'F_profile', 'F_endpoint'] + ['C_product', 'C_profile'] * passed:
            if read(arm) is None:
                bad.append(arm + ': absent')
                continue
            g, v = got[arm] = record(read(arm))
            allowed = ARRAYS.get(arm, []) if passed else ['errors'] if arm == 'F_product' else []
            if sorted(v) != sorted(allowed) or any(len(x) != n for x in v.values()):
                bad.append(arm + ': arrays')
            if [k for k in names(g) if 'FDE' in k and k not in NAMED]:
                bad.append(arm + ': a field with FDE that is not registered')
        endpoint(got['F_endpoint'][0]['document'], passed, n, h.get('native27'), bad)
        if not passed:
            return int(bool(bad)), bad
        choice, t = got['F_statistics'][1]['S_choice'], h['native27']
        at = [0 if c < 0 else 1 + r['order_rows'] + int(c) for (r, _), c in zip(f, choice)]
        if abs(math.fsum(x[k, 3] for (_, x), k in zip(f, at)) / n - (t['S0_ADE30_mm'] - t['S_native_ADE30_mm'])) > 1e-9:
            bad.append('S_choice: not aligned with the F journal')
        p = got['F_projection'][0]['document']
        if p['status'] == 'complete' and np.shape(p['replicates']) != (1000, 5):
            bad.append('F_projection: replicates')
        if read('C') is None:
            bad.append('C: absent')
        else:
            c = journal(read('C'), bad, 'C')
            if [r['sid'] for r, _ in c] != [r['sid'] for r, _ in f] or [r['selected'] for r, _ in c] != at:
                bad.append('C: windows or chosen inputs differ from F')
    except Exception as e:
        bad.append('not readable: ' + type(e).__name__)
    return int(bool(bad)), bad


if __name__ == '__main__':
    code, bad = verdict(sys.argv[1])
    print('\n'.join(bad + ['REFUSED' if code else 'ACCEPTED']))
    sys.exit(code)
