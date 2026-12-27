nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
set -eu
E=/home/thsxw/mtr_eval_118_20261212
P=$E/prod_r1
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
date -Is
APPS=$(nvidia-smi -i $CARD --query-compute-apps=pid --format=csv,noheader)
echo "GPU1_APPS [$APPS]"
test -z "$APPS"
grep -q DIAG_ALL_END $P/diag_03/RUN_DIAG.log
grep -q RUN_END $P/noise_r1/RUN.log
mkdir $P/diag_64b
cd $P/diag_64b
cp $P/diag_03/diag_map_selection_r2.py $P/diag_03/PROFILE_K6b.json $P/diag_03/PROFILE_K5.json $P/diag_03/PROFILE_K6a.json .
cat > diag_float64_r3.py <<'EOF_0'
"""Rounding or cross-row leakage?  The same actions in two batch packings, in single precision (as stored) and in double precision.
usage: python -B diag_float64_r3.py JOB.json JOB_SHA256 PROFILE.json PROFILE_SHA256 SECOND_JOB.json SECOND_SHA256 OUT.json FIXED_PER_WINDOW
Arguments as diag_map_selection_r2.py.  Label-free, one GPU, writes one JSON; judge_float64_r2.py applies PLAN_DIAG_FLOAT64_r2.md.
The model is converted after both single-precision passes of every window have run, so the first half is the unchanged evaluation model."""
import hashlib
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
sys.path.insert(0, str(HERE))
import ledger_4090_r2 as L  # noqa: E402
import compare_ledgers as C  # noqa: E402
from diag_map_selection_r2 import Selections  # noqa: E402


def gathered(key_batch_cnt, index_pair_batch, index_pair, features):
    """Key rows of every (query, slot) pair, zero where the pair is empty: (queries, slots, heads, dim)."""
    start = key_batch_cnt.long().cumsum(0) - key_batch_cnt.long()
    empty = index_pair < 0
    rows = start[index_pair_batch.long()][:, None] + index_pair.long().clamp(min=0)
    return features[rows] * (~empty)[..., None, None].to(features.dtype)


