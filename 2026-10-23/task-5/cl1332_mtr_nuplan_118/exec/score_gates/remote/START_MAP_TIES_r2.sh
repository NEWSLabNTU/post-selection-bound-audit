nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# label-free, CPU only: count of the map ties in the MTR development inputs, all 2,915 windows
set -euo pipefail
umask 077
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
W=$G/map_ties_r2
I=/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
test ! -e $W
mkdir $W
cd $W
cat > map_ties.py <<'EOF_T'
"""Inventory of the map ties of the MTR nuPlan development inputs, all windows, no label.  Rules M1-M5 of ACCEPTANCE_PLAN_MAP_TIES_r2.md.
A  neighbouring rows of the stored map whose selection key is equal.  MTR takes get_manually_split_map_data (base_dataset.py 903-916): the key is the distance of the polyline centre to (30, 0),
   computed before the move to the target frame, so the stored centres give it back up to rounding; equal and equal-within-1e-6 are both counted
B  encoder: tokens whose 7th and 8th nearest tokens are equally far, for every action of every window (S0, deletions, replacements)
C  decoder, fixed collection: the 256th and 257th polyline are equally far from (30, 0)
D  decoder, moving collection: polylines whose centres coincide are equally far from every predicted point
usage: python -B map_ties.py run --windows WINDOWS.jsonl --windows-sha S --inputs DIR --orders B10_ORDERS.json --orders-sha S --geo-digest S --out DIR --workers W [--limit N]
       python -B map_ties.py selftest"""
import argparse
import json
import sys
import time
from collections import Counter
from multiprocessing import get_context
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_evidence_mtr as G  # noqa: E402

need = G.need
K, NEAR, BASE, OFFSET = 7, 1e-6, 256, (30.0, 0.0)


def map_keys(center):
    d = center[:, :2].astype(np.float64) - np.array(OFFSET)
    return np.hypot(d[:, 0], d[:, 1])


def stored_groups(keys, polylines, mask, center, near):
    """runs of neighbouring stored rows with the same key: (size, True when the rows are the same bytes)"""
    out, start, n = [], 0, len(keys)
    for i in range(1, n + 1):
        if i == n or not (abs(keys[i] - keys[i - 1]) <= NEAR * keys[i] if near else keys[i] == keys[i - 1]):
            if i - start > 1:
                same = all(a[j].tobytes() == a[start].tobytes() for a in (polylines, mask, center) for j in range(start + 1, i))
                out.append((i - start, same))
            start = i
    return out


def square_distances(a, b):
    a, b = a.astype(np.float64), b.astype(np.float64)
    return ((a[:, None] - b[None]) ** 2).sum(-1)


def is_near(d7, d8):
    return d8 - d7 <= NEAR * np.maximum(d7, 1e-30)


def brute(xyz):
    """7th and 8th smallest distance of every token, the plain way"""
    s = np.sort(square_distances(xyz, xyz), axis=1)
    return s[:, K - 1], s[:, K]


def add_one(b, x):
    """b: eight smallest values per row, ascending; x: one more value per row and candidate.  Returns the new 7th and 8th smallest."""
    b5, b6, b7 = (b[:, j, None] for j in (K - 2, K - 1, K))
    return np.where(x >= b6, b6, np.maximum(x, b5)), np.where(x >= b7, b7, np.maximum(x, b6))


def encoder_counts(s0_pos, s0_used, cand_pos, cand_used, map_pos):
    """per action in ledger order: tokens, rows with an exact tie, rows with a tie within single precision, exact ties among map rows"""
    n0, L, M = len(s0_pos), len(cand_pos), len(map_pos)
    need(s0_used[0], 'the target has no history')
    allpos = np.concatenate([s0_pos, cand_pos, map_pos])
    D = square_distances(allpos, allpos)
    objs, cands, maps = np.arange(n0), n0 + np.arange(L), n0 + L + np.arange(M)
    use0, usec = objs[s0_used], cand_used
    m8 = np.sort(np.partition(D[:, maps], K, axis=1)[:, :K + 1], axis=1) if M > K else None
    need(m8 is not None, 'fewer than eight polylines')

    def eight(cols):
        return np.sort(np.concatenate([m8, D[:, cols]], axis=1), axis=1)[:, :K + 1]

    def count(d7, d8, rows):
        e, n = d7[rows] == d8[rows], is_near(d7[rows], d8[rows])
        return [len(rows), int(e.sum()), int(n.sum()), int(e[-M:].sum())]
    b = eight(use0)
    out = [count(b[:, K - 1], b[:, K], np.concatenate([use0, maps]))]
    n_occ = n0 - 1
    dels, reps = [], []
    for o in range(1, n_occ + 1):
        left = use0[use0 != o]
        rows = np.concatenate([left, maps])
        b = eight(left)
        dels.append(count(b[:, K - 1], b[:, K], rows))
        if not L:
            continue
        d7, d8 = add_one(b, D[:, cands])
        e, n = d7 == d8, is_near(d7, d8)
        own = np.arange(L)
        tot = np.stack([np.full(L, len(rows) + 1), e[rows].sum(0) + e[cands, own], n[rows].sum(0) + n[cands, own], e[maps].sum(0)], 1).tolist()
        reps.extend(tot[i] if usec[i] else dels[-1] for i in range(L))              # a candidate without a valid frame is no token
    return out + dels + reps


