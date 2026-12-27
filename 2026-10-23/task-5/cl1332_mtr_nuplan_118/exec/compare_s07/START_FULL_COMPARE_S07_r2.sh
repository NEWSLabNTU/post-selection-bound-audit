nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# seed 07, formal against certificate over all actions, label-free, CPU only.  Test on the three stored check pairs first, then a waiter for the certificate.
set -euo pipefail
umask 077
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
D=$P/full_compare_s07
date -Is
[ "$(hostname)" = newslab-118-server ]
nproc; free -g | sed -n 2p
test ! -e $D
mkdir $D
cd $D
cat > compare_ledgers.py <<'EOF_A'
"""Compare two MTR ledgers of the same windows action by action, or read an originals ledger.  CPU, numpy only, no labels.
usage: python -B compare_ledgers.py pair A_DIR B_DIR OUT.json NAME
       python -B compare_ledgers.py originals DIR OUT.json NAME
pair: both LEDGER.jsonl digests are checked against the headers, every shard against its listed digest; window order, action keys and input
tensor digests must be equal, else the pair is refused (exit 4).  Reported per pair (supplement CL1017-21 section 1): actions whose five
outputs (traj, probs, kept_ids, kept_traj, top1) are all bitwise equal, the largest absolute difference, top-1 changes with their probability
margins, actions above the 0.1 mm investigation line and the 1 mm line (64 query trajectories, 30 frames).  Exit 0 when comparable."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

KEYS = ('traj', 'probs', 'kept_ids', 'kept_traj', 'top1')
INVESTIGATE, LINE = 1e-4, 1e-3


def rows_of(d):
    d = Path(d)
    header = json.loads((d / 'HEADER.json').read_text(encoding='utf-8'))
    data = (d / 'LEDGER.jsonl').read_bytes()
    rows = [json.loads(x) for x in data.decode('utf-8').splitlines()]
    if hashlib.sha256(data).hexdigest() != header['ledger_jsonl_sha256'] or [r['window_id'] for r in rows] != header['window_order']:
        raise ValueError('ledger list differs from its header: %s' % d)
    return header, rows


def shard(d, row):
    data = (Path(d) / row['file']).read_bytes()
    if hashlib.sha256(data).hexdigest() != row['sha256']:
        raise ValueError('shard digest: %s' % row['file'])
    import io
    with np.load(io.BytesIO(data), allow_pickle=False) as z:
        a = {k: z[k] for k in z.files if k != 'side_json'}
        side = json.loads(bytes(z['side_json']).decode('utf-8'))
    return a, side


def xy_gap(a, b):
    return np.sqrt(((a.astype(np.float64) - b.astype(np.float64)) ** 2).sum(-1)).reshape(len(a), -1).max(axis=1)


def rows_equal(a, b):
    n = len(a['top1'])
    per = {k: (a[k].reshape(n, -1) == b[k].reshape(n, -1)).all(axis=1) if a[k].shape == b[k].shape and a[k].dtype == b[k].dtype else np.zeros(n, dtype=bool) for k in KEYS}
    return per, np.logical_and.reduce([per[k] for k in KEYS])


def blank():
    return {'actions': 0, 'bitwise_equal_actions': 0, 'per_field_equal': dict.fromkeys(KEYS, 0), 'max_abs': {'traj': 0.0, 'kept_traj': 0.0, 'probs': 0.0}, 'max_xy_gap_m': 0.0,
            'top1_changes': 0, 'kept_set_changes': 0, 'above_0.1mm': 0, 'above_1mm': 0, 'top1_change_margins': []}


def add(t, a, b, tag):
    per, eq = rows_equal(a, b)
    n = len(eq)
    t['actions'] += n
    t['bitwise_equal_actions'] += int(eq.sum())
    for k in KEYS:
        t['per_field_equal'][k] += int(per[k].sum())
    for k in ('traj', 'kept_traj', 'probs'):
        t['max_abs'][k] = max(t['max_abs'][k], float(np.abs(a[k].astype(np.float64) - b[k].astype(np.float64)).max()))
    gap = xy_gap(a['traj'], b['traj'])
    t['max_xy_gap_m'] = max(t['max_xy_gap_m'], float(gap.max()))
    t['above_0.1mm'] += int((gap > INVESTIGATE).sum())
    t['above_1mm'] += int((gap > LINE).sum())
    t['kept_set_changes'] += int((np.sort(a['kept_ids'], axis=1) != np.sort(b['kept_ids'], axis=1)).any(axis=1).sum())
    for j in np.flatnonzero(a['top1'] != b['top1']):
        p = np.sort(a['probs'][j].astype(np.float64))
        t['top1_changes'] += 1
        if len(t['top1_change_margins']) < 2000:
            t['top1_change_margins'].append({'window': tag, 'action': int(j), 'margin': float(p[-1] - p[-2])})
    return eq


def pair(da, db, name):
    ha, ra = rows_of(da)
    hb, rb = rows_of(db)
    if [r['window_id'] for r in ra] != [r['window_id'] for r in rb] or ha['model'].get('checkpoint_sha256') != hb['model'].get('checkpoint_sha256'):
        return {'pair': name, 'comparable': False, 'reason': 'windows or checkpoint differ'}
    t = blank()
    differing = []
    for x, y in zip(ra, rb):
        a, sa = shard(da, x)
        b, sb = shard(db, y)
        if any(not np.array_equal(a[k], b[k]) for k in ('a_type', 'o_slot', 'i_index')) or sa['tensor_sha256'] != sb['tensor_sha256'] or sa['slot_ids'] != sb['slot_ids'] or sa['cand_ids'] != sb['cand_ids']:
            return {'pair': name, 'comparable': False, 'reason': 'action keys or input tensors differ in window %s' % x['window_id']}
        eq = add(t, a, b, x['window_id'])
        if not eq.all():
            differing.append({'window': x['window_id'], 'differing_actions': int((~eq).sum()), 'of': len(eq)})
    return dict(t, pair=name, comparable=True, windows=len(ra), windows_differing=len(differing), differing=differing[:200], all_equal=t['bitwise_equal_actions'] == t['actions'],
                a={'dir': str(da), 'ledger': ha['ledger_jsonl_sha256'], 'strict': ha['strict_determinism'], 'order': ha['order'], 'batch': ha['batch_size'], 'device': ha['flags'].get('device_name')},
                b={'dir': str(db), 'ledger': hb['ledger_jsonl_sha256'], 'strict': hb['strict_determinism'], 'order': hb['order'], 'batch': hb['batch_size'], 'device': hb['flags'].get('device_name')})


def originals(d, name):
    h, rows = rows_of(d)
    out = {}
    for tag, j in (('alone_vs_first_in_natural_batch', 1), ('alone_vs_last_in_batch', 2)):
        out[tag] = blank()
    out['first_vs_last_in_batch'] = blank()
    for r in rows:
        a, _ = shard(d, r)
        pick = lambda j: {k: a[k][j:j + 1] for k in KEYS}
        add(out['alone_vs_first_in_natural_batch'], pick(0), pick(1), r['window_id'])
        add(out['alone_vs_last_in_batch'], pick(0), pick(2), r['window_id'])
        add(out['first_vs_last_in_batch'], pick(1), pick(2), r['window_id'])
    return dict(pair=name, comparable=True, windows=len(rows), comparisons=out, ledger=h['ledger_jsonl_sha256'], strict=h['strict_determinism'])


def main(v):
    res = pair(Path(v[1]), Path(v[2]), v[4]) if v[0] == 'pair' else originals(Path(v[1]), v[3])
    Path(v[3] if v[0] == 'pair' else v[2]).write_text(json.dumps(res, indent=1, sort_keys=True) + '\n', encoding='utf-8')
    brief = {k: w for k, w in res.items() if k not in ('top1_change_margins', 'differing')}
    if 'comparisons' in brief:
        brief['comparisons'] = {k: {q: w for q, w in x.items() if q != 'top1_change_margins'} for k, x in brief['comparisons'].items()}
    print('CMP ' + json.dumps(brief, sort_keys=True))
    return 0 if res['comparable'] else 4


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
EOF_A
cat > top1_gap.py <<'EOF_B'
"""Supplement CL1017-27 section 1 item 2: per-action gap of the Top-1 trajectory (30 scoring frames, xy) between two stored ledgers.  CPU, no labels.
usage: python -B top1_gap.py OUT.json NAME:pair:DIR_A:DIR_B ... NAME:originals:DIR     (no arguments: self-test)
Top-1 of each pass is recomputed from its stored 64 probabilities (highest value, lowest index at a tie, design section 10.3 item 2) and must equal the
stored one.  e(a) is the largest distance over the 30 frames between the Top-1 trajectories of the two passes, each with its own Top-1.
Reported: actions above 0.1 mm, above 1 mm, the largest; and the largest 64-trajectory gap, which must equal the one of compare_ledgers.py."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_ledgers as C  # noqa: E402


