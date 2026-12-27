"""Which actions the double-precision cause run over two complete MTR ledgers tests.  CPU, label-free, read-only on both ledgers.
usage: python -B plan_cause.py FULL.json A_DIR B_DIR OUT_DIR PROCS EXPECTED_LISTED TARGET_PART_S     (no arguments: self-test on made-up arrays)
Written before anything was counted (supplement 01 section 2):
 listed      every action whose largest gap over the 64 trajectories and 30 frames is above 1 mm; the count must equal FULL.json and EXPECTED_LISTED.
 companions  (a) every action that changes Top-1 without being listed;
             (b) in every batch of the formal ledger that holds a listed or changed action: with u the rows of that batch that are neither listed nor changed
                 and L the number of listed actions there (at least 1), c = min(len(u), m * L) rows u[k * len(u) // c], k = 0 .. c-1.
                 m is the smallest whole number from 2 on with which (a) and (b) together are at least twice the listed; no m up to 128: exit 6.
 margin      every action that changes Top-1: the formal ledger's margin between its two highest probabilities is at most twice the largest change
             of that action's 64 probabilities (Amendment 03 r10 section 3); else exit 7.
The windows read are those FULL.json lists as having any gap above 0.1 mm; the 0.1 mm count and the number of Top-1 changes must equal FULL.json (exit 5).
Output: PLAN.json, one PART_nn.json per part (windows are never split), ORDER.txt.  Nothing is written if a condition fails."""
import hashlib
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_ledgers as C  # noqa: E402

SIZE = 128
COST = {'batch128_s': 0.75 + 2.8, 'single_s': 0.30 + 0.57, 'load_s': 60}          # seconds, both precisions; from the K6b, K5 and K6a runs of seed 07 on the shared card
sha = lambda b: hashlib.sha256(b).hexdigest()


def look(a, b):
    """gaps in mm, changed rows, their margin and largest probability change"""
    g = C.xy_gap(a['traj'], b['traj'])
    ch = a['top1'] != b['top1']
    pa, pb = a['probs'].astype(np.float64), b['probs'].astype(np.float64)
    top = np.sort(pa, axis=1)
    rows = np.flatnonzero(ch)
    return {'n': len(g), 'above_0.1mm': int((g > C.INVESTIGATE).sum()), 'listed': [int(j) for j in np.flatnonzero(g > C.LINE)], 'gap_mm': g * 1e3, 'changed': [int(j) for j in rows],
            'margin': [float(top[j, -1] - top[j, -2]) for j in rows], 'dp': [float(np.abs(pa[j] - pb[j]).max()) for j in rows], 'top1': [[int(a['top1'][j]), int(b['top1'][j])] for j in rows]}


def one(z):
    da, db, x, y = z
    a, sa = C.shard(da, x)
    b, sb = C.shard(db, y)
    if any(not np.array_equal(a[k], b[k]) for k in ('a_type', 'o_slot', 'i_index')) or sa['tensor_sha256'] != sb['tensor_sha256'] or 'run_position' in a or 'run_position' in b:
        raise ValueError('action keys, input tensors or order differ')
    if sa['batches'] != [min(SIZE, len(a['top1']) - s) for s in range(0, len(a['top1']), SIZE)] or sb['batches'] != [1] * len(b['top1']):
        raise ValueError('batches are not those of the two registered packings')
    return dict(look(a, b), window=x['window_id'])


