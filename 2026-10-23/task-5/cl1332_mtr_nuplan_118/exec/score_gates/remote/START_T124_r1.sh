nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
set -euo pipefail
# label-free, CPU only: input checks T1, T2, T4 on the 100 speed-list windows
E=/home/thsxw/mtr_eval_118_20261212
G=$E/prod_r1/score_gates_r2
D=/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212
cd $G
mkdir t124_r1
cp gate_evidence_mtr.py t3_r1/T3_LIST.json t124_r1/
cat > t124_r1/t124_mtr.py <<'EOF_F'
"""T1, T2 and T4 of the registration (protocol v0.70 section 4, amendment B10) for MTR: input checks, CPU only, label-free, same for every seed.
All actions of the 100 speed-list windows, built by the ledger's own editor.
T1 the action "leave everything" gives the stored native input bit by bit, and the input receipt says the stored rows equal the native cache.
T2 every single deletion, with the object put back into its slot, gives the native input bit by bit.
T4 a candidate is never the target and never an object already present; after every action the identities are the right set, the target stays in slot 0,
   and every row of the tensor is the row of the identity that should be there.
usage: python -B t124_mtr.py run --r4 DIR --windows WINDOWS.jsonl --windows-sha S --inputs DIR --list T3_LIST.json --workers W --out OUT.json        python -B t124_mtr.py selftest"""
import argparse
import json
import sys
import time
from multiprocessing import get_context
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_evidence_mtr as G  # noqa: E402

F, N = G.FIELDS, G.SLOTS


def same(a, b):
    return all(a[f].dtype == b[f].dtype and a[f].shape == b[f].shape and a[f].tobytes() == b[f].tobytes() for f in F)


def identities_ok(slot_ids, cand_ids, target):
    present = [x for x in slot_ids if x is not None]
    return len(set(present)) == len(present) and len(set(cand_ids)) == len(cand_ids) and not set(cand_ids) & set(present) and slot_ids[0] == target and target not in cand_ids


def put_back(d, s0, o):
    """deletion d(o) with object o written back into slot o"""
    out = {}
    for f in F:
        x = d[f]
        out[f] = np.concatenate([x[:o], s0[f][o:o + 1], x[o:N - 1]])
    return out


def ids_after(slot_ids, cand_ids, kind, o, i):
    ids = list(slot_ids)
    if kind == 0:
        return ids
    ids = ids[:o] + ids[o + 1:]
    return ids + ([None] if kind == 1 else [cand_ids[i]])


def rows_match(batch, table, slot_ids, cand_ids, s0, cand):
    """every row of every action is the stored row of the identity that belongs there; compared through row bytes"""
    source = {x: b''.join(s0[f][k].tobytes() for f in F) for k, x in enumerate(slot_ids) if x is not None}
    source.update({x: b''.join(cand[f][k].tobytes() for f in F) for k, x in enumerate(cand_ids)})
    zero, bad = b''.join(np.zeros_like(s0[f][0]).tobytes() for f in F), 0
    for r, (kind, o, i) in enumerate(table):
        want = ids_after(slot_ids, cand_ids, kind, o, i)
        present = [x for x in want if x is not None]
        ok = len(set(present)) == len(present) and want[0] == slot_ids[0]
        for k, x in enumerate(want):
            row = b''.join(batch[f][r, k].tobytes() for f in F)
            ok = ok and (row == source[x] if x is not None else row == zero or kind == 0)
        bad += not ok
    return bad


def one(job):
    r4, inputs, row = job
    sys.path.insert(0, r4)
    import entry_tp as E
    _, windows = E.load_input(Path(inputs) / row['window_id'] / 'INPUT.json', row['input_sha256'])
    (meta, arrays, _), = windows
    s0, cand = ({f: arrays[p + f] for f in F} for p in ('s0_', 'cand_'))
    slot_ids, cand_ids = list(meta['slot_ids']), list(meta['cand_ids'])
    slot_ids += [None] * (N - len(slot_ids))
    occ = sum(x is not None for x in slot_ids) - 1
    actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
    table = [x[:3] for x in G.rows_for(occ, len(cand_ids))]
    G.need(len(actions) == len(table) == 1 + occ + occ * len(cand_ids), 'action count')
    receipt = all(bool(v) for v in row['rows_equal_cache'].values()) and row['members_equal_cache'] is True
    res = dict(window=row['window_id'], actions=len(actions), deletions=occ, replacements=occ * len(cand_ids), t1=False, t2_bad=0, t4_ids=identities_ok(slot_ids, cand_ids, meta['target_id']), t4_bad=0, receipt=receipt)
    for at in range(0, len(actions), 256):
        built = E.editor.build_actions(s0, cand, actions[at:at + 256])
        part = table[at:at + 256]
        res['t4_bad'] += rows_match(built, part, slot_ids, cand_ids, s0, cand)
        for r, (kind, o, _) in enumerate(part):
            if kind == 0:
                res['t1'] = same({f: built[f][r] for f in F}, s0)
            elif kind == 1:
                res['t2_bad'] += not same(put_back({f: built[f][r] for f in F}, s0, o), s0)
    return res