def top1_xy(a):
    p = a['probs'].astype(np.float64)
    t = p.argmax(axis=1)
    if p.shape[1] != 64 or a['traj'].shape[1:] != (64, 30, 2) or not np.array_equal(t, a['top1'].astype(np.int64)):
        raise ValueError('stored Top-1 or shapes differ from the rule')
    return a['traj'].astype(np.float64)[np.arange(len(t)), t], t


def gaps(a, b):
    xa, ta = top1_xy(a)
    xb, tb = top1_xy(b)
    return np.sqrt(((xa - xb) ** 2).sum(-1)).max(axis=1), C.xy_gap(a['traj'], b['traj']), ta != tb


def report(name, parts, windows):
    e, g, ch = (np.concatenate([p[k] for p in parts]) for k in range(3))
    return {'name': name, 'windows': windows, 'actions': len(e), 'top1_above_0.1mm': int((e > C.INVESTIGATE).sum()), 'top1_above_1mm': int((e > C.LINE).sum()), 'top1_max_mm': float(e.max()) * 1e3,
            'top1_median_mm': float(np.median(e)) * 1e3, 'top1_changes': int(ch.sum()), 'all64_above_0.1mm': int((g > C.INVESTIGATE).sum()), 'all64_above_1mm': int((g > C.LINE).sum()), 'all64_max_mm': float(g.max()) * 1e3}