def beside(w, m):
    """companions of kind (b) of one window"""
    listed, changed, out = set(w['listed']), set(w['changed']), []
    for s in sorted({j // SIZE * SIZE for j in listed | changed}):
        u = [j for j in range(s, min(s + SIZE, w['n'])) if j not in listed and j not in changed]
        c = min(len(u), m * max(1, sum(s <= j < s + SIZE for j in listed)))
        out += [u[k * len(u) // c] for k in range(c)]
    return out


def choose(ws):
    listed = sum(len(w['listed']) for w in ws)
    extra = sum(len(set(w['changed']) - set(w['listed'])) for w in ws)
    for m in range(2, 129):
        b = [beside(w, m) for w in ws]
        if extra + sum(map(len, b)) >= 2 * listed:
            return m, b
    return None, None


def margins(ws):
    return [dict(window=w['window'], row=j, margin=x, largest_p_change=y, top1=t, gap_mm=float(w['gap_mm'][j]), listed=j in w['listed'], holds=x <= 2 * y)
            for w in ws for j, x, y, t in zip(w['changed'], w['margin'], w['dp'], w['top1'])]


def seconds(w, comp):
    rows = set(w['listed']) | set(w['changed']) | set(comp)
    return COST['batch128_s'] * sum(min(SIZE, w['n'] - s) / SIZE for s in {j // SIZE * SIZE for j in rows}) + COST['single_s'] * len(rows)


def selftest():
    ok = {}
    r = np.random.default_rng(5)
    p = r.random((300, 64))
    p = (p / p.sum(1, keepdims=True)).astype(np.float32)
    a = {'probs': p, 'traj': r.random((300, 64, 30, 2)).astype(np.float32), 'top1': p.argmax(1)}
    b = {k: v.copy() for k, v in a.items()}
    for j in (3, 7, 290):
        b['traj'][j, 9, 4, 0] += .005
    b['traj'][50, 9, 4, 0] += .0004
    q = int(np.argsort(-p[200])[1])
    d = p[200].max() - p[200, q]
    b['probs'][200, q] += d
    b['probs'][200, p[200].argmax()] -= d / 2
    b['top1'] = b['probs'].argmax(1)
    w = dict(look(a, b), window='w')
    ok['listed, 0.1 mm and changed rows'] = w['listed'] == [3, 7, 290] and w['above_0.1mm'] == 4 and w['changed'] == [200]
    m, c = choose([w])
    ok['companions: every tested batch, none listed or changed, at least twice the listed'] = m == 2 and {j // 128 for j in c[0]} == {0, 1, 2} and len(c[0]) == 4 + 2 + 2 and not set(c[0]) & {3, 7, 290, 200} and len(set(c[0])) == 8
    ok['companions spread over the batch at a fixed interval'] = c[0][:4] == [[j for j in range(128) if j not in (3, 7)][k * 126 // 4] for k in range(4)]
    ok['margin rule holds for a consistent change'] = margins([w])[0]['holds']
    ok['must fail: margin above twice the largest change'] = not margins([dict(w, dp=[w['margin'][0] / 2.01])])[0]['holds']
    full = dict(w, listed=list(range(300)), changed=[])
    ok['must fail: no companions left'] = choose([full])[0] is None
    crowded = [dict(w, listed=list(range(100)), changed=[], n=128), dict(w, listed=[5], changed=[], n=128), dict(w, listed=[6], changed=[], n=128)]
    m, c = choose(crowded)
    ok['a crowded batch raises m for all batches'] = m > 2 and sum(map(len, c)) >= 204 and len(c[0]) == 28
    for k, v in ok.items():
        print('PASS' if v else 'FAIL', 'SELFTEST', k)
    return all(ok.values())


def main(v):
    raw = Path(v[0]).read_bytes()
    full, da, db, out, procs, want, target = json.loads(raw), Path(v[1]), Path(v[2]), Path(v[3]), int(v[4]), int(v[5]), float(v[6])
    if (out / 'PLAN.json').exists():
        raise SystemExit('REFUSED: a plan exists')
    (ha, ra), (hb, rb) = C.rows_of(da), C.rows_of(db)
    if ha['ledger_jsonl_sha256'] != full['a']['ledger'] or hb['ledger_jsonl_sha256'] != full['b']['ledger'] or (ha['batch_size'], hb['batch_size']) != (SIZE, 1):
        raise SystemExit('REFUSED: not the ledgers of the full comparison')
    names = {x['window'] for x in full['windows_above']}
    with ProcessPoolExecutor(procs) as ex:
        ws = list(ex.map(one, [(da, db, x, y) for x, y in zip(ra, rb) if x['window_id'] in names], chunksize=4))
    got = {'windows_read': len(ws), 'all64_above_1mm': sum(len(w['listed']) for w in ws), 'all64_above_0.1mm': sum(w['above_0.1mm'] for w in ws), 'top1_changes': sum(len(w['changed']) for w in ws),
           'all64_max_mm': max(float(w['gap_mm'].max()) for w in ws)}
    exp = dict({k: full[k] for k in got if k in full}, windows_read=len(names))
    print('COUNT %s' % ('EQUAL' if got == exp and got['all64_above_1mm'] == want else 'DIFFERS'), json.dumps({'got': got, 'full': exp, 'expected_listed': want}, sort_keys=True), flush=True)
    if got != exp or got['all64_above_1mm'] != want:
        return 5
    ms = margins(ws)
    for z in ms:
        print('MARGIN %s %s' % ('HOLDS' if z['holds'] else 'FAILS', json.dumps(z, sort_keys=True)))
    print('MARGIN_RULE %d of %d changed actions hold' % (sum(z['holds'] for z in ms), len(ms)))
    if not all(z['holds'] for z in ms):
        return 7
    ws = [w for w in ws if w['listed'] or w['changed']]
    m, comp = choose(ws)
    if m is None:
        print('NO_COMPANIONS')
        return 6
    parts, now, cost = [], [], 0.0
    first = sorted(range(len(ws)), key=lambda i: (not (ws[i]['listed'] and set(ws[i]['changed']) & set(ws[i]['listed'])), seconds(ws[i], comp[i])))[0]     # a small first part: a changed and listed action if there is one
    for i in [first] + [i for i in range(len(ws)) if i != first]:
        now.append(i)
        cost += seconds(ws[i], comp[i])
        if cost + COST['load_s'] >= target or i == first:
            parts.append((now, cost))
            now, cost = [], 0.0
    if now:
        parts.append((now, cost))
    order, rows = [], lambda idx, f: [dict(window=ws[i]['window'], row=int(j), gap_mm=float(ws[i]['gap_mm'][j])) for i in idx for j in sorted(f(i))]
    over = lambda i: ws[i]['listed']
    near = lambda i: (set(ws[i]['changed']) - set(ws[i]['listed'])) | set(comp[i])
    every = range(len(ws))
    n_over, n_near = len(rows(every, over)), len(rows(every, near))
    if n_over != want or n_near < 2 * n_over or n_near != sum(len(near(i)) for i in every):
        raise SystemExit('the plan breaks its own rule')
    batches = sum(len({j // SIZE for j in set(over(i)) | near(i)}) for i in every)
    for k, (idx, c) in enumerate(parts):
        data = (json.dumps({'over': rows(idx, over), 'companions': rows(idx, near)}, indent=1, sort_keys=True) + '\n').encode()
        (out / ('PART_%02d.json' % k)).write_bytes(data)
        order.append('PART_%02d %s %d %d %d' % (k, sha(data), len(rows(idx, over)), len(rows(idx, near)), round(c + COST['load_s'])))
    (out / 'ORDER.txt').write_bytes(('\n'.join(order) + '\n').encode())
    total = sum(c + COST['load_s'] for _, c in parts)
    plan = {'full_sha256': sha(raw), 'a': str(da), 'b': str(db), 'listed': n_over, 'companions': n_near, 'multiplier': m, 'changed': ms, 'windows': len(ws), 'batches_of_the_formal_ledger': batches, 'single_forwards': n_over + n_near,
            'estimated_s': round(total), 'cost_basis': COST, 'over': rows(every, over), 'near': rows(every, near), 'parts': order, 'program_sha256': sha(Path(__file__).read_bytes()), 'labels_read': False}
    (out / 'PLAN.json').write_text(json.dumps(plan, indent=1, sort_keys=True) + '\n', encoding='utf-8')
    print('PLAN ' + json.dumps({k: plan[k] for k in ('listed', 'companions', 'multiplier', 'windows', 'batches_of_the_formal_ledger', 'single_forwards', 'estimated_s')}, sort_keys=True), 'parts', len(parts), 'sha256', sha((out / 'PLAN.json').read_bytes()))
    return 0


if __name__ == '__main__':
    if not selftest():
        sys.exit(3)
    if len(sys.argv) > 1:
        sys.exit(main(sys.argv[1:]))
#