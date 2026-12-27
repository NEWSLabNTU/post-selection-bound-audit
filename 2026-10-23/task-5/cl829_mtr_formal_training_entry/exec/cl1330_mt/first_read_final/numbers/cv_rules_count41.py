"""Counts the windows where the two constant-velocity rules of ledger41.RULES give another forecast. No label, no ledger, no forecast of a model.
It opens the input list, the selection list and the history file of every window, each by the digest that leads back to the list; the stage list is
not needed. It prints counts only: no window name, no position.
same       both rules give the same 60 numbers, bit for bit
different  both give a forecast and at least one number differs; of these, how many differ by more than 1 mm on average over the thirty frames
one        exactly one rule gives a forecast             none  neither does
A second calculation written here in plain Python must give the same class in every window; and the rules can only part where frame 19 of the ego
is missing. Either one failing: exit 1.
Usage: cv_rules_count41.py <code folder with ledger41.py> <INPUT.json> <its sha256> <SELECTION.json> <its sha256> <npz_root> <windows> <replaceable>
On 241: python 3.10 and numpy only, one thread, nice 19; about 11.6 GB are read."""
import hashlib
import io
import json
import sys
import time
from collections import Counter
from pathlib import Path

CODE = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(CODE))
import numpy as np

import ledger41
from store41 import need

KINDS = ('same', 'different', 'one', 'none')


def plain(xy, seen, rule):
    """The two rules once more, with lists: (last frame of the pair, first frame of the pair) and the thirty points, or None."""
    valid = [k for k in range(21) if seen[k]]
    if rule == 'last_two_valid':
        pairs = [(valid[-2], valid[-1])] if len(valid) > 1 else []
    else:
        pairs = [(k - 1, k) for k in valid if k - 1 in valid][-1:]
    if not pairs:
        return None
    (a, b), at = pairs[0], valid[-1] if rule == 'last_two_valid' else 20
    v = [(xy[b][d] - xy[a][d]) / (.1 * (b - a)) for d in (0, 1)]
    return [[xy[at][d] + v[d] * .1 * t for d in (0, 1)] for t in range(1, 31)]


def kind(x, y):
    if x is None or y is None:
        return 'none' if x is None and y is None else 'one'
    return 'same' if np.array_equal(x, y) else 'different'


def main(input_, input_pin, selection, selection_pin, root, windows, replaceable):
    t0, files = time.time(), ledger41.Files()
    items = json.loads(files.get(Path(input_).resolve(), input_pin))['windows']
    chosen = json.loads(files.get(Path(selection).resolve(), selection_pin))['windows']
    need([x['meta']['window_id'] for x in items] == [s['window_id'] for s in chosen] and len(items) == windows, 'roster_windows')
    need(all(x['sha256'] == s['npz_sha256'] and s['L_mtr'] == len(x['meta']['cand_ids']) for x, s in zip(items, chosen)), 'roster_file')
    need(sum(s['L_mtr'] > 0 for s in chosen) == replaceable, 'roster_replaceable')
    root, count, by, large, missing, wrong = Path(root).resolve(), Counter(), Counter(), Counter(), Counter(), 0
    for x, s in zip(items, chosen):
        with np.load(io.BytesIO(files.get(root / x['file'], x['sha256'])), allow_pickle=False) as z:
            h, m = z['s0_obj_trajs'], z['s0_obj_trajs_mask']
        need((h.dtype, h.shape, m.dtype, m.shape) == (np.float32, (32, 21, 39), np.bool_, (32, 21)) and m[0, 20], 'history_shape')
        xy, seen = np.asarray(h[0], float)[:, :2], m[0]  # as ledger41.Source.histories
        a, b = (ledger41.RULES[k](xy, seen) for k in ('last_two_valid', 'latest_consecutive_pair'))
        k = kind(a, b)
        far = k == 'different' and 1000 * np.linalg.norm(a - b, axis=1).mean() > 1
        p, q = (plain(xy.tolist(), seen.tolist(), r) for r in ('last_two_valid', 'latest_consecutive_pair'))
        wrong += [p is None, q is None] != [a is None, b is None] or any(u is not None and np.abs(np.array(u) - v).max() > 1e-9 for u, v in ((p, a), (q, b)))
        wrong += k != 'same' and bool(seen[19])
        for group in ('all', 'replaceable') if s['L_mtr'] else ('all',):
            count[group, k] += 1
            by[group, int(seen.sum()), k] += 1
            large[group] += far
            missing[group] += not seen[19]
    print('code ledger41.py %s fit29/cl247_core.py %s' % tuple(hashlib.sha256((CODE / k).read_bytes()).hexdigest() for k in ('ledger41.py', 'fit29/cl247_core.py')))
    for group in ('all', 'replaceable'):
        n = sum(count[group, k] for k in KINDS)
        print('%s: windows %d | %s | different by more than 1 mm on average %d | frame 19 of the ego missing %d' % (
            group, n, ' '.join('%s %d' % (k, count[group, k]) for k in KINDS), large[group], missing[group]))
        for length in sorted({f for g, f, _ in by if g == group}, reverse=True):
            print('  history length %2d: windows %d | %s' % (length, sum(by[group, length, k] for k in KINDS), ' '.join('%s %d' % (k, by[group, length, k]) for k in KINDS)))
    print('second calculation: windows that disagree %d | files %d bytes %d seconds %.0f' % (wrong, files.files, files.bytes, time.time() - t0))
    return 1 if wrong else 0


if __name__ == '__main__':
    a = sys.argv[2:]
    sys.exit(main(*a[:5], int(a[5]), int(a[6])))