def one(spec):
    name, kind, *dirs = spec.split(':')
    ha, ra = C.rows_of(dirs[0])
    if kind == 'pair':
        hb, rb = C.rows_of(dirs[1])
        if ha['window_order'] != hb['window_order']:
            raise ValueError('windows differ')
        parts = []
        for x, y in zip(ra, rb):
            a, sa = C.shard(dirs[0], x)
            b, sb = C.shard(dirs[1], y)
            if any(not np.array_equal(a[k], b[k]) for k in ('a_type', 'o_slot', 'i_index')) or sa['tensor_sha256'] != sb['tensor_sha256']:
                raise ValueError('actions differ')
            parts.append(gaps(a, b))
        return [report(name, parts, len(ra))]
    rows = {'alone_vs_first': (0, 1), 'alone_vs_last': (0, 2), 'first_vs_last': (1, 2)}
    parts = {k: [] for k in rows}
    for x in ra:
        a, _ = C.shard(dirs[0], x)
        for k, (i, j) in rows.items():
            parts[k].append(gaps(*({f: a[f][q:q + 1] for f in C.KEYS} for q in (i, j))))
    return [report('%s_%s' % (name, k), v, len(ra)) for k, v in parts.items()]


def selftest():
    r = np.random.default_rng(7)
    p = r.random((5, 64)).astype(np.float32)
    a = {'probs': p, 'traj': r.random((5, 64, 30, 2)).astype(np.float32), 'top1': p.argmax(1)}
    cp = lambda: {k: v.copy() for k, v in a.items()}
    res = {}
    e, g, ch = gaps(a, cp())
    res['equal ledgers give zero'] = not e.any() and not g.any() and not ch.any()
    b = cp()
    other = (b['top1'][2] + 1) % 64
    b['traj'][2, other, 7, 0] += 0.002
    e, g, ch = gaps(a, b)
    res['a change outside Top-1 is seen only over 64'] = not e.any() and int((g > C.LINE).sum()) == 1
    b = cp()
    b['traj'][3, b['top1'][3], 29, 1] += 0.0005
    e, g, ch = gaps(a, b)
    res['a 0.5 mm change of Top-1 in the last frame counts above 0.1 mm, not above 1 mm'] = int((e > C.INVESTIGATE).sum()) == 1 and not (e > C.LINE).any() and e.argmax() == 3
    b = cp()
    b['probs'][1, (b['top1'][1] + 5) % 64] = 2.0
    b['top1'] = b['probs'].argmax(1)
    e, g, ch = gaps(a, b)
    res['a changed Top-1 compares two different trajectories'] = ch.tolist() == [False, True, False, False, False] and e[1] > 0.01 and not g.any()
    b = cp()
    b['top1'][0] = (b['top1'][0] + 1) % 64
    try:
        gaps(a, b)
        res['a stored Top-1 against the rule is refused'] = False
    except ValueError:
        res['a stored Top-1 against the rule is refused'] = True
    for k, v in res.items():
        print('PASS' if v else 'FAIL', 'SELFTEST', k)
    return all(res.values())


