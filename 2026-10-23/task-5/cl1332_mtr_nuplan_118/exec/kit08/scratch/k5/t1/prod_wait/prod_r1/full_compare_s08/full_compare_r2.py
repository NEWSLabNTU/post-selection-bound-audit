"""All actions of two MTR ledgers of the same windows (formal against certificate), label-free.  CPU, read-only on both ledgers.
usage: python -B full_compare.py A_DIR B_DIR NAME OUT.json PROCS [key=value ...]      (no arguments: self-test on made-up arrays)
Reading, digests, the 0.1 mm and 1 mm lines and the 64-trajectory gap are those of compare_ledgers.py (seed 06, same folder); the Top-1 gap is that of
top1_gap.py (seed 06, same folder), each pass with its own Top-1.  Added here: the kept six.
Gap = largest xy distance over the 30 scored frames, per action the largest over the trajectories named.
Kept six: matched by query number, so another order is not a gap; an action whose set of six differs is counted in kept_set_changes and its unmatched
trajectories have no gap.  key=value: the named result must have this value, else exit 5.  Exit 0 done, 4 not comparable, 5 a named value differs."""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_ledgers as C  # noqa: E402
import top1_gap as T  # noqa: E402


def kept_gaps(a, b):
    """largest matched gap (30 frames), largest matched gap over all stored frames, set differs, order differs"""
    ia, ib = a['kept_ids'].astype(np.int64), b['kept_ids'].astype(np.int64)
    for i in (ia, ib):
        if i.shape[1] != 6 or i.min() < 0 or i.max() > 63 or (np.diff(np.sort(i, axis=1), axis=1) == 0).any():
            raise ValueError('kept numbers are not six different ones of 64')
    same = ia[:, :, None] == ib[:, None, :]
    xa, xb = (z['kept_traj'][..., :2].astype(np.float64) for z in (a, b))
    g30, gall = np.zeros(len(ia)), np.zeros(len(ia))
    for i in range(6):
        has = same[:, i].any(axis=1)
        j = same[:, i].argmax(axis=1)
        d = np.sqrt(((xa[:, i] - xb[np.arange(len(j)), j]) ** 2).sum(-1))
        g30 = np.maximum(g30, np.where(has, d[:, :30].max(axis=1), 0.0))
        gall = np.maximum(gall, np.where(has, d.max(axis=1), 0.0))
    return g30, gall, ~same.any(axis=2).all(axis=1), (ia != ib).any(axis=1)


def measure(a, b):
    e, g, ch = T.gaps(a, b)
    k30, kall, kset, korder = kept_gaps(a, b)
    eq = C.rows_equal(a, b)[1]
    p = np.abs(a['probs'].astype(np.float64) - b['probs'].astype(np.float64)).max(axis=1)
    q = np.sort(a['probs'].astype(np.float64), axis=1)
    in6 = (a['kept_ids'].astype(np.int64) == a['top1'].astype(np.int64)[:, None]).any(axis=1)
    return {'top1': e, 'kept': k30, 'kept_all_frames': kall, 'all64': g, 'top1_changed': ch, 'kept_set_changed': kset, 'kept_order_changed': korder & ~kset, 'equal': eq, 'probs': p,
            'margin': q[:, -1] - q[:, -2], 'top1_in_kept': in6}


def one(args):
    da, db, x, y = args
    a, sa = C.shard(da, x)
    b, sb = C.shard(db, y)
    if len(a['top1']) != x['n_actions'] or any(not np.array_equal(a[k], b[k]) for k in ('a_type', 'o_slot', 'i_index')) or sa['tensor_sha256'] != sb['tensor_sha256'] \
            or sa['slot_ids'] != sb['slot_ids'] or sa['cand_ids'] != sb['cand_ids']:
        raise ValueError('action keys or input tensors differ')
    return measure(a, b)


