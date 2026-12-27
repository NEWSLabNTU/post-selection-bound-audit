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
