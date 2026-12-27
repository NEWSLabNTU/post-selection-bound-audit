nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
# cause run over the full comparison, supplement 01: seed 07 on GPU1, seed 06 on GPU0.  Label-free; the stored ledgers are read only.  Sent once.
set -euo pipefail
umask 077
date -Is
[ "$(hostname)" = newslab-118-server ]
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
cd $P
for s in s07 s06; do test ! -e cause_full_$s; done
[ "$(df --output=avail -k $P | tail -n 1)" -ge 41943040 ]
sha256sum -c <<'EOF_S'
9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79  tools/ledger_4090_s07_pc.py
6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e  tools/ledger_4090_r2.py
3f224d99df2f6b10178ba8bfbe8f082d0bbfe2d69f1a7848dbea46d61a1d7bad  full_compare_s07/FULL_formal_vs_certificate_s07.json
668aa599e9bb14d193f81d37b5a0141c9518c69080da8b0723e65c28954399b2  full_compare_s06/FULL_formal_vs_certificate_s06.json
50e1d4a540c62f3efedb7b61d405c7c508af8a1dde0666dd649c1e49900ed363  jobs/prod_s07_gpu1/prod_formal_s07.json
954689da35c6b21d8a906576afb8ad49fa3d57a058928d5ee5c50ca7b35cdcf2  jobs/prod_s07_gpu1/prod_certificate_s07.json
3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f  jobs/checks_gpu1_s07_w2/gpu1_formal_off_s07.json
5b5df7aa1ac101d9fccd70902bf6077ca9667d07002c58bf151417bdb75e8f06  jobs/prod_s06_gpu1/prod_formal_s06.json
357fd910a195f742b03536760add5edfcdb741e07edb708bf57c0925d76423ed  jobs/prod_s06_gpu1/prod_certificate_s06.json
e97e71a24837aa6597d56de0d0a8d81598c0ccf25d25256d68d94f062b09d18c  jobs/checks_gpu0/gpu0_formal_off_s06.json
EOF_S
mkdir cause_full_s07
cd $P/cause_full_s07
cp $P/tools/compare_ledgers.py .
cp $P/diag_64k7/judge_float64_r2.py .
cp $P/diag_64_s07_w2/diag_map_selection_s07.py .
cat > plan_cause.py <<'EOF_0'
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
EOF_0
cat > merge_cause.py <<'EOF_1'
"""Join the part results of the cause run into one file for judge_float64_r2.py.  CPU, label-free.   usage: python -B merge_cause.py DIR
Refused (exit 5) unless every part of ORDER.txt has its result, made by the one program and from the listed part file, and the tested rows and their
listed marks are exactly those of PLAN.json.  Nothing is judged here; facts about the actions that change Top-1 are printed."""
import hashlib
import json
import sys
from pathlib import Path

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main(d):
    d = Path(d)
    plan = json.loads((d / 'PLAN.json').read_text(encoding='utf-8'))
    order = [x.split() for x in (d / 'ORDER.txt').read_text(encoding='utf-8').splitlines()]
    if [' '.join(x) for x in order] != plan['parts']:
        raise SystemExit('REFUSED: ORDER differs from the plan')
    rows, programs = [], set()
    for name, want, *_ in order:
        r = json.loads((d / ('DIAG64_%s.json' % name)).read_text(encoding='utf-8'))
        if r['profile_sha256'] != want or sha(d / (name + '.json')) != want or r['labels_read']:
            raise SystemExit('REFUSED: part ' + name)
        programs.add((r['program_sha256'], r['job_sha256'], r['second_job_sha256'], json.dumps(r['flags'], sort_keys=True)))
        rows += r['actions']
    key = lambda r: (r['window'], r['row'])
    got = {key(r): r for r in rows}
    exp = {key(r): x for x, k in ((True, 'over'), (False, 'near')) for r in plan[k]}
    if len(programs) != 1 or len(rows) != len(got) or {k: r['listed_over'] for k, r in got.items()} != exp or len(exp) != plan['listed'] + plan['companions']:
        print('ROWS DIFFER from the plan: %d results, %d planned, %d programs' % (len(rows), len(exp), len(programs)))
        return 5
    gap = {key(r): r['gap_mm'] for k in ('over', 'near') for r in plan[k]}
    off = max(abs(got[k]['gap32_mm'] - g) for k, g in gap.items())
    p, = programs
    with open(d / 'DIAG64_FULL.json', 'x', encoding='utf-8') as f:
        f.write(json.dumps({'plan_sha256': sha(d / 'PLAN.json'), 'parts': len(order), 'program_sha256': p[0], 'job_sha256': p[1], 'second_job_sha256': p[2], 'flags': json.loads(p[3]), 'labels_read': False, 'actions': rows}, sort_keys=True, indent=1) + '\n')
    print('MERGED %d actions of %d parts, listed %d, companions %d; recomputed gap against the stored ledgers differs by at most %.3g mm' % (len(rows), len(order), plan['listed'], plan['companions'], off))
    comp = sorted(r['gap32_mm'] for r in rows if not r['listed_over'])
    print('FACT companions: %d above 0.1 mm, largest %.4f mm, with a changed selection %d' % (sum(x > .1 for x in comp), comp[-1], sum(r['changed32'] > 0 for r in rows if not r['listed_over'])))
    for z in plan['changed']:
        r = got[z['window'], z['row']]
        print('CHANGED_TOP1 ' + json.dumps({k: r[k] for k in ('window', 'row', 'listed_over', 'A_is_stored', 'B_is_stored', 'gap32_mm', 'gap64_mm', 'changed32', 'changed64', 'prob_gap64', 'same_top1_64')}, sort_keys=True))
    print('SHA256', sha(d / 'DIAG64_FULL.json'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
EOF_1
cat > diag_full_s07.py <<'EOF_2'
"""Rounding or cross-row leakage?  The same actions in two batch packings, in single precision (as stored) and in double precision.
usage: python -B diag_full_SEED.py JOB.json JOB_SHA256 PART.json PART_SHA256 SECOND_JOB.json SECOND_SHA256 OUT.json CARD_JOB.json CARD_SHA256
Derived by make_diag_full.py: PART names the listed actions and their companions, other windows are left out; the card and its config are those of CARD_JOB.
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
import ledger_4090_s07_pc as L  # noqa: E402
import compare_ledgers as C  # noqa: E402
from diag_map_selection_s07 import Selections  # noqa: E402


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
    profile, cert_dir, out_path = json.loads(raw), Path(second['out']), Path(v[6])
    card = L.load_job(v[7], v[8])
    if any(card[k] != job[k] for k in ('seed', 'checkpoint_sha256', 'strict', 'lineage', 'entry_dir', 'build_module', 'tools_dir', 'r4_dir', 'gpu_name', 'mode', 'windows_jsonl_sha256')):
        raise SystemExit('REFUSED: the card job differs in more than the card')
    job = dict(job, **{k: card[k] for k in ('gpu_uuid', 'formal_config', 'formal_config_sha256')})
    if out_path.exists():
        raise SystemExit('REFUSED: output exists')
    free, note = L.card_free(job, 14336)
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
    over, near = {}, {}
    for r in profile['over']:
        over.setdefault(r['window'], set()).add(r['row'])
    for r in profile['companions']:
        near.setdefault(r['window'], set()).add(r['row'])
    tested = [r for r in L.window_list(job) if r['window_id'] in over or r['window_id'] in near]
    if len(tested) != len(set(over) | set(near)):
        raise SystemExit('REFUSED: a window of the part is not in the job')
    gap = lambda x, y: np.sqrt(((x.astype(np.float64) - y.astype(np.float64)) ** 2).sum(-1)).reshape(len(x), -1).max(axis=1) * 1000
    same = lambda x, y: np.logical_and.reduce([(x[k].reshape(len(x[k]), -1) == y[k].reshape(len(y[k]), -1)).all(axis=1) for k in C.KEYS])
    windows, t0 = [], time.time()
    for r in tested:
        (meta, arrays, _), = E.load_input(Path(job['inputs_root']) / r['window_id'] / 'INPUT.json', r['input_sha256'])[1]
        actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
        n = len(actions)
        picked = sorted(over.get(r['window_id'], set()) | near.get(r['window_id'], set()))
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
EOF_2
cat > run.sh <<'EOF_3'
# cause run over the full comparison, one seed on one card: plan (CPU), then the parts one after another (GPU), then merge and judge (CPU)
# A finished part is kept; the same command continues.  A file STOP_AFTER_PART in this folder ends the run between two parts.
set -u
E=/home/thsxw/mtr_eval_118_20261212
P=$E/prod_r1
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
S=s07
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
PAUSE=60
cd $P/cause_full_$S || exit 2
exec 9> RUN.lock
flock -n 9 || { echo "another run of this folder is alive"; exit 9; }
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
end() { echo "$(date -Is) CAUSE_END $S $1"; exit "$2"; }
echo "$(date -Is) begin $S"
if [ ! -f PLAN.json ]; then
  env $ENVV CUDA_VISIBLE_DEVICES= nice -n 10 $PY -B plan_cause.py ../full_compare_$S/FULL_formal_vs_certificate_$S.json $L/prod_formal_$S $L/prod_certificate_$S . 5 2475 1500 > PLAN.out 2> PLAN.err < /dev/null
  RC=$?
  echo "$(date -Is) plan exit $RC"
  [ $RC -eq 0 ] || end "STOPPED: plan exit $RC" 1
fi
while read -r NAME SHA LISTED NEAR EST; do
  [ -f DIAG64_$NAME.json ] && continue
  [ -e STOP_AFTER_PART ] && end "PAUSED before $NAME" 3
  WAITS=0; FAILS=0
  while :; do
    N=$(ls $NAME.*.out 2> /dev/null | wc -l)
    [ $WAITS -eq 0 ] && echo "$(date -Is) $NAME try $N listed $LISTED companions $NEAR estimate $EST s"
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u diag_full_$S.py $P/jobs/prod_s07_gpu1/prod_formal_s07.json 50e1d4a540c62f3efedb7b61d405c7c508af8a1dde0666dd649c1e49900ed363 $NAME.json $SHA $P/jobs/prod_s07_gpu1/prod_certificate_s07.json 954689da35c6b21d8a906576afb8ad49fa3d57a058928d5ee5c50ca7b35cdcf2 DIAG64_$NAME.json $P/jobs/checks_gpu1_s07_w2/gpu1_formal_off_s07.json 3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f > $NAME.$N.out 2> $NAME.$N.err < /dev/null
    RC=$?
    if [ $RC -eq 4 ] && [ $WAITS -lt 1440 ]; then WAITS=$((WAITS+1)); [ -e STOP_AFTER_PART ] && end "PAUSED before $NAME" 3; sleep $PAUSE; continue; fi
    if [ $RC -ne 0 ] && [ $RC -ne 4 ] && [ $FAILS -lt 3 ]; then FAILS=$((FAILS+1)); echo "$(date -Is) $NAME exit $RC, once more"; sleep $PAUSE; continue; fi
    break
  done
  echo "$(date -Is) $NAME exit $RC waits $WAITS failures $FAILS"
  [ $RC -eq 0 ] || end "STOPPED: $NAME exit $RC" 1
done < ORDER.txt
[ -f DIAG64_FULL.json ] || env $ENVV CUDA_VISIBLE_DEVICES= $PY -B merge_cause.py . > MERGE.out 2>&1 || end 'STOPPED: merge' 1
env $ENVV CUDA_VISIBLE_DEVICES= $PY -B judge_float64_r2.py DIAG64_FULL.json --selftest > JUDGE_FULL.out 2>&1
RC=$?
end "JUDGE_EXIT $RC" $RC
EOF_3
sha256sum -c <<'EOF_S'
8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d  compare_ledgers.py
85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f  judge_float64_r2.py
95232e590b56c84c44deb3b7ea312e01fd93dd0f9f5a63cb7c36d087371ac690  diag_map_selection_s07.py
ee5251cdde6873d5246fc40cc1a2bac869233a11f3bf5ea00a2c912da642fb5b  plan_cause.py
7da3366842fb9ffdd4f95ff3290b13cc78ac9a28a414628e33d1885d47cb9a15  merge_cause.py
1cbd67c92aee1a6cc3586cac2dba30be4cb47abd196cfa6d2e1abda0f2ebb359  diag_full_s07.py
ff1013fd047afe0ac88b127c2fd05c0359717683181569189bd676fba15edbcf  run.sh
EOF_S
mkdir cause_full_s06
cd $P/cause_full_s06
cp $P/tools/compare_ledgers.py .
cp $P/diag_64k7/judge_float64_r2.py .
cp $P/diag_64k7/diag_map_selection_r2.py .
cat > plan_cause.py <<'EOF_0'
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
EOF_0
cat > merge_cause.py <<'EOF_1'
"""Join the part results of the cause run into one file for judge_float64_r2.py.  CPU, label-free.   usage: python -B merge_cause.py DIR
Refused (exit 5) unless every part of ORDER.txt has its result, made by the one program and from the listed part file, and the tested rows and their
listed marks are exactly those of PLAN.json.  Nothing is judged here; facts about the actions that change Top-1 are printed."""
import hashlib
import json
import sys
from pathlib import Path

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main(d):
    d = Path(d)
    plan = json.loads((d / 'PLAN.json').read_text(encoding='utf-8'))
    order = [x.split() for x in (d / 'ORDER.txt').read_text(encoding='utf-8').splitlines()]
    if [' '.join(x) for x in order] != plan['parts']:
        raise SystemExit('REFUSED: ORDER differs from the plan')
    rows, programs = [], set()
    for name, want, *_ in order:
        r = json.loads((d / ('DIAG64_%s.json' % name)).read_text(encoding='utf-8'))
        if r['profile_sha256'] != want or sha(d / (name + '.json')) != want or r['labels_read']:
            raise SystemExit('REFUSED: part ' + name)
        programs.add((r['program_sha256'], r['job_sha256'], r['second_job_sha256'], json.dumps(r['flags'], sort_keys=True)))
        rows += r['actions']
    key = lambda r: (r['window'], r['row'])
    got = {key(r): r for r in rows}
    exp = {key(r): x for x, k in ((True, 'over'), (False, 'near')) for r in plan[k]}
    if len(programs) != 1 or len(rows) != len(got) or {k: r['listed_over'] for k, r in got.items()} != exp or len(exp) != plan['listed'] + plan['companions']:
        print('ROWS DIFFER from the plan: %d results, %d planned, %d programs' % (len(rows), len(exp), len(programs)))
        return 5
    gap = {key(r): r['gap_mm'] for k in ('over', 'near') for r in plan[k]}
    off = max(abs(got[k]['gap32_mm'] - g) for k, g in gap.items())
    p, = programs
    with open(d / 'DIAG64_FULL.json', 'x', encoding='utf-8') as f:
        f.write(json.dumps({'plan_sha256': sha(d / 'PLAN.json'), 'parts': len(order), 'program_sha256': p[0], 'job_sha256': p[1], 'second_job_sha256': p[2], 'flags': json.loads(p[3]), 'labels_read': False, 'actions': rows}, sort_keys=True, indent=1) + '\n')
    print('MERGED %d actions of %d parts, listed %d, companions %d; recomputed gap against the stored ledgers differs by at most %.3g mm' % (len(rows), len(order), plan['listed'], plan['companions'], off))
    comp = sorted(r['gap32_mm'] for r in rows if not r['listed_over'])
    print('FACT companions: %d above 0.1 mm, largest %.4f mm, with a changed selection %d' % (sum(x > .1 for x in comp), comp[-1], sum(r['changed32'] > 0 for r in rows if not r['listed_over'])))
    for z in plan['changed']:
        r = got[z['window'], z['row']]
        print('CHANGED_TOP1 ' + json.dumps({k: r[k] for k in ('window', 'row', 'listed_over', 'A_is_stored', 'B_is_stored', 'gap32_mm', 'gap64_mm', 'changed32', 'changed64', 'prob_gap64', 'same_top1_64')}, sort_keys=True))
    print('SHA256', sha(d / 'DIAG64_FULL.json'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
EOF_1
cat > diag_full_s06.py <<'EOF_2'
"""Rounding or cross-row leakage?  The same actions in two batch packings, in single precision (as stored) and in double precision.
usage: python -B diag_full_SEED.py JOB.json JOB_SHA256 PART.json PART_SHA256 SECOND_JOB.json SECOND_SHA256 OUT.json CARD_JOB.json CARD_SHA256
Derived by make_diag_full.py: PART names the listed actions and their companions, other windows are left out; the card and its config are those of CARD_JOB.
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


def free_memory(job, need_mib):
    import subprocess
    q = subprocess.run(['nvidia-smi', '-i', job['gpu_uuid'], '--query-gpu=uuid,name,memory.free', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=30)
    row = [s.strip() for s in q.stdout.strip().split(',')]
    if q.returncode or len(row) != 3 or row[:2] != [job['gpu_uuid'], job['gpu_name']] or not row[2].isdecimal():
        return False, 'card reading'
    return int(row[2]) >= need_mib, 'free %s MiB' % row[2]


def main(v):
    job, second = L.load_job(v[0], v[1]), L.load_job(v[4], v[5])
    raw = Path(v[2]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != v[3]:
        raise SystemExit('REFUSED: profile digest')
    if any(second[k] != job[k] for k in ('seed', 'checkpoint_sha256', 'selection', 'strict', 'gpu_uuid', 'windows_jsonl_sha256')) or second['kind'] != 'ledger':
        raise SystemExit('REFUSED: the two jobs differ in more than the packing')
    profile, cert_dir, out_path = json.loads(raw), Path(second['out']), Path(v[6])
    card = L.load_job(v[7], v[8])
    if any(card[k] != job[k] for k in ('seed', 'checkpoint_sha256', 'strict', 'lineage', 'entry_dir', 'build_module', 'tools_dir', 'r4_dir', 'gpu_name', 'mode', 'windows_jsonl_sha256')):
        raise SystemExit('REFUSED: the card job differs in more than the card')
    job = dict(job, **{k: card[k] for k in ('gpu_uuid', 'formal_config', 'formal_config_sha256')})
    if out_path.exists():
        raise SystemExit('REFUSED: output exists')
    free, note = free_memory(job, 14336)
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
    over, near = {}, {}
    for r in profile['over']:
        over.setdefault(r['window'], set()).add(r['row'])
    for r in profile['companions']:
        near.setdefault(r['window'], set()).add(r['row'])
    tested = [r for r in L.window_list(job) if r['window_id'] in over or r['window_id'] in near]
    if len(tested) != len(set(over) | set(near)):
        raise SystemExit('REFUSED: a window of the part is not in the job')
    gap = lambda x, y: np.sqrt(((x.astype(np.float64) - y.astype(np.float64)) ** 2).sum(-1)).reshape(len(x), -1).max(axis=1) * 1000
    same = lambda x, y: np.logical_and.reduce([(x[k].reshape(len(x[k]), -1) == y[k].reshape(len(y[k]), -1)).all(axis=1) for k in C.KEYS])
    windows, t0 = [], time.time()
    for r in tested:
        (meta, arrays, _), = E.load_input(Path(job['inputs_root']) / r['window_id'] / 'INPUT.json', r['input_sha256'])[1]
        actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
        n = len(actions)
        picked = sorted(over.get(r['window_id'], set()) | near.get(r['window_id'], set()))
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
EOF_2
cat > run.sh <<'EOF_3'
# cause run over the full comparison, one seed on one card: plan (CPU), then the parts one after another (GPU), then merge and judge (CPU)
# A finished part is kept; the same command continues.  A file STOP_AFTER_PART in this folder ends the run between two parts.
set -u
E=/home/thsxw/mtr_eval_118_20261212
P=$E/prod_r1
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
S=s06
CARD=GPU-24d17003-cd42-7adc-fa80-2da689e6f151
PAUSE=60
cd $P/cause_full_$S || exit 2
exec 9> RUN.lock
flock -n 9 || { echo "another run of this folder is alive"; exit 9; }
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
end() { echo "$(date -Is) CAUSE_END $S $1"; exit "$2"; }
echo "$(date -Is) begin $S"
if [ ! -f PLAN.json ]; then
  env $ENVV CUDA_VISIBLE_DEVICES= nice -n 10 $PY -B plan_cause.py ../full_compare_$S/FULL_formal_vs_certificate_$S.json $L/prod_formal_$S $L/prod_certificate_$S . 5 2127 1500 > PLAN.out 2> PLAN.err < /dev/null
  RC=$?
  echo "$(date -Is) plan exit $RC"
  [ $RC -eq 0 ] || end "STOPPED: plan exit $RC" 1
fi
while read -r NAME SHA LISTED NEAR EST; do
  [ -f DIAG64_$NAME.json ] && continue
  [ -e STOP_AFTER_PART ] && end "PAUSED before $NAME" 3
  WAITS=0; FAILS=0
  while :; do
    N=$(ls $NAME.*.out 2> /dev/null | wc -l)
    [ $WAITS -eq 0 ] && echo "$(date -Is) $NAME try $N listed $LISTED companions $NEAR estimate $EST s"
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u diag_full_$S.py $P/jobs/prod_s06_gpu1/prod_formal_s06.json 5b5df7aa1ac101d9fccd70902bf6077ca9667d07002c58bf151417bdb75e8f06 $NAME.json $SHA $P/jobs/prod_s06_gpu1/prod_certificate_s06.json 357fd910a195f742b03536760add5edfcdb741e07edb708bf57c0925d76423ed DIAG64_$NAME.json $P/jobs/checks_gpu0/gpu0_formal_off_s06.json e97e71a24837aa6597d56de0d0a8d81598c0ccf25d25256d68d94f062b09d18c > $NAME.$N.out 2> $NAME.$N.err < /dev/null
    RC=$?
    if [ $RC -eq 4 ] && [ $WAITS -lt 1440 ]; then WAITS=$((WAITS+1)); [ -e STOP_AFTER_PART ] && end "PAUSED before $NAME" 3; sleep $PAUSE; continue; fi
    if [ $RC -ne 0 ] && [ $RC -ne 4 ] && [ $FAILS -lt 3 ]; then FAILS=$((FAILS+1)); echo "$(date -Is) $NAME exit $RC, once more"; sleep $PAUSE; continue; fi
    break
  done
  echo "$(date -Is) $NAME exit $RC waits $WAITS failures $FAILS"
  [ $RC -eq 0 ] || end "STOPPED: $NAME exit $RC" 1
done < ORDER.txt
[ -f DIAG64_FULL.json ] || env $ENVV CUDA_VISIBLE_DEVICES= $PY -B merge_cause.py . > MERGE.out 2>&1 || end 'STOPPED: merge' 1
env $ENVV CUDA_VISIBLE_DEVICES= $PY -B judge_float64_r2.py DIAG64_FULL.json --selftest > JUDGE_FULL.out 2>&1
RC=$?
end "JUDGE_EXIT $RC" $RC
EOF_3
sha256sum -c <<'EOF_S'
8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d  compare_ledgers.py
85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f  judge_float64_r2.py
d6fc56b9b739b155071afef90df80fbfad6c2cd8949a71fc78f0a5f92b7ec537  diag_map_selection_r2.py
ee5251cdde6873d5246fc40cc1a2bac869233a11f3bf5ea00a2c912da642fb5b  plan_cause.py
7da3366842fb9ffdd4f95ff3290b13cc78ac9a28a414628e33d1885d47cb9a15  merge_cause.py
d7c1c320317c8ae6bad11ef9610758fc715e31ca844041e265397c57ae73ba82  diag_full_s06.py
2e1ffa835d73a7d213d1a8e3d6d67bef48cfd7b41e27f86fc138581822915da3  run.sh
EOF_S
cd $P/cause_full_s07
setsid nohup bash run.sh > RUN.log 2>&1 < /dev/null &
echo "RUN_PID s07 $!"
cd $P/cause_full_s06
setsid nohup bash run.sh > RUN.log 2>&1 < /dev/null &
echo "RUN_PID s06 $!"
sleep 20
cd $P
for s in s07 s06; do echo "== $s"; cat cause_full_$s/RUN.log; cat cause_full_$s/PLAN.out cause_full_$s/PLAN.err; done
date -Is
echo START_DONE
