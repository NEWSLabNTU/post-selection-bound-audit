"""Which actions change Top-1 between two MTR ledgers, and which keep it but move more than 1 mm.  Label-free, CPU, read-only on both ledgers.
usage: python -B detail_top1.py FULL.json A_DIR B_DIR PROCS     (no arguments: self-test on made-up arrays)
Reads only the windows that FULL.json lists with a Top-1 gap above 0.1 mm.  The counts found are compared with FULL.json; exit 5 if one differs."""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_ledgers as C  # noqa: E402
import full_compare_r2 as F  # noqa: E402
import top1_gap as T  # noqa: E402


def look(a, b, tag):
    e, g, ch = T.gaps(a, b)
    pa, pb = a['probs'].astype(np.float64), b['probs'].astype(np.float64)
    dp = np.abs(pa - pb).max(axis=1)
    listed = []
    for j in np.flatnonzero(ch | (e > C.LINE)):
        x, y = int(a['top1'][j]), int(b['top1'][j])
        d = np.sqrt(((a['traj'][j].astype(np.float64) - b['traj'][j].astype(np.float64)) ** 2).sum(-1)).max(axis=1) * 1e3
        listed.append({'window': tag, 'action': int(j), 'key': [int(a[k][j]) for k in ('a_type', 'o_slot', 'i_index') if k in a], 'changed': bool(ch[j]), 'top1': [x, y], 'gap_mm': float(e[j]) * 1e3,
                       'first_number_moved_mm': float(d[x]), 'second_number_moved_mm': float(d[y]), 'largest_of_64_mm': float(d.max()), 'p_formal': [pa[j, x], pa[j, y]], 'p_certificate': [pb[j, x], pb[j, y]],
                       'margin': [float(np.diff(np.sort(q[j])[-2:])[0]) for q in (pa, pb)], 'largest_p_change': float(dp[j])})
    k = int(dp.argmax())
    return {'listed': listed, 'top1_above_0.1mm': int((e > C.INVESTIGATE).sum()), 'top1_above_1mm': int((e > C.LINE).sum()), 'changes': int(ch.sum()),
            'p': (float(dp[k]), tag, k, bool(ch[k]), float(g[k]) * 1e3), 'p_above_0.01': int((dp > .01).sum())}


def one(z):
    da, db, x, y = z
    a, sa = C.shard(da, x)
    b, sb = C.shard(db, y)
    if any(not np.array_equal(a[k], b[k]) for k in ('a_type', 'o_slot', 'i_index')) or sa['tensor_sha256'] != sb['tensor_sha256']:
        raise ValueError('action keys or input tensors differ')
    return look(a, b, x['window_id'])


def selftest():
    a, ok = F.made_up(), {}
    cp = lambda: {k: v.copy() for k, v in a.items()}
    r = look(a, cp(), 'w')
    ok['equal ledgers list nothing'] = r['listed'] == [] and r['changes'] == 0 and r['p'][0] == 0
    b = cp()
    n = int(a['kept_ids'][6, 1])
    b['probs'][6, n] = 1.0
    b['top1'] = b['probs'].argmax(1)
    r = look(a, b, 'w')
    z = r['listed'][0]
    m = np.sort(a['probs'][6].astype(np.float64))
    ok['a changed Top-1 is listed with its numbers and margin'] = len(r['listed']) == 1 and z['action'] == 6 and z['changed'] and z['top1'] == [int(a['top1'][6]), n] and z['margin'][0] == m[-1] - m[-2] and z['largest_of_64_mm'] == 0 and r['p'][2] == 6
    b = cp()
    b['traj'][4, a['top1'][4], 11, 0] += .002
    z = look(a, b, 'w')['listed']
    ok['2 mm on an unchanged Top-1 is listed as not changed'] = len(z) == 1 and z[0]['action'] == 4 and not z[0]['changed'] and abs(z[0]['gap_mm'] - 2) < .01
    for k, v in ok.items():
        print('PASS' if v else 'FAIL', 'SELFTEST', k)
    return all(ok.values())


if __name__ == '__main__':
    if not selftest():
        sys.exit(3)
    if len(sys.argv) > 1:
        full, da, db, procs = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')), Path(sys.argv[2]), Path(sys.argv[3]), int(sys.argv[4])
        want = {x['window'] for x in full['windows_above'] if x['top1']}
        (ha, ra), (hb, rb) = C.rows_of(da), C.rows_of(db)
        if ha['ledger_jsonl_sha256'] != full['a']['ledger'] or hb['ledger_jsonl_sha256'] != full['b']['ledger']:
            sys.exit('not the ledgers of the full comparison')
        with ProcessPoolExecutor(procs) as ex:
            parts = list(ex.map(one, [(da, db, x, y) for x, y in zip(ra, rb) if x['window_id'] in want]))
        for z in sorted((z for p in parts for z in p['listed']), key=lambda z: (not z['changed'], -z['gap_mm'])):
            print('ACTION ' + json.dumps(z, sort_keys=True))
        got = {'windows': len(parts), 'top1_changes': sum(p['changes'] for p in parts), 'top1_above_0.1mm': sum(p['top1_above_0.1mm'] for p in parts), 'top1_above_1mm': sum(p['top1_above_1mm'] for p in parts)}
        exp = dict({k: full[k] for k in got}, windows=full['top1_windows_above_0.1mm'])
        q = max(p['p'] for p in parts)
        print('LARGEST_P_CHANGE ' + json.dumps({'in_these_windows': q[0], 'window': q[1], 'action': q[2], 'top1_changed': q[3], 'largest_of_64_mm': q[4], 'all_windows': full['probs_max_abs'], 'actions_above_0.01_here': sum(p['p_above_0.01'] for p in parts)}, sort_keys=True))
        print('DETAIL %s %s' % (full['name'], 'AGREES_WITH_FULL' if got == exp else 'DIFFERS_FROM_FULL'), json.dumps({'got': got, 'full': exp}, sort_keys=True))
        sys.exit(0 if got == exp else 5)
