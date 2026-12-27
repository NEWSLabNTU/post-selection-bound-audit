"""Full read-back of one finished ledger from the lab drive.  CPU, numpy only, no labels.
usage: python -B readback_ledger.py DIR JOB_SHA256[,JOB_SHA256] WINDOWS.jsonl WINDOWS_SHA256 EXPECTED_WINDOWS EXPECTED_ACTIONS OUT.json      (one argument: self-test on that ledger)
Every shard is read and its digest compared with LEDGER.jsonl, that list with HEADER.json.  Windows: those of the registered list in its order (N1 and N1b:
the replaceable ones).  Per action: shapes, finite values, 64 probabilities that sum to one within 1e-6, stored Top-1 equal to the rule of design section 10.3
item 2 (highest probability, lowest index at a tie), the kept six equal to the stored trajectories of their indices, no action key twice."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

import compare_ledgers as C


def problems(a, side, n):
    out = []
    p, t = a['probs'].astype(np.float64), a['traj']
    if len(p) != n or p.shape != (n, 64) or t.shape != (n, 64, 30, 2) or a['kept_ids'].shape != (n, 6) or a['kept_traj'].shape[:2] != (n, 6):
        return ['shapes']
    if not (np.isfinite(p).all() and np.isfinite(t).all() and np.isfinite(a['kept_traj']).all()):
        out.append('values not finite')
    if np.abs(p.sum(1) - 1).max() > 1e-6:
        out.append('probabilities do not sum to one')
    if not np.array_equal(p.argmax(1), a['top1'].astype(np.int64)):
        out.append('Top-1 differs from the rule')
    if not np.array_equal(np.take_along_axis(t, a['kept_ids'].astype(np.int64)[:, :, None, None], 1), a['kept_traj'][:, :, :30, :2]):
        out.append('kept six differ from the stored trajectories')
    if len(set(zip(a['a_type'].tolist(), a['o_slot'].tolist(), a['i_index'].tolist()))) != n:
        out.append('action keys repeat')
    if len(side['tensor_sha256']) != n or sum(side['batches']) != n:
        out.append('side record')
    return out


def full(d, job_sha, listing, listing_sha, windows, actions):

    raw = Path(listing).read_bytes()
    if hashlib.sha256(raw).hexdigest() != listing_sha:
        return {'pass': False, 'problems': ['window list digest']}
    h, rows = C.rows_of(d)
    order = [json.loads(x) for x in raw.decode('utf-8').splitlines()]
    noise = h.get('noise') or {}
    want = [r['window_id'] for r in order if r['n_candidates'] or noise.get('method') not in ('N1', 'N1b')]
    bad, total, worst = [], 0, 0.0
    if h['job_sha256'] not in job_sha.split(',') or hashlib.sha256(Path(d, 'JOB.json').read_bytes()).hexdigest() != h['job_sha256']:
        bad.append('job digest')
    if [r['window_id'] for r in rows] != want or len(want) != windows:
        bad.append('windows differ from the registered list')
    for r in rows:
        try:
            a, side = C.shard(d, r)
            q = problems(a, side, r['n_actions'])
        except (OSError, ValueError, KeyError) as e:
            q = [type(e).__name__ + ': ' + str(e)[:200]]
            a = None
        if a is not None:
            worst = max(worst, float(np.abs(a['probs'].astype(np.float64).sum(1) - 1).max()))
        total += r['n_actions']
        bad += ['%s: %s' % (r['window_id'], x) for x in q]
    if total != actions:
        bad.append('actions %d, expected %d' % (total, actions))
    return {'pass': not bad, 'problems': bad[:200], 'n_problems': len(bad), 'windows': len(rows), 'actions': total, 'ledger_jsonl_sha256': h['ledger_jsonl_sha256'], 'job_sha256': h['job_sha256'],
            'largest_probability_sum_error': worst, 'packing': h['packing'], 'noise': noise, 'checkpoint_sha256': h['model'].get('checkpoint_sha256'), 'device': h['flags'].get('device_name')}


def selftest(d):
    h, rows = C.rows_of(d)
    a, side = C.shard(d, rows[0])
    n, ok = rows[0]['n_actions'], {}
    ok['a stored window has no problem'] = problems(a, side, n) == []

    def change(key, at, value, want):
        b = {k: v.copy() for k, v in a.items()}
        b[key][at] = value(b[key][at])
        ok[want] = want in problems(b, side, n)
    change('probs', (0, 5), lambda x: x + 1e-3, 'probabilities do not sum to one')
    change('top1', 0, lambda x: (x + 1) % 64, 'Top-1 differs from the rule')
    change('kept_traj', (0, 2, 3, 0), lambda x: x + 1e-3, 'kept six differ from the stored trajectories')
    change('traj', (0, 63, 0, 0), lambda x: np.nan, 'values not finite')
    b = {k: v.copy() for k, v in a.items()}
    b['i_index'][1], b['o_slot'][1], b['a_type'][1] = b['i_index'][0], b['o_slot'][0], b['a_type'][0]
    ok['action keys repeat'] = 'action keys repeat' in problems(b, side, n)
    ok['one action too few is seen'] = problems(a, side, n + 1) == ['shapes']
    for k, v in ok.items():
        print('PASS' if v else 'FAIL', 'SELFTEST', k)
    return all(ok.values())


if __name__ == '__main__':
    if len(sys.argv) == 2:
        sys.exit(0 if selftest(sys.argv[1]) else 1)
    d, job_sha, listing, listing_sha, windows, actions, out = sys.argv[1:]
    r = full(d, job_sha, listing, listing_sha, int(windows), int(actions))
    with open(out, 'x', encoding='utf-8') as f:
        f.write(json.dumps(r, indent=1, sort_keys=True) + '\n')
    print(('READBACK PASS ' if r['pass'] else 'READBACK FAIL ') + json.dumps(dict(r, problems=r['problems'][:5]), sort_keys=True))
    sys.exit(0 if r['pass'] else 1)