def summary(parts):
    m = {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
    r = {'windows': len(parts), 'actions': len(m['equal']), 'bitwise_equal_actions': int(m['equal'].sum()), 'top1_changes': int(m['top1_changed'].sum()),
         'top1_change_largest_margin': float(m['margin'][m['top1_changed']].max()) if m['top1_changed'].any() else None,
         'kept_set_changes': int(m['kept_set_changed'].sum()), 'kept_order_changes': int(m['kept_order_changed'].sum()), 'top1_outside_kept': int((~m['top1_in_kept']).sum()),
         'probs_max_abs': float(m['probs'].max()), 'kept_all_frames_max_mm': float(m['kept_all_frames'].max()) * 1e3}
    per = {}
    for k in ('top1', 'kept', 'all64'):
        v = m[k]
        r.update({k + '_above_0.1mm': int((v > C.INVESTIGATE).sum()), k + '_above_1mm': int((v > C.LINE).sum()), k + '_max_mm': float(v.max()) * 1e3,
                  k + '_median_mm': float(np.median(v)) * 1e3, k + '_p99.9_mm': float(np.percentile(v, 99.9)) * 1e3})
        n = np.array([int((p[k] > C.INVESTIGATE).sum()) for p in parts])
        r.update({k + '_windows_above_0.1mm': int((n > 0).sum()), k + '_largest_window_count_above_0.1mm': int(n.max())})
        per[k] = n
    un = m['top1_changed']
    r['top1_same_number_above_0.1mm'] = int((m['top1'][~un] > C.INVESTIGATE).sum())
    r['top1_same_number_above_1mm'] = int((m['top1'][~un] > C.LINE).sum())
    r['top1_same_number_max_mm'] = float(m['top1'][~un].max()) * 1e3 if (~un).any() else None
    return r, per


def run(da, db, name, out, procs):
    ha, ra = C.rows_of(da)
    hb, rb = C.rows_of(db)
    if [r['window_id'] for r in ra] != [r['window_id'] for r in rb] or not ha['model'].get('checkpoint_sha256') or ha['model']['checkpoint_sha256'] != hb['model'].get('checkpoint_sha256'):
        print('NOT_COMPARABLE windows or checkpoint differ')
        return None
    jobs = [(da, db, x, y) for x, y in zip(ra, rb)]
    with ProcessPoolExecutor(procs) as ex:
        parts = list(ex.map(one, jobs))
    r, per = summary(parts)
    r.update(name=name, checkpoint_sha256=ha['model']['checkpoint_sha256'], labels_read=False,
             a={'ledger': ha['ledger_jsonl_sha256'], 'packing': ha['packing'], 'batch': ha['batch_size'], 'device': ha['flags'].get('device_name')},
             b={'ledger': hb['ledger_jsonl_sha256'], 'packing': hb['packing'], 'batch': hb['batch_size'], 'device': hb['flags'].get('device_name')})
    above = [{'window': x['window_id'], 'n': len(p['equal']), **{k: int(per[k][i]) for k in per}} for i, (x, p) in enumerate(zip(ra, parts)) if any(per[k][i] for k in per)]
    with open(out, 'x', encoding='utf-8') as f:
        f.write(json.dumps(dict(r, windows_above=above), indent=1, sort_keys=True) + '\n')
    print('FULL ' + json.dumps(r, sort_keys=True), flush=True)
    return r


def made_up(n=8):
    g = np.random.default_rng(7)
    p = g.random((n, 64))
    p = (p / p.sum(1, keepdims=True)).astype(np.float32)
    t = g.random((n, 64, 30, 2)).astype(np.float32)
    ids = np.argsort(-p, axis=1, kind='stable')[:, :6].astype(np.int64)
    return {'probs': p, 'traj': t, 'top1': p.argmax(1), 'kept_ids': ids, 'kept_traj': np.take_along_axis(t, ids[:, :, None, None], 1)}


def selftest():
    a, ok = made_up(), {}

    def case(name, edit, want):
        b = {k: v.copy() for k, v in a.items()}
        edit(b)
        r = summary([measure(a, b)])[0]
        got = {k: r[k] for k in want}
        ok[name] = got == want
        if got != want:
            print('  got', got, 'want', want)

    def shift(b, j, q, mm):
        b['traj'][j, q, 11, 0] += mm / 1e3
        b['kept_traj'] = np.take_along_axis(b['traj'], b['kept_ids'][:, :, None, None], 1)
    zero = {'top1_changes': 0, 'kept_set_changes': 0, 'kept_order_changes': 0, 'top1_above_0.1mm': 0, 'kept_above_0.1mm': 0, 'all64_above_0.1mm': 0}
    case('equal ledgers', lambda b: None, dict(zero, bitwise_equal_actions=8))
    case('2 mm outside the kept six', lambda b: shift(b, 2, int(np.argmin(a['probs'][2])), 2), dict(zero, **{'all64_above_0.1mm': 1, 'all64_above_1mm': 1, 'bitwise_equal_actions': 7}))
    case('0.5 mm on a kept one that is not Top-1', lambda b: shift(b, 3, int(a['kept_ids'][3, 4]), .5), dict(zero, **{'kept_above_0.1mm': 1, 'kept_above_1mm': 0, 'all64_above_0.1mm': 1}))
    case('2 mm on Top-1', lambda b: shift(b, 4, int(a['top1'][4]), 2), dict(zero, **{'top1_above_0.1mm': 1, 'top1_above_1mm': 1, 'kept_above_0.1mm': 1, 'kept_above_1mm': 1, 'all64_above_0.1mm': 1, 'all64_above_1mm': 1}))

    def swap(b):
        b['kept_ids'][1, [2, 3]] = b['kept_ids'][1, [3, 2]]
        b['kept_traj'][1, [2, 3]] = b['kept_traj'][1, [3, 2]]
    case('another order of the same six is no gap', swap, dict(zero, kept_order_changes=1))

    def other(b):
        b['kept_ids'][5, 5] = int(np.argmin(a['probs'][5]))
        b['kept_traj'] = np.take_along_axis(b['traj'], b['kept_ids'][:, :, None, None], 1)
    case('another set of six', other, dict(zero, kept_set_changes=1))

    def top(b):
        b['probs'][6, a['kept_ids'][6, 1]] = 1.0
        b['top1'] = b['probs'].argmax(1)
    case('another Top-1', top, dict(zero, **{'top1_changes': 1, 'top1_above_0.1mm': 1, 'top1_same_number_above_0.1mm': 0}))
    b = {k: v.copy() for k, v in a.items()}
    b['kept_ids'][0, 1] = b['kept_ids'][0, 0]
    try:
        measure(a, b)
        ok['a number kept twice is refused'] = False
    except ValueError:
        ok['a number kept twice is refused'] = True
    for k, v in ok.items():
        print('PASS' if v else 'FAIL', 'SELFTEST', k)
    return all(ok.values())


if __name__ == '__main__':
    if not selftest():
        sys.exit(3)
    if len(sys.argv) > 1:
        da, db, name, out, procs = sys.argv[1:6]
        r = run(Path(da), Path(db), name, Path(out), int(procs))
        if r is None:
            sys.exit(4)
        bad = [k for k, v in (z.split('=', 1) for z in sys.argv[6:]) if str(r.get(k)) != v]
        print('NAMED_VALUES %d of %d hold %s' % (len(sys.argv) - 6 - len(bad), len(sys.argv) - 6, bad))
        sys.exit(5 if bad else 0)
