"""Own test of resp_run.py's two reader layers on small synthetic ledgers (research 11, 2026-12-25; PC, scratch dir).
Builds an AutoBot-like ledger dir (HEADER/INDEX/ACTION_IDENTITIES + w/*.npz) and a Wayformer-like one (F.json,
HEADER/INDEX + <window_id>.npz) in a new temporary folder, runs the generators and the shared core on them, and checks:
  A1 AutoBot keys, n, L and Top-1 rows; the core takes every window; one replacement made identical to its deletion
     is counted in eq_d.     A2-A4 must stop: stored top1 not the first maximum; actions differ from the identities
     file; a shard digest differs.
  W1 Wayformer keys, n, L, Top-1 = trajectory[a, top1, :30, :2]; whole output bytes include all 60 frames.
     W2-W3 must stop: an action kind outside S0/D/R; top1 not the first maximum.
The audit-hook guard is not exercised here (Windows paths); the 241 run's three probes exercise it before any ledger byte.
  A5 (version 02, for reader r2) INDEX actions larger than the stored rows by 14 in every window: no stop; the
     record counts {"14": 2}; keys and eq_d as in A1.
usage: python -I -B test_resp_run_02.py [break]   (break: A2s check is expected to report FAIL)"""
import hashlib
import io
import json
import os
import shutil
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import resp_run as RR
import response_core as rc

BREAK = len(sys.argv) > 1 and sys.argv[1] == 'break'
sha = lambda b: hashlib.sha256(b).hexdigest()
rng = np.random.default_rng(7)
results = []


def check(name, ok, info=''):
    results.append((name, bool(ok), info))


def npz_bytes(**arrays):
    buf = io.BytesIO()
    np.savez(buf, **arrays)
    return buf.getvalue()


def write(p, b):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'wb') as f:
        f.write(b)
    return sha(b)


def ab_window(slot_ids, cands):
    nv = sum(1 for s in slot_ids if s is not None)
    acts = [(0, -1, -1)] + [(1, o, -1) for o in range(1, nv)]
    if cands:
        acts += [(2, o, i) for o in range(1, nv) for i in range(len(cands))]
    A = len(acts)
    traj = rng.normal(size=(A, 6, 30, 2)).astype(np.float32)
    probs = rng.random((A, 6)).astype(np.float32)
    top1 = np.argmax(probs, axis=1).astype(np.int16)
    return acts, dict(traj=traj, probs=probs, top1=top1, a_type=np.array([a[0] for a in acts], np.int8),
                      o_slot=np.array([a[1] for a in acts], np.int16), i_index=np.array([a[2] for a in acts], np.int32),
                      order_traj=np.zeros((2, 6, 30, 2), np.float32), order_probs=np.zeros((2, 6), np.float32),
                      order_top1=np.zeros(2, np.int16), full_s0=np.zeros((6, 60, 5), np.float32))