def blocks(index_pair, features):
    """Query ranges whose gathered keys stay below 2^27 numbers (1 GiB)."""
    step = max(1, (1 << 27) // (index_pair.shape[1] * features.shape[1] * features.shape[2]))
    return [slice(s, s + step) for s in range(0, len(index_pair), step)]


def pair_weight(query_batch_cnt, key_batch_cnt, index_pair_batch, index_pair, query, key):
    import torch
    return torch.cat([(query[s][:, None] * gathered(key_batch_cnt, index_pair_batch[s], index_pair[s], key)).sum(-1) for s in blocks(index_pair, key)])


def pair_value(query_batch_cnt, key_batch_cnt, index_pair_batch, index_pair, weight, value):
    import torch
    return torch.cat([(weight[s][..., None] * gathered(key_batch_cnt, index_pair_batch[s], index_pair[s], value)).sum(1) for s in blocks(index_pair, value)])


def to_double(adapter, torch):
    """Model, stored anchor points and every floating input in float64; the nearest-neighbour operator keeps float32 coordinates (it returns indices)."""
    knn = sys.modules['unitraj.models.mtr.ops.knn.knn_utils']
    original = knn.knn_batch_mlogk
    knn.knn_batch_mlogk = lambda xyz, q, *rest: original(xyz.float().contiguous(), q.float().contiguous(), *rest)
    for name in ('attention_utils', 'attention_utils_v2'):
        ops = sys.modules['unitraj.models.mtr.ops.attention.' + name]
        ops.attention_weight_computation, ops.attention_value_computation = pair_weight, pair_value
    torch.set_default_dtype(torch.float64)
    adapter.model.double()
    dec = adapter.model.motion_decoder
    dec.intention_points = {k: v.double() for k, v in dec.intention_points.items()}
    entry = adapter.entry

    def double_entry(model, batch):
        d = batch['input_dict']
        for k, v in list(d.items()):
            if torch.is_tensor(v) and v.is_floating_point():
                d[k] = v.double()
        return entry(model, batch)

    adapter.entry = double_entry


def main(v):
    job, second = L.load_job(v[0], v[1]), L.load_job(v[4], v[5])
    raw = Path(v[2]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != v[3]:
        raise SystemExit('REFUSED: profile digest')
    if any(second[k] != job[k] for k in ('seed', 'checkpoint_sha256', 'selection', 'strict', 'gpu_uuid', 'windows_jsonl_sha256')) or second['kind'] != 'ledger':
        raise SystemExit('REFUSED: the two jobs differ in more than the packing')
    profile, cert_dir, out_path, fixed = json.loads(raw), Path(second['out']), Path(v[6]), int(v[7])
    if out_path.exists():
        raise SystemExit('REFUSED: output exists')
    free, note = L.card_free(job)
    if not free:
        print('REFUSED: card busy', note)
        return 4
    sys.path.insert(0, job['r4_dir'])
    import entry_tp as E
    import torch
    np = E.np
    torch.set_num_threads(4)
    adapter, flags = L.build_adapter(E, job)
    sel = Selections(adapter.model.motion_decoder, torch)
    frow, crow = ({r['window_id']: r for r in C.rows_of(d)[1]} for d in (job['out'], cert_dir))
    over = {}
    for r in profile['over']:
        over.setdefault(r['window'], set()).add(r['row'])
    gap = lambda x, y: np.sqrt(((x.astype(np.float64) - y.astype(np.float64)) ** 2).sum(-1)).reshape(len(x), -1).max(axis=1) * 1000
    same = lambda x, y: np.logical_and.reduce([(x[k].reshape(len(x[k]), -1) == y[k].reshape(len(y[k]), -1)).all(axis=1) for k in C.KEYS])
    windows, t0 = [], time.time()
    for r in L.window_list(job):
        (meta, arrays, _), = E.load_input(Path(job['inputs_root']) / r['window_id'] / 'INPUT.json', r['input_sha256'])[1]
        actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
        n = len(actions)
        picked = sorted(over.get(r['window_id'], set()) | {k * n // fixed for k in range(fixed)})
        ca, _ = C.shard(cert_dir, crow[r['window_id']])
        where = ca['run_position'] if 'run_position' in ca else np.arange(n)
        windows.append(dict(id=r['window_id'], index=r['index'], meta=meta, arrays=arrays, actions=actions, picked=picked, places={'A': (np.arange(n), job['batch'], np.arange(n)),
                                                                                              'B': (where, second['batch'], np.argsort(where, kind='stable'))}))

    def passes(w, tag):
        places, size, of = w['places'][tag]
        groups = {}
        for t_, p in enumerate(w['picked']):
            groups.setdefault(int(places[p]) // size * size, []).append((t_, int(places[p]) % size))
        out, chosen = {f: [None] * len(w['picked']) for f in C.KEYS}, [None] * len(w['picked'])
        for s, mine in sorted(groups.items()):
            idx = [int(x) for x in of[s:s + size]]
            sel.start()
            o, *_ = L.run_rows(E, adapter, w['meta'], w['arrays'], w['actions'], idx, len(idx))
            for t_, m in mine:
                for f in C.KEYS:
                    out[f][t_] = o[f][m:m + 1]
                chosen[t_] = [x[m] for x in sel.layers]
        return {f: np.concatenate(x) for f, x in out.items()}, chosen

    def flips(a, b):
        return [sum(int((x != y).any(dim=-1).sum()) for x, y in zip(p, q)) for p, q in zip(a, b)]

    for precision in (32, 64):
        if precision == 64:
            to_double(adapter, torch)
        for w in windows:
            w[precision] = {t: passes(w, t) for t in 'AB'}
            if w[precision]['A'][0]['traj'].dtype != (np.float32 if precision == 32 else np.float64):
                raise RuntimeError('output precision')
        print(json.dumps({'event': 'pass', 'precision': precision, 'elapsed_s': round(time.time() - t0), 'peak_GiB': round(torch.cuda.max_memory_allocated() / 2 ** 30, 1)}), flush=True)
    rows = []
    for w in windows:
        fa, ca = C.shard(job['out'], frow[w['id']])[0], C.shard(cert_dir, crow[w['id']])[0]
        (a32, sa32), (b32, sb32), (a64, sa64), (b64, sb64) = w[32]['A'], w[32]['B'], w[64]['A'], w[64]['B']
        ok_a, ok_b = same(a32, {f: fa[f][w['picked']] for f in C.KEYS}), same(b32, {f: ca[f][w['picked']] for f in C.KEYS})
        g32, g64, ga, gb = gap(a32['traj'], b32['traj']), gap(a64['traj'], b64['traj']), gap(a32['traj'], a64['traj']), gap(b32['traj'], b64['traj'])
        f32, f64 = flips(sa32, sb32), flips(sa64, sb64)
        for t, p in enumerate(w['picked']):
            rows.append({'window': w['id'], 'row': int(p), 'listed_over': p in over.get(w['id'], set()), 'A_is_stored': bool(ok_a[t]), 'B_is_stored': bool(ok_b[t]), 'gap32_mm': float(g32[t]), 'gap64_mm': float(g64[t]),
                         'A32_A64_mm': float(ga[t]), 'B32_B64_mm': float(gb[t]), 'changed32': f32[t], 'changed64': f64[t], 'prob_gap64': float(np.abs(a64['probs'][t] - b64['probs'][t]).max()),
                         'same_top1_64': bool(a64['top1'][t] == b64['top1'][t])})
    out_path.write_text(json.dumps({'job_sha256': v[1], 'second_job_sha256': v[5], 'profile_sha256': v[3], 'program_sha256': L.sha_file(__file__), 'flags': flags, 'labels_read': False, 'actions': rows}, sort_keys=True, indent=1) + '\n', encoding='utf-8')
    print('DIAG64_DONE', len(rows), L.sha_file(out_path), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
EOF_0
echo '8708d533e96067e028e30fe2c176446ac9878d09c3d0078254dbfb9b132461f9  diag_float64_r3.py' | sha256sum -c
cat > judge_float64_r2.py <<'EOF_1'
"""Criteria of PLAN_DIAG_FLOAT64_r2.md on diag_float64_r2.py's output.  usage: python -B judge_float64_r2.py DIAG64.json [--selftest]"""
import copy
import json
import sys


def judge(a):
    return [('F1 single-precision passes reproduce the stored ledgers', len(a) > 0 and all(r['A_is_stored'] and r['B_is_stored'] for r in a)),
            ('F2 every listed action shows its gap again', any(r['listed_over'] for r in a) and all(r['gap32_mm'] > 0.1 for r in a if r['listed_over'])),
            ('F3 double precision: no gap above 0.001 mm', all(r['gap64_mm'] <= 0.001 for r in a)),
            ('F4 double precision: no changed map selection', all(r['changed64'] == 0 for r in a)),
            ('F5 the double model computes the same function', len(a) > 0 and all(sorted(r[k] for r in a)[len(a) // 2] <= 0.1 for k in ('A32_A64_mm', 'B32_B64_mm')))]


def main(v):
    a = json.loads(open(v[0], encoding='utf-8').read())['actions']
    res = judge(a)
    for n, ok in res:
        print('PASS' if ok else 'FAIL', n)
    top = lambda k, rows: max([r[k] for r in rows] or [0.0])
    print('FACT tested %d listed %d' % (len(a), sum(r['listed_over'] for r in a)))
    print('FACT largest gap between the packings, mm: single %.4f double %.3g' % (top('gap32_mm', a), top('gap64_mm', a)))
    print('FACT changed selections: single %d actions, double %d actions' % (sum(r['changed32'] > 0 for r in a), sum(r['changed64'] > 0 for r in a)))
    print('FACT above 1 mm in single: %d, of these with a changed selection %d' % (sum(r['gap32_mm'] > 1 for r in a), sum(r['gap32_mm'] > 1 and r['changed32'] > 0 for r in a)))
    print('FACT above 0.1 mm in single without changed selection: %d, largest %.4f mm' % (sum(r['gap32_mm'] > 0.1 and not r['changed32'] for r in a), top('gap32_mm', [r for r in a if not r['changed32']])))
    print('FACT distance of single from double, mm, largest: first packing %.4f second packing %.4f' % (top('A32_A64_mm', a), top('B32_B64_mm', a)))
    print('FACT distance of single from double, mm, median: %.4f %.4f' % tuple(sorted(r[k] for r in a)[len(a) // 2] for k in ('A32_A64_mm', 'B32_B64_mm')))
    print('FACT double: largest probability gap %.3g, Top-1 equal %s' % (top('prob_gap64', a), all(r['same_top1_64'] for r in a)))
    ok = all(x for _, x in res)
    print('VERDICT', 'cause established: single-precision rounding, amplified by map selection' if ok else 'cause NOT established')
    if '--selftest' in v:
        i = next(k for k, r in enumerate(a) if r['listed_over'])
        good, was = 0, {n[:2] for n, o in res if not o}
        for k, change in {'F1': dict(B_is_stored=False), 'F2': dict(gap32_mm=0.05), 'F3': dict(gap64_mm=0.002), 'F4': dict(changed64=1)}.items():
            b = copy.deepcopy(a)
            b[i].update(change)
            bad = {n[:2] for n, o in judge(b) if not o}
            good += k in bad and k not in was
            print('SELFTEST', k, 'refused' if k in bad and k not in was else 'NOT SHOWN', sorted(bad))
        bad = {n[:2] for n, o in judge([dict(r, A32_A64_mm=r['A32_A64_mm'] + 1) for r in a]) if not o}
        good += 'F5' in bad and 'F5' not in was
        print('SELFTEST F5', 'refused' if 'F5' in bad and 'F5' not in was else 'NOT SHOWN', sorted(bad))
        print('SELFTEST %d/5' % good)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
EOF_1
echo '85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f  judge_float64_r2.py' | sha256sum -c
cat > run.sh <<'RUN'
E=/home/thsxw/mtr_eval_118_20261212
P=$E/prod_r1
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
J=$P/jobs/checks_gpu1
sha() { awk -v n="$1" '$1==n{print $2}' $J/ORDER.txt; }
for X in "K6b gpu1_cert_off_s06 40" "K5 gpu1_formal_perm_s06 10" "K6a gpu1_formal_batch64_s06 10"; do
  set -- $X
  date -Is
  env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=$CARD \
    $PY -B -u diag_float64_r3.py $J/gpu1_formal_off_s06.json $(sha gpu1_formal_off_s06) PROFILE_$1.json $(sha256sum PROFILE_$1.json | cut -d" " -f1) $J/$2.json $(sha $2) DIAG64_$1.json $3 2>&1 | tail -n 14
  echo "JUDGE $1"
  $PY -B judge_float64_r2.py DIAG64_$1.json --selftest
  sleep 5
done
date -Is
echo DIAG64_ALL_END
RUN
setsid nohup bash run.sh > RUN.log 2>&1 < /dev/null &
echo "PID $!"
sleep 45
cat RUN.log
echo START_DONE