def run(a):
    t0 = time.time()
    rows = {r['window_id']: r for r in G.lines(a.windows, a.windows_sha)}
    lst = json.loads(Path(a.list).read_text(encoding='utf-8'))['windows']
    with get_context('spawn').Pool(a.workers) as pool:
        got = pool.map(one, [(a.r4, a.inputs, rows[w]) for w in lst], chunksize=1)
    doc = dict(gate='T1_T2_T4', windows=len(got), actions=sum(r['actions'] for r in got), deletions=sum(r['deletions'] for r in got), replacements=sum(r['replacements'] for r in got),
               T1_windows_equal=sum(r['t1'] for r in got), input_receipts_equal=sum(r['receipt'] for r in got), T2_not_restored=sum(r['t2_bad'] for r in got), T4_windows_ids_ok=sum(r['t4_ids'] for r in got), T4_actions_wrong=sum(r['t4_bad'] for r in got),
               program_sha256=G.sha(Path(__file__).read_bytes()), windows_sha256=a.windows_sha, seconds=round(time.time() - t0, 1), labels_read=False)
    n = doc['windows']
    doc['status'] = 'pass' if n == 100 and doc['T1_windows_equal'] == doc['input_receipts_equal'] == doc['T4_windows_ids_ok'] == n and doc['T2_not_restored'] == doc['T4_actions_wrong'] == 0 else 'fail'
    G.new_json(a.out, doc)
    print('T124', json.dumps(doc, sort_keys=True))
    return 0 if doc['status'] == 'pass' else 3


def selftest():
    rng, ok = np.random.default_rng(3), {}
    mk = lambda n: dict(obj_trajs=rng.normal(size=(n, 21, 39)).astype(np.float32), obj_trajs_mask=np.ones((n, 21), bool), obj_trajs_pos=rng.normal(size=(n, 21, 3)).astype(np.float32), obj_trajs_last_pos=rng.normal(size=(n, 3)).astype(np.float32))
    s0, cand = mk(N), mk(3)
    sid, cid = ['ego'] + ['s%d' % k for k in range(1, N)], ['c0', 'c1', 'c2']
    pool = {f: np.concatenate([s0[f], cand[f], np.zeros_like(cand[f][:1])]) for f in F}
    rows = list(G.rows_for(N - 1, 3))
    table, built = [x[:3] for x in rows], {f: pool[f][np.array([x[3] for x in rows])] for f in F}
    ok['right actions pass'] = rows_match(built, table, sid, cid, s0, cand) == 0
    ok['deletion plus write-back restores the input'] = all(same(put_back({f: built[f][o] for f in F}, s0, o), s0) for o in range(1, N))
    ok['write-back into the wrong slot is seen'] = not same(put_back({f: built[f][5] for f in F}, s0, 6), s0)
    wrong = {f: v.copy() for f, v in built.items()}
    k = table.index((2, 4, 1))
    wrong['obj_trajs_last_pos'][k, 31, 0] += 1
    ok['one changed number is seen'] = rows_match(wrong, table, sid, cid, s0, cand) == 1
    swapped = {f: v.copy() for f, v in built.items()}
    for f in F:
        swapped[f][k, [3, 4]] = built[f][k, [4, 3]]
    ok['two swapped objects are seen'] = rows_match(swapped, table, sid, cid, s0, cand) == 1
    ok['identities pass'] = identities_ok(sid, cid, 'ego')
    ok['candidate already present is seen'] = not identities_ok(sid, ['c0', 's3', 'c2'], 'ego')
    ok['candidate equal to the target is seen'] = not identities_ok(sid, ['c0', 'ego', 'c2'], 'ego')
    ok['target not in slot 0 is seen'] = not identities_ok(['s1', 'ego'] + sid[2:], cid, 'ego')
    for name, v in ok.items():
        print('PASS' if v else 'FAIL', name)
    print('T124_SELFTEST', 'PASS' if all(ok.values()) else 'FAIL', sum(map(bool, ok.values())), 'of', len(ok))
    return 0 if all(ok.values()) else 3


def main():
    if sys.argv[1:] == ['selftest']:
        return selftest()
    p = argparse.ArgumentParser()
    p.add_argument('what', choices=('run',))
    for k in ('r4', 'windows', 'windows-sha', 'inputs', 'list', 'out'):
        p.add_argument('--' + k, required=True)
    p.add_argument('--workers', type=int, default=4)
    return run(p.parse_args())


if __name__ == '__main__':
    sys.exit(main())
EOF_F
cd t124_r1
PY=/home/thsxw/cl820/cl823/venv/bin/python
CUDA_VISIBLE_DEVICES= $PY -B t124_mtr.py selftest | tail -n 1
env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 HOME=$E/home TMPDIR=$E/tmp PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$E/prod_r1/tools \
  setsid nohup $PY -B t124_mtr.py run --r4 $E/tree/label_free_entry/throughput --windows $D/WINDOWS.jsonl --windows-sha 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 --inputs $D/windows --list T3_LIST.json --workers 4 --out T124.json > run.txt 2> run.err < /dev/null &
for n in $(seq 1 14); do sleep 5; if grep -q "^T124 " run.txt; then break; fi; done
cat run.txt; tail -n 6 run.err
echo T124_DONE