def build_ab(root, mutate=None):
    d = os.path.join(root, 'ab_ledger')
    wins = [('scenA', 3, ['s0', 'a', 'b', None], []), ('scenB', 5, ['s0', 'c', 'd', 'e'], ['x', 'y'])]
    rows, idl = [], []
    for sid, sup, slots, cands in wins:
        acts, arr = ab_window(slots, cands)
        if sid == 'scenB':
            # replacement R(1, 0) made identical to D(1) in Top-1 trajectory (whole output differs: probs differ)
            j_d = acts.index((1, 1, -1)); j_r = acts.index((2, 1, 0))
            arr['traj'][j_r, arr['top1'][j_r]] = arr['traj'][j_d, arr['top1'][j_d]]
        if mutate == 'top1' and sid == 'scenB':
            arr['top1'][3] = (arr['top1'][3] + 1) % 6
        ids_acts = [list(a) for a in acts]
        if mutate == 'actions' and sid == 'scenB':
            ids_acts[-1] = [2, 3, 0]
        name = 'w/%s.npz' % sha(sid.encode())
        h = write(os.path.join(d, name), npz_bytes(**arr))
        if mutate == 'digest' and sid == 'scenA':
            h = '0' * 64
        rows.append(dict(scenario_id=sid, superset_index=sup, file=name, sha256=h,
                         actions=len(acts) + (14 if mutate == "index14" else 0)))
        idl.append(dict(scenario_id=sid, superset_index=sup, slot_ids=slots, candidate_ids=cands,
                        action_ids=ids_acts, order_slots=[1, 2]))
    hh = write(os.path.join(d, 'HEADER.json'), json.dumps(dict(seed=20261006, store='xy30', cache_index_sha256='c' * 64,
                                                                  checkpoint=dict(sha256='k' * 64))).encode())
    ih = write(os.path.join(d, 'INDEX.json'), json.dumps(rows[::-1]).encode())
    ah = write(os.path.join(d, 'ACTION_IDENTITIES.jsonl'), ''.join(json.dumps(x) + '\n' for x in idl).encode())
    return dict(dir=d, header=hh, index=ih, identities=ah)


def wf_window(slots, cands, mutate=None):
    m = sum(1 for s in slots if s is not None) - 1
    acts = [dict(kind='S0', slot=-1, candidate=-1)] + [dict(kind='D', slot=i, candidate=-1) for i in range(1, m + 1)]
    acts += [dict(kind='R', slot=i, candidate=j) for i in range(1, m + 1) for j in range(len(cands))]
    if mutate == 'kind':
        acts[1] = dict(kind='O', slot=1, candidate=-1)
    A = len(acts)
    t = rng.normal(size=(A, 6, 60, 5)).astype(np.float32)
    p = rng.random((A, 6)).astype(np.float32)
    top = np.argmax(p, axis=1).astype(np.int16)
    if mutate == 'top1':
        top[0] = (top[0] + 1) % 6
    return acts, dict(trajectory=t, probability=p, top1=top)


def build_wf(root, mutate=None):
    d = os.path.join(root, 'wf_set', 'ledger')
    rows = []
    for k, (slots, cands) in enumerate(((['t', 'a', None], []), (['t', 'a', 'b'], ['x', 'y', 'z']))):
        acts, arr = wf_window(slots, cands, mutate if k == 1 else None)
        wid = sha(('win%d' % k).encode())
        h = write(os.path.join(d, wid + '.npz'), npz_bytes(**arr))
        rows.append(dict(window_id=wid, key={'k': k}, slot_ids=slots, candidate_ids=cands, actions=acts,
                         shard_sha256=h, batches=[[0, len(acts)]], input_sha256=[], vehicle_day='v'))
    hh = write(os.path.join(d, 'HEADER.json'), json.dumps(dict(schema='cl787-ledger-v1', store='full', K=31,
                                                                  slots=32)).encode())
    ih = write(os.path.join(d, 'INDEX.json'), json.dumps(dict(header_sha256=hh, windows=rows)).encode())
    F = {'20261006': dict(path=os.path.dirname(d), header={'ledger/INDEX.json': ih, 'ledger/HEADER.json': hh},
                          model=dict(checkpoint_sha256='k' * 64))}
    return d, F


def run_ab(cfg):
    gen = RR.autobot_seed(np, cfg, 20261006)
    info = next(gen)
    out = []
    for wid, n, L, keys, top1, full in gen:
        rec, dD, dR, dup = rc.window(keys, top1, full, n, L)
        out.append((wid, n, L, keys, top1, rec))
    return info, out


def stops(fn):
    try:
        fn()
    except RR.Stop as e:
        return str(e)
    return None