if __name__ == '__main__':
    if not selftest():
        sys.exit(3)
    if len(sys.argv) > 1:
        out = [x for spec in sys.argv[2:] for x in one(spec)]
        Path(sys.argv[1]).write_text(json.dumps(out, indent=1, sort_keys=True) + '\n', encoding='utf-8')
        for x in out:
            print('TOP1 ' + json.dumps(x, sort_keys=True))
        print('TOP1_ALL_END')
EOF_B
cat > full_compare_r2.py <<'EOF_C'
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
EOF_C
printf '%s  %s\n' 8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d compare_ledgers.py f08e0d197af12bcc7c15649537c78da030792837e617a65798ae0cde5e08fff8 top1_gap.py 0e9b8e4b93d6f7694f2b54e40f37d25f9a540b6db6815934117244c128c6913b full_compare_r2.py > SUMS.txt
sha256sum -c SUMS.txt
cat > run_full_s07.sh <<'EOF_D'
# waits for the read-back of the certificate ledger, then compares the two production ledgers once; CPU only
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd $P/full_compare_s07 || exit 2
for i in $(seq 1 5760); do grep -q 'prod_certificate_s07 \(READBACK_EXIT\|NOT_READ_BACK\)' $P/log/prod_s07_gpu1/readback.log && break; sleep 30; done
if grep -q 'prod_certificate_s07 READBACK_EXIT 0$' $P/log/prod_s07_gpu1/readback.log; then
  echo "$(date -Is) full start"
  nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B full_compare_r2.py $L/prod_formal_s07 $L/prod_certificate_s07 formal_vs_certificate_s07 FULL_formal_vs_certificate_s07.json 6 windows=2915 actions=2563170 labels_read=False
  echo "$(date -Is) FULL_EXIT $?"
else
  echo "$(date -Is) FULL_NOT_RUN"
fi
EOF_D
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
PY="nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B full_compare_r2.py"
$PY $O/gpu1_formal_off_s07 $O/gpu1_cert_off_s07 K6b TEST_K6b.json 4 windows=32 actions=18832 bitwise_equal_actions=0 all64_above_0.1mm=1020 all64_above_1mm=21 top1_changes=0 kept_set_changes=0
$PY $O/gpu1_formal_off_s07 $O/gpu1_formal_perm_s07 K5 TEST_K5.json 4 windows=32 actions=18832 bitwise_equal_actions=17180 all64_above_0.1mm=1 all64_above_1mm=1 top1_changes=0 kept_set_changes=0 | grep -v SELFTEST
$PY $O/gpu1_formal_off_s07 $O/gpu1_formal_batch64_s07 K6a TEST_K6a.json 4 windows=32 actions=18832 bitwise_equal_actions=687 all64_above_0.1mm=47 all64_above_1mm=16 top1_changes=0 kept_set_changes=0 | grep -v SELFTEST
date -Is
tail -n 1 TEST_K6b.json > /dev/null
setsid nohup bash run_full_s07.sh > run_full_s07.log 2>&1 < /dev/null &
echo "WAITER_PID $!"
sleep 2
cat run_full_s07.log
echo START_DONE