def tokens_of(s0_pos, s0_used, cand_pos, cand_used, map_pos, n_occ, q):
    """token positions of action q, built row by row as in the ledger"""
    L = len(cand_pos)
    rows = next(r for j, r in enumerate(G.rows_for(n_occ, L)) if j == q)[3]
    pos = np.concatenate([s0_pos, np.zeros((G.SLOTS - len(s0_pos), 3), np.float32), cand_pos, np.zeros((1, 3), np.float32)])
    used = np.concatenate([s0_used, np.zeros(G.SLOTS - len(s0_used), bool), cand_used, [False]])
    rows = np.asarray(rows)
    return np.concatenate([pos[rows][used[rows]], map_pos])


def one(a):
    row, inputs, listed, check = a
    d = Path(inputs) / row['window_id']
    raw = (d / 'INPUT.json').read_bytes()
    need(G.sha(raw) == row['input_sha256'], 'input manifest digest')
    item, = json.loads(raw)['windows']
    data = (d / item['file']).read_bytes()
    need(G.sha(data) == item['sha256'] == row['history_sha256'], 'history digest')
    import io
    with np.load(io.BytesIO(data), allow_pickle=False) as z:
        a = {k: z[k] for k in ('s0_obj_trajs_mask', 's0_obj_trajs_last_pos', 'cand_obj_trajs_mask', 'cand_obj_trajs_last_pos', 'w_map_polylines', 'w_map_polylines_mask', 'w_map_polylines_center')}
    meta = item['meta']
    n_occ, L = sum(x is not None for x in meta['slot_ids']) - 1, len(meta['cand_ids'])
    s0_used, cand_used = a['s0_obj_trajs_mask'].any(1), a['cand_obj_trajs_mask'].any(1)
    need(not s0_used[n_occ + 1:].any() and len(cand_used) == L, 'occupied slots are not a prefix')
    s0 = a['s0_obj_trajs_last_pos'][:n_occ + 1], s0_used[:n_occ + 1]
    cand = a['cand_obj_trajs_last_pos'], cand_used
    pts, mask, center = a['w_map_polylines'], a['w_map_polylines_mask'], a['w_map_polylines_center']
    ok = mask.any(1)
    need(ok.all() or not ok[int(ok.sum()):].any(), 'padding between the polylines')
    keys = map_keys(center[ok])
    groups, close = (stored_groups(keys, pts[ok], mask[ok], center[ok], near) for near in (False, True))
    mp = center[ok]
    per = encoder_counts(*s0, *cand, mp)
    need(len(per) == 1 + n_occ + n_occ * L, 'action count')
    if check:                                                       # the short way against the plain way, on real tokens
        for q in sorted({0, 1, len(per) // 2, len(per) - 1}):
            if q < len(per):
                x = tokens_of(*s0, *cand, mp, n_occ, q)
                d7, d8 = brute(x)
                need([len(x), int((d7 == d8).sum()), int(is_near(d7, d8).sum()), int((d7 == d8)[-len(mp):].sum())] == per[q], 'the two ways of counting differ')
    f = np.sort(np.linalg.norm(center[ok][:, :2].astype(np.float32) - np.float32(OFFSET), axis=-1))
    _, c = np.unique(center[ok][:, :2], axis=0, return_counts=True)
    p = np.array(per)
    kind = np.r_[0, np.full(n_occ, 1), np.full(n_occ * L, 2)]
    return dict(window=row['window_id'], polylines=int(ok.sum()), actions=len(per), full=bool(ok.all()), inversion_m=float(max(0.0, (keys[:-1] - keys[1:]).max())), groups=groups, close=close,
                base_exact=bool(len(f) > BASE and f[BASE - 1] == f[BASE]), base_near=bool(len(f) > BASE and f[BASE] - f[BASE - 1] <= NEAR * f[BASE - 1]), same_centre_groups=int((c > 1).sum()), same_centre_rows=int(c[c > 1].sum()),
                s0=per[0], rows=int(p[:, 0].sum()), rows_exact=int(p[:, 1].sum()), rows_near=int(p[:, 2].sum()), rows_exact_map=int(p[:, 3].sum()),
                with_exact=[int((p[kind == k, 1] > 0).sum()) for k in range(3)], with_near=[int((p[kind == k, 2] > 0).sum()) for k in range(3)], of_kind=[int((kind == k).sum()) for k in range(3)], max_exact=int(p[:, 1].max()),
                checked=bool(check), listed=[[q, *per[q][:2]] for q in listed])


def run(a):
    t0, out = time.time(), Path(a.out)
    rows = G.lines(a.windows, a.windows_sha)
    raw = Path(a.orders).read_bytes()
    need(G.sha(raw) == a.orders_sha, 'order list digest')
    listed = json.loads(raw)['production']['actions']
    out.mkdir()
    todo = rows[:a.limit or None]
    with get_context('spawn').Pool(a.workers) as pool, (out / 'WINDOWS_TIES.jsonl').open('x', encoding='utf-8') as f:
        res = []
        for i, r in enumerate(pool.imap(one, [(r, a.inputs, listed.get(r['window_id'], []), k % 20 == 0) for k, r in enumerate(todo)], chunksize=4)):
            res.append(r)
            f.write(json.dumps(r, sort_keys=True) + '\n')
            if i % 500 == 0:
                print('PROGRESS', i, round(time.time() - t0), flush=True)
    text = '\n'.join('%s %d %d %d' % (w, q, t, e) for w, q, t, e in sorted((r['window'], *x) for r in res for x in r['listed']))
    total = lambda k: sum(r[k] for r in res)
    def runs(k):
        size = Counter(n for r in res for n, same in r[k] if not same)
        return dict(windows=sum(bool(r[k]) for r in res), groups=sum(len(r[k]) for r in res), windows_that_change_input=sum(any(not s for _, s in r[k]) for r in res), groups_that_change_input=sum(size.values()), sizes={str(n): v for n, v in sorted(size.items())})
    facts = dict(windows=len(res), actions=total('actions'), polylines=total('polylines'), windows_with_all_768_rows=total('full'), largest_inversion_m=max(r['inversion_m'] for r in res), windows_with_inversion=sum(r['inversion_m'] > 0 for r in res),
                 A=dict(exact=runs('groups'), near=runs('close')),
                 B=dict(windows_exact_s0=sum(r['s0'][1] > 0 for r in res), windows_exact_any=sum(sum(r['with_exact']) > 0 for r in res), windows_near_any=sum(sum(r['with_near']) > 0 for r in res),
                        actions_exact=sum(sum(r['with_exact']) for r in res), actions_near=sum(sum(r['with_near']) for r in res), actions_exact_by_kind=[sum(r['with_exact'][k] for r in res) for k in range(3)], actions_by_kind=[sum(r['of_kind'][k] for r in res) for k in range(3)],
                        rows=total('rows'), rows_exact=total('rows_exact'), rows_near=total('rows_near'), rows_exact_map=total('rows_exact_map'), max_rows_exact_in_one_action=max(r['max_exact'] for r in res)),
                 C=dict(windows_exact=total('base_exact'), windows_near=total('base_near')), D=dict(windows=sum(r['same_centre_groups'] > 0 for r in res), groups=total('same_centre_groups'), rows=total('same_centre_rows')))
    rules = dict(M1=len({r['window'] for r in res}) == len(res) == len(rows) == 2915 and facts['actions'] == 2563170, M2=total('checked') == len(range(0, len(todo), 20)), M3=G.sha(text.encode()) == a.geo_digest, M4=facts['largest_inversion_m'] <= 1e-3, M5=sum(len(r['listed']) for r in res) == 3200)
    doc = dict(gate='MAP_TIES', rules=rules, status='pass' if all(rules.values()) else 'fail', facts=facts, listed_actions=text.count('\n') + 1, listed_digest=G.sha(text.encode()), seconds=round(time.time() - t0, 1), workers=a.workers, windows_jsonl_sha256=a.windows_sha,
               per_window_sha256=G.sha((out / 'WINDOWS_TIES.jsonl').read_bytes()), program_sha256=G.sha(Path(__file__).read_bytes()), labels_read=False)
    G.new_json(out / 'SUMMARY.json', doc)
    print('MAP_TIES', json.dumps(doc, sort_keys=True), flush=True)
    return 0 if doc['status'] == 'pass' else 3


def selftest():
    ok, rng = {}, np.random.default_rng(3)
    grid = np.array([[x, y, 0] for x in range(8) for y in range(9)], np.float32)
    for name, mp in (('grid map', grid), ('random map', rng.normal(size=(60, 3)).astype(np.float32) * 20)):
        s0 = np.concatenate([np.zeros((1, 3)), rng.integers(0, 8, (31, 3)) * [1, 1, 0]]).astype(np.float32)
        if 'random' in name:                                        # integer places may coincide, and coinciding objects are ties
            s0[1:] = rng.normal(size=(31, 3)) * 20
        used = np.ones(32, bool)
        used[[4, 17]] = False
        cand = (rng.integers(0, 9, (5, 3)) * [1, 1, 0] if 'grid' in name else rng.normal(size=(5, 3)) * 20).astype(np.float32)
        cu = np.array([1, 1, 0, 1, 1], bool)
        per = encoder_counts(s0, used, cand, cu, mp)
        want = []
        for q in range(len(per)):
            x = tokens_of(s0, used, cand, cu, mp, 31, q)
            d7, d8 = brute(x)
            want.append([len(x), int((d7 == d8).sum()), int(is_near(d7, d8).sum()), int((d7 == d8)[-len(mp):].sum())])
        ok[name + ': short way equals plain way on all %d actions' % len(per)] = per == want and len(per) == 1 + 31 + 155
        ok[name + ': ties ' + ('found' if 'grid' in name else 'absent')] = (sum(p[3] for p in per) > 0) == ('grid' in name)
    b = brute(grid)
    moved = grid.copy()
    moved[:, 0] += np.arange(len(grid)) * 1e-2
    ok['a moved grid has fewer ties'] = (lambda c: (c[0] == c[1]).sum())(brute(moved)) < (b[0] == b[1]).sum()
    tiny = np.array([[0, 0, 0]] + [[i, 0, 0] for i in range(1, 7)] + [[7, 0, 0], [0, 7 * (1 + 2e-7), 0]] + [[90 + 9 * i, 50, 0] for i in range(4)], np.float32)
    d7, d8 = (v[0] for v in brute(np.delete(tiny, 1, 0)))
    ok['a tie only within single precision is near, not exact'] = d7 != d8 and bool(is_near(d7, d8))
    pts, mask = np.zeros((5, 20, 29), np.float32), np.ones((5, 20), bool)
    c = np.array([[31, 0, 0], [29, 0, 0], [30, 1 + 1e-7, 0], [40, 0, 0], [30, 90, 0]], np.float32)
    pts[:, :, 0] = np.arange(5)[:, None]
    k = map_keys(c)
    ok['two polylines at the same distance form one group that changes the input'] = stored_groups(k, pts, mask, c, False) == [(2, False)]
    ok['a third one within single precision joins only the near group'] = stored_groups(k, pts, mask, c, True) == [(3, False)]
    pts[1], c[1] = pts[0], c[0]
    ok['identical rows are kept apart'] = stored_groups(map_keys(c), pts, mask, c, False) == [(2, True)]
    ok['a wrong offset would show as an inversion of metres'] = (lambda q: (q[:-1] - q[1:]).max())(np.hypot(*np.array([[30, 1.0], [30, 2], [5, 30], [70, 5]]).T)) > 1
    for name, v in ok.items():
        print('PASS' if v else 'FAIL', name)
    print('MAP_TIES_SELFTEST', 'PASS' if all(ok.values()) else 'FAIL', sum(map(bool, ok.values())), 'of', len(ok))
    return 0 if all(ok.values()) else 3


def main():
    p = argparse.ArgumentParser()
    p.add_argument('what', choices=('run', 'selftest'))
    for k in ('windows', 'windows-sha', 'inputs', 'orders', 'orders-sha', 'geo-digest', 'out'):
        p.add_argument('--' + k)
    for k in ('workers', 'limit'):
        p.add_argument('--' + k, type=int, default=0)
    a = p.parse_args()
    return selftest() if a.what == 'selftest' else run(a)


if __name__ == '__main__':
    sys.exit(main())
EOF_T
cp $G/gate_evidence_mtr.py .
echo "a4680485b5be19154338a848613e47757c316ad8b391ee48276b38ba0a29621d  map_ties.py" | sha256sum -c --quiet && echo "15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5  gate_evidence_mtr.py" | sha256sum -c --quiet && echo PACKAGE_OK
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
$PY -B map_ties.py selftest | tail -n 1
setsid nohup nice -n 19 $PY -B map_ties.py run --windows $I/WINDOWS.jsonl --windows-sha 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 --inputs $I/windows --orders $G/B10_ORDERS.json \
  --orders-sha f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6 --geo-digest 0b95b39f9e753f0ea2e3fb1941a5120da8beafc65cd24ab5cebbb7f1927db034 --out $W/out --workers 8 > run.out 2> run.err < /dev/null &
echo "RUN_PID $!"
sleep 25
tail -n 2 run.out; tail -n 3 run.err
echo START_END