root = tempfile.mkdtemp(prefix='resp_run_test_')
try:
    cfg = build_ab(os.path.join(root, 'a'))
    info, out = run_ab(cfg)
    ok = (info['windows'] == 2 and [w[0] for w in out] == ['scenA', 'scenB']
          and (out[0][1], out[0][2]) == (2, 0) and (out[1][1], out[1][2]) == (3, 2)
          and out[1][3][:4] == [('S0', -1, -1), ('D', 1, -1), ('D', 2, -1), ('D', 3, -1)]
          and out[1][3][4] == ('R', 1, 0) and out[1][5]['eq_d'] == 1 and out[1][5]['full_d'] == 0
          and out[0][5]['replacements'] == 0)
    check('A1 AutoBot keys, n, L, superset order, eq_d counted, whole output differs', ok,
          str([(w[0], w[1], w[2], w[5].get('eq_d')) for w in out]))
    cfg2 = build_ab(os.path.join(root, 'b'), 'top1')
    s = stops(lambda: run_ab(cfg2))
    check('A2 AutoBot stored top1 not the first maximum stops', (s is not None and 'first maximum' in s) != BREAK, s)
    cfg3 = build_ab(os.path.join(root, 'c'), 'actions')
    s = stops(lambda: run_ab(cfg3))
    check('A3 AutoBot actions differ from identities stops', s is not None and 'ACTION_IDENTITIES' in s, s)
    cfg4 = build_ab(os.path.join(root, 'd'), 'digest')
    s = stops(lambda: run_ab(cfg4))
    check('A4 AutoBot shard digest differs stops', s is not None and 'digest' in s, s)
    cfg5 = build_ab(os.path.join(root, 'e'), 'index14')
    s = stops(lambda: run_ab(cfg5))
    info5, out5 = (run_ab(cfg5) if s is None else (None, None))
    check('A5 INDEX actions above the stored rows: no stop, counted', s is None and info5['index_minus_rows'] == {'14': 2}
          and info5['actions'] == info5['index_actions'] - 28 and out5[1][5]['eq_d'] == 1
          and [w[0] for w in out5] == ['scenA', 'scenB'], str(s) + ' ' + (json.dumps(info5) if info5 else ''))

    def run_wf(d, F):
        RR.WF_LEDGERS[20261006] = d
        gen = RR.wayformer_seed(np, F, 20261006)
        info = next(gen)
        res = []
        for wid, n, L, keys, top1, full in gen:
            rec, dD, dR, dup = rc.window(keys, top1, full, n, L)
            res.append((wid, n, L, keys, top1, full, rec))
        return info, res

    d, F = build_wf(os.path.join(root, 'w1'))
    info, res = run_wf(d, F)
    with np.load(os.path.join(d, res[1][0] + '.npz'), allow_pickle=False) as z:
        t, top = z['trajectory'], z['top1']
    ok = (info['windows'] == 2 and (res[0][1], res[0][2]) == (1, 0) and (res[1][1], res[1][2]) == (2, 3)
          and res[1][3][-1] == ('R', 2, 2)
          and np.array_equal(res[1][4], t[np.arange(len(top)), top.astype(int), :30, :2].astype(np.float64))
          and len(res[1][5][0]) == 6 * 60 * 5 * 4 + 6 * 4)
    check('W1 Wayformer keys, n, L, Top-1 rows, whole output bytes', ok)
    d2, F2 = build_wf(os.path.join(root, 'w2'), 'kind')
    s = stops(lambda: run_wf(d2, F2))
    check('W2 Wayformer action kind outside S0/D/R stops', s is not None and 'kind' in s, s)
    d3, F3 = build_wf(os.path.join(root, 'w3'), 'top1')
    s = stops(lambda: run_wf(d3, F3))
    check('W3 Wayformer top1 not the first maximum stops', s is not None and 'first maximum' in s, s)
finally:
    shutil.rmtree(root)

for name, ok, info in results:
    print('TEST', 'PASS' if ok else 'FAIL', name, '' if ok else info)
print('TEST_RESULT', 'PASS' if all(ok for _, ok, _ in results) else 'FAIL', len(results))
