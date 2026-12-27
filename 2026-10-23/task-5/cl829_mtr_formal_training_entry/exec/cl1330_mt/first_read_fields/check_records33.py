"""Acceptance of one seed's sealed records: layout only, prints no value. For reply 03, items 3 and 4.
  F, C          journal version 2: exactly the six permitted columns per action and two per order row, nothing over;
                no FDE; gains equal S0 minus the action; C names the input S chose, the same as F_statistics
  F_statistics  S_native_FDE_gain: one number per window, 0 where S did not act, and its mean is the difference of the
                two native totals in F_product
  F_projection  the 1000 x 5 replicates    F_profile, C_profile   present
Usage: check_records33.py <folder with the records of one seed>. Exit 0 accepted, 1 refused, each reason named."""
import json
import math
import sys
from pathlib import Path

import numpy as np

COLUMNS = ['ADE', 'weighted64', 'min6', 'gain_ADE', 'gain_weighted64', 'gain_min6']
ROW = {'sid', 'ix', 'slots', 'outs', 'rows', 'order_rows', 'cv_mm', 'selected', 'fixed'}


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
    return h, v


def verdict(folder):
    folder, bad = Path(folder), []
    read = lambda arm: next(((folder / x).read_bytes() for x in (arm + '_2', arm) if (folder / x).exists()), None)
    try:
        f = journal(read('F'), bad, 'F')
        h, _ = record(read('F_product'))
        s, v = record(read('F_statistics'))
        for arm in ('F_projection', 'F_profile'):
            if read(arm) is None:
                bad.append(arm + ': absent')
        if not h['gate']['pass']:
            return int(bool(bad)), bad
        gain, choice, n = v.get('S_native_FDE_gain'), v['S_choice'], len(f)
        if gain is None:
            bad.append('F_statistics: S_native_FDE_gain absent')
        else:
            t = h['native27']
            if gain.shape != (n,) or not np.isfinite(gain).all() or gain[choice < 0].any():
                bad.append('S_native_FDE_gain: not aligned with the windows where S acted')
            if abs(math.fsum(gain) / n - (t['S0_FDE30_mm'] - t['S_native_FDE30_mm'])) > 1e-9:
                bad.append('S_native_FDE_gain: its mean is not the difference of the two totals')
            at = [0 if c < 0 else 1 + r['order_rows'] + int(c) for (r, _), c in zip(f, choice)]
            if abs(math.fsum(x[k, 3] for (_, x), k in zip(f, at)) / n - (t['S0_ADE30_mm'] - t['S_native_ADE30_mm'])) > 1e-9:
                bad.append('S_choice: not aligned with the F journal')
        p = json.loads(read('F_projection').partition(b'\n')[0])['document']
        if p['status'] == 'complete' and np.shape(p['replicates']) != (1000, 5):
            bad.append('F_projection: replicates')
        if read('C') is None:
            bad.append('C: absent')
        else:
            c = journal(read('C'), bad, 'C')
            if [r['sid'] for r, _ in c] != [r['sid'] for r, _ in f] or [r['selected'] for r, _ in c] != at:
                bad.append('C: windows or chosen inputs differ from F')
            if read('C_profile') is None:
                bad.append('C_profile: absent')
    except Exception as e:
        bad.append('not readable: ' + type(e).__name__)
    return int(bool(bad)), bad


if __name__ == '__main__':
    code, bad = verdict(sys.argv[1])
    print('\n'.join(bad + ['REFUSED' if code else 'ACCEPTED']))
    sys.exit(code)
