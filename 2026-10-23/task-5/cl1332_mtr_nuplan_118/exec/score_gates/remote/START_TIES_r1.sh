nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# label-free: replacements with equal stored Top-1 predictions, both formal ledgers.  CPU only; starts after the RANK runs so that the lab drive is not shared.
set -euo pipefail
umask 077
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
W=$G/ties_r1
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
test ! -e $W
mkdir $W
cd $W
cat > ties_mtr.py <<'EOF_T'
"""Label-free exposure to a rule that stops a whole read on tied positive gains: which windows hold two replacements with the same stored prediction?
Equal Top-1 trajectories give equal errors for every label.  A tie with the unchanged input has gain zero, so it can never be a positive tie.
usage: python -B ties_mtr.py LEDGER_DIR LEDGER_JSONL_SHA WORKERS OUT.json [LIMIT]      python -B ties_mtr.py selftest"""
import hashlib
import json
import sys
import time
from multiprocessing import get_context
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True


def groups(kind, slot, top_traj, tensor):
    """Sizes of groups of replacements with one Top-1 trajectory that differs from the native one."""
    native = top_traj[0].tobytes()
    seen, inputs = {}, {}
    for j in np.flatnonzero(kind == 2):
        b = top_traj[j].tobytes()
        seen.setdefault(b, []).append(int(j))
        inputs.setdefault(tensor[j], []).append(int(j))
    as_native = len(seen.pop(native, []))
    tied = [v for v in seen.values() if len(v) > 1]
    same_input = sum(len(v) - 1 for v in inputs.values() if len(v) > 1)
    by_input = sum(1 for v in tied if len({tensor[j] for j in v}) == 1)
    same_slot = sum(1 for v in tied if len({int(slot[j]) for j in v}) < len(v))
    return dict(replacements=int((kind == 2).sum()), as_native=as_native, tied_groups=len(tied), tied_actions=sum(map(len, tied)), groups_same_input=by_input, groups_same_slot=same_slot, repeated_inputs=same_input)


def one(a):
    path, wid = a
    with np.load(path, allow_pickle=False) as z:
        kind, slot, top, kept_ids, kept = z['a_type'], z['o_slot'], z['top1'].reshape(-1), z['kept_ids'], z['kept_traj']
        side = json.loads(bytes(z['side_json']).decode('utf-8'))
    where = (kept_ids == top[:, None])
    if side['window_id'] != wid or not (where.sum(1) == 1).all():
        raise ValueError('window or kept queries')
    return wid, groups(kind, slot, kept[np.arange(len(top)), where.argmax(1)], side['tensor_sha256'])


def selftest():
    t = np.arange(6 * 4, dtype=np.float32).reshape(6, 4)
    k, s = np.array([0, 1, 2, 2, 2, 2]), np.array([-1, 1, 1, 1, 2, 2])
    names = list('abcdef')
    free = groups(k, s, t, names)
    u = t.copy(); u[4] = u[3]
    tie = groups(k, s, u, names)
    v = t.copy(); v[3] = v[4] = v[0]
    zero = groups(k, s, v, names)
    ok = free['tied_groups'] == 0 and tie['tied_groups'] == 1 and tie['tied_actions'] == 2 and zero['tied_groups'] == 0 and zero['as_native'] == 2
    print('TIES_SELFTEST', 'PASS' if ok else 'FAIL', free, tie, zero)
    return 0 if ok else 3


def main(v):
    if v == ['selftest']:
        return selftest()
    t0, root = time.time(), Path(v[0])
    raw = (root / 'LEDGER.jsonl').read_bytes()
    if hashlib.sha256(raw).hexdigest() != v[1]:
        raise SystemExit('REFUSED: ledger list digest')
    rows = [json.loads(x) for x in raw.decode('utf-8').splitlines()][:int(v[4]) if len(v) > 4 else None]
    with get_context('fork').Pool(int(v[2])) as pool:
        got = list(pool.imap_unordered(one, [(root / r['file'], r['window_id']) for r in rows], chunksize=4))
    keys = list(got[0][1])
    tied = sorted(((w, d) for w, d in got if d['tied_groups']), key=lambda x: -x[1]['tied_actions'])
    out = dict(windows=len(got), totals={k: sum(d[k] for _, d in got) for k in keys}, windows_with_replacements=sum(d['replacements'] > 0 for _, d in got), windows_with_ties=len(tied),
               windows_with_repeated_inputs=sum(d['repeated_inputs'] > 0 for _, d in got), tied=[dict(window=w, **d) for w, d in tied], ledger_jsonl_sha256=v[1],
               program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), seconds=round(time.time() - t0, 1), labels_read=False)
    with open(v[3], 'x', encoding='utf-8') as f:
        f.write(json.dumps(out, sort_keys=True, indent=1) + '\n')
    print('TIES', json.dumps(dict(out, tied=len(tied)), sort_keys=True), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
EOF_T
echo "9ff73d4160801a5e3efdbc9d1a221e383f973020ed6df8937f28cc8abd7d39d9  ties_mtr.py" | sha256sum -c --quiet && echo PACKAGE_OK
env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 $PY -B ties_mtr.py selftest
cat > chain_ties.sh <<'EOF_C'
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
until grep -q "rank 06 rc" $1/chain.log && grep -q "rank 07 rc" $1/chain.log; do sleep 10; done
echo "$(date -Is) ties start"
$2 -B ties_mtr.py $3/prod_formal_s06 ed2d0e906540879b453f2f38730cbbe1483909988a154afd9efa12f5cdc57d10 10 ties_s06.json > ties_s06.out 2> ties_s06.err &
$2 -B ties_mtr.py $3/prod_formal_s07 3041d2afab8b45cd68b08a0a21fe61919736062f63debda9fdc9aed239b28c15 10 ties_s07.json > ties_s07.out 2> ties_s07.err &
wait
echo "$(date -Is) $(tail -n 1 ties_s06.out) $(tail -n 1 ties_s06.err)"
echo "$(date -Is) $(tail -n 1 ties_s07.out) $(tail -n 1 ties_s07.err)"
echo "$(date -Is) TIES_END"
EOF_C
setsid nohup nice -n 15 bash chain_ties.sh $G $PY $L > chain.log 2>&1 < /dev/null &
echo "CHAIN_PID $!"
