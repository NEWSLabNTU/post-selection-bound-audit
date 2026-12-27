nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# label-free: cause of the slot-order differences, single against double precision.  Reads my inputs and the B10 results only.
set -euo pipefail
umask 077
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
W=$G/cause_r1
date -Is
[ "$(hostname)" = newslab-118-server ]
test ! -e $W
mkdir $W
cd $W
cat > b10_float64.py <<'EOF_0'
"""Cause of the coordinate differences found by the slot-order check: rounding, or a real dependence on the order of the objects?
Every order of the registered list is run again in single precision (as B10 did) and in double precision (conversion of the accepted cause program).
usage: python -B b10_float64.py run    --helpers DIR --b10 B10_DIR + the arguments of gate_evidence_mtr.py b10
Label-free.  Rules D1-D4 of ACCEPTANCE_PLAN_B10_CAUSE.md."""
import argparse
import json
import subprocess
import sys
import time
import traceback
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gate_evidence_mtr as G  # noqa: E402

need = G.need


def worker(a):
    P = G.load_program(a.program)
    sys.path[:0] = [a.helpers, str(Path(a.program).parent)]
    import diag_full_s06 as D
    from diag_map_selection_r2 import Selections
    job = P.load_job(a.job, a.job_sha)
    need(job['kind'] == 'ledger' and job['packing'] == 'certificate' and job['batch'] == 1 and job['mode'] == 'real', 'not the one-action check job')
    sys.path.insert(0, job['r4_dir'])
    import entry_tp as E
    import torch
    torch.set_num_threads(1)
    rows = {r['window_id']: r for r in G.lines(job['windows_jsonl'], job['windows_jsonl_sha256'])}
    raw = Path(a.orders).read_bytes()
    need(G.sha(raw) == a.orders_sha, 'order list digest')
    spec = json.loads(raw)['production']
    chosen = sorted(spec['actions'])[:a.limit or None][a.index::a.workers]
    adapter, flags = P.build_adapter(E, job)
    sel = Selections(adapter.model.motion_decoder, torch)
    work = []
    for wid in chosen:
        _, windows = E.load_input(Path(job['inputs_root']) / wid / 'INPUT.json', rows[wid]['input_sha256'])
        (meta, arrays, _), = windows
        s0, cand = ({f: arrays[p + f] for f in G.FIELDS} for p in ('s0_', 'cand_'))
        actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
        for q in spec['actions'][wid]:
            built = {f: v[0] for f, v in E.editor.build_actions(s0, cand, [actions[q]]).items()}
            k = int(built['obj_trajs_mask'].any(axis=1).sum()) - 1
            cases = [('base', built)]
            for n, order in enumerate(G.orders_for(k)):
                if order != list(range(1, k + 1)):
                    slots = [0, *order, *range(k + 1, G.SLOTS)]
                    cases.append((n, {f: v[slots] for f, v in built.items()}))
            if q == 0:
                cases.append(('control', dict(built, obj_trajs=built['obj_trajs'][[0, *G.orders_for(k)[0], *range(k + 1, G.SLOTS)]])))
            work.append((wid, q, cases, arrays, meta))
    got = {}
    for precision in (32, 64):
        if precision == 64:
            D.to_double(adapter, torch)
        for i, (wid, q, cases, arrays, meta) in enumerate(work):
            for tag, fields in cases:
                sel.start()
                o = adapter.forward({f: v[None] for f, v in fields.items()}, arrays, meta)
                need(o['traj'].dtype == (np.float32 if precision == 32 else np.float64), 'output precision')
                got[precision, i, tag] = o['traj'], o['probs'], int(o['top1'][0]), np.asarray(o['kept_ids']), [x[0] for x in sel.layers]
    gap = lambda x, y: G.gap(dict(traj=x[0]), dict(traj=y[0]))
    out, controls = [], []
    for i, (wid, q, cases, _, _) in enumerate(work):
        b32, b64 = got[32, i, 'base'], got[64, i, 'base']
        for tag, _ in cases[1:]:
            x32, x64 = got[32, i, tag], got[64, i, tag]
            if tag == 'control':
                controls.append([gap(x32, b32), gap(x64, b64)])
                continue
            changed = [sum(int((x != y).any(dim=-1).sum()) for x, y in zip(m[4], n[4])) for m, n in ((x32, b32), (x64, b64))]
            out.append(dict(window=wid, q=q, order=tag, gap32_m=gap(x32, b32), gap64_m=gap(x64, b64), base_32_64_m=gap(b32, b64), moved_32_64_m=gap(x32, x64), changed32=changed[0], changed64=changed[1],
                            top1_same32=x32[2] == b32[2], top1_same64=x64[2] == b64[2], kept_same64=bool(np.array_equal(x64[3], b64[3])), layers=len(b32[4])))
    G.new_json(Path(a.out) / ('part_%02d.json' % a.index), dict(rows=out, controls=controls, flags=flags, peak_reserved=int(torch.cuda.max_memory_reserved())))
    return 0


def run(a):
    t0, out = time.time(), Path(a.out)
    out.mkdir()
    cmd = [sys.executable, '-B', str(Path(__file__).resolve()), 'worker'] + sum((['--' + k.replace('_', '-'), str(getattr(a, k))] for k in
          ('program', 'job', 'job_sha', 'orders', 'orders_sha', 'helpers', 'workers', 'out', 'limit')), [])
    ps = [subprocess.Popen(cmd + ['--index', str(i)], stdin=subprocess.DEVNULL, stdout=open(out / ('worker_%02d.out' % i), 'wb'), stderr=open(out / ('worker_%02d.err' % i), 'wb')) for i in range(a.workers)]
    rc = [p.wait() for p in ps]
    parts = [json.loads(p.read_text(encoding='utf-8')) for p in sorted(out.glob('part_*.json'))]
    doc = judge([r for p in parts for r in p['rows']], [c for p in parts for c in p['controls']], json.loads((Path(a.b10) / 'DETAIL.json').read_text(encoding='utf-8')))
    doc.update(worker_rc=rc, parts=len(parts), workers=a.workers, orders_sha256=a.orders_sha, job_sha256=a.job_sha, b10_detail_sha256=G.sha((Path(a.b10) / 'DETAIL.json').read_bytes()),
               program_sha256=G.sha(Path(__file__).read_bytes()), seconds=round(time.time() - t0, 1), peak_reserved=[p['peak_reserved'] for p in parts], labels_read=False)
    doc['status'] = doc['status'] if all(c == 0 for c in rc) and len(parts) == a.workers else 'fail'
    G.new_json(out / 'ROWS.json', [r for p in parts for r in p['rows']])
    G.new_json(out / 'SUMMARY.json', doc)
    print('B10_CAUSE', json.dumps(doc, sort_keys=True), flush=True)
    return 0 if doc['status'] == 'pass' else 3


def judge(rows, controls, b10):
    """D1-D4 on plain rows, so that the rule itself can be tested with false inputs."""
    key = lambda r: (r['window'], r['q'], r['order'])
    before = {key(r): r for r in b10['rows'] if r['informative']}
    now = {key(r): r for r in rows}
    d1 = len(rows) == len(now) and set(now) == set(before) and all(now[k]['gap32_m'] == before[k]['max_xy_m'] and now[k]['top1_same32'] == before[k]['top1_same'] for k in now)
    top = lambda f: 1000 * max([r[f] for r in rows], default=float('nan'))
    med = lambda f: 1000 * float(np.median([r[f] for r in rows])) if rows else float('nan')
    d2 = top('gap64_m') <= 1e-3 and all(r['top1_same64'] and r['kept_same64'] for r in rows) and bool(controls) and max(c[1] for c in controls) > 1e-3
    d3 = all(r['changed64'] == 0 for r in rows)
    d4 = med('base_32_64_m') <= 0.1 and med('moved_32_64_m') <= 0.1
    over = [r for r in rows if r['gap32_m'] > 1e-3]
    facts = dict(orders=len(rows), over_0_1mm_32=sum(r['gap32_m'] > 1e-4 for r in rows), over_1mm_32=len(over), max_gap32_mm=top('gap32_m'), max_gap64_mm=top('gap64_m'), changed32=sum(r['changed32'] > 0 for r in rows),
                 changed32_among_over_1mm=sum(r['changed32'] > 0 for r in over), changed64=sum(r['changed64'] > 0 for r in rows), top1_changes32=sum(not r['top1_same32'] for r in rows), top1_changes64=sum(not r['top1_same64'] for r in rows),
                 kept_changes64=sum(not r['kept_same64'] for r in rows), median_base_32_64_mm=med('base_32_64_m'), median_moved_32_64_mm=med('moved_32_64_m'), controls=len(controls),
                 control_max64_mm=1000 * max([c[1] for c in controls], default=0.0), control_min64_mm=1000 * min([c[1] for c in controls], default=0.0), control_over_1mm=sum(c[1] > 1e-3 for c in controls))
    rules = dict(D1=bool(d1), D2=bool(d2), D3=bool(d3), D4=bool(d4))
    return dict(gate='B10_CAUSE', rules=rules, status='pass' if rows and all(rules.values()) else 'fail', facts=facts)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('what', choices=('run', 'worker'))
    for k in ('program', 'job', 'job-sha', 'orders', 'orders-sha', 'helpers', 'b10', 'out'):
        p.add_argument('--' + k)
    for k in ('workers', 'limit', 'index'):
        p.add_argument('--' + k, type=int, default=0)
    a = p.parse_args()
    if a.what == 'run':
        return run(a)
    try:
        return worker(a)
    except Exception:
        traceback.print_exc()
        return 3


if __name__ == '__main__':
    sys.exit(main())
EOF_0
cat > diag_full_s06.py <<'EOF_1'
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
EOF_1
cat > diag_map_selection_r2.py <<'EOF_2'
"""Cause test for the jumps between two batch packings of the same actions (checks K5, K6a, K6b).  Label-free, one GPU, writes one JSON.
General form of diag_map_selection.py (64c52c60): the second packing is read from its job (batch size, natural or permuted order).
Hypothesis: MTR's decoder picks, per layer and query, the map polylines nearest to the trajectory predicted by the previous layer
(MTR.py apply_dynamic_map_collection, top-k).  The micrometre difference between batch sizes sometimes swaps the last chosen polyline.
usage: python -B diag_map_selection_r2.py JOB.json JOB_SHA256 PROFILE.json PROFILE_SHA256 SECOND_JOB.json SECOND_SHA256 OUT.json [FIXED_PER_WINDOW]
JOB = the formal (batch 128) check job; PROFILE = gap_profile.py output of the same two ledgers (its actions above 0.1 mm are all tested).
Actions tested: every action above 0.1 mm plus FIXED_PER_WINDOW (default 40) fixed actions per window (k*n//F).  Passes over the same actions:
  A  natural batches of 128, selections recorded            must reproduce the stored formal ledger bit for bit
  B  the batches of the second job, selections recorded     must reproduce the stored second ledger bit for bit
  C  B's batches with A's selections imposed on the tested rows, every layer     compared with A
  D  A's batches with B's selections imposed on the tested rows                  compared with B
(The output field names A_is_stored_formal / B_is_stored_certificate are kept for judge_selection.py: first / second stored ledger.)
Nothing is judged here; judge_selection.py applies the criteria written in PLAN_DIAG_K6b.md."""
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


class Selections:
    """Wraps the decoder's selection step: records its result per layer, or replaces it by a given one for given rows."""

    def __init__(self, decoder, torch):
        self.original, self.torch = decoder.apply_dynamic_map_collection, torch
        self.layers, self.margins, self.impose, self.replaced, self.k = [], [], None, 0, None
        decoder.apply_dynamic_map_collection = self

    def start(self, impose=None):
        self.layers, self.margins, self.impose, self.replaced = [], [], impose, 0

    def __call__(self, **kw):
        torch = self.torch
        chosen, base = self.original(**kw)
        layer = len(self.layers)
        pos = kw['map_pos'].clone()
        pos[~kw['map_mask']] = 10000000.0
        k = kw['num_waypoint_polylines']
        out = []
        for j in range(len(chosen)):                                                             # distance between the last chosen and the first left out
            d = (kw['pred_waypoints'][j][:, None, :, 0:2] - pos[j][None, :, None, 0:2]).norm(dim=-1).min(dim=-1)[0]
            if d.shape[1] > k:
                v = d.topk(k=k + 1, dim=-1, largest=False)[0]
                out.append((v[:, k] - v[:, k - 1]).cpu())
            else:
                out.append(torch.full((len(d),), float('inf')))
        self.margins.append(torch.stack(out))
        if self.impose is not None:
            rows, want = self.impose
            new = want[layer].to(chosen.device)
            self.replaced += int((new != chosen[rows]).any(dim=-1).sum())
            chosen = chosen.clone()
            chosen[rows] = new
        self.layers.append(chosen.detach().cpu().clone())
        return chosen, base


def main(v):
    job = L.load_job(v[0], v[1])
    raw = Path(v[2]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != v[3]:
        raise SystemExit('REFUSED: profile digest')
    second = L.load_job(v[4], v[5])
    if any(second[k] != job[k] for k in ('seed', 'checkpoint_sha256', 'selection', 'strict', 'gpu_uuid', 'windows_jsonl_sha256')) or second['kind'] != 'ledger':
        raise SystemExit('REFUSED: the two jobs differ in more than the packing')
    profile, cert_dir, out_path, fixed = json.loads(raw), Path(second['out']), Path(v[6]), int(v[7]) if len(v) > 7 else 40
    if out_path.exists():
        raise SystemExit('REFUSED: output exists')
    if job['mode'] == 'real':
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
    decoder = adapter.model.motion_decoder
    sel = Selections(decoder, torch)
    _, frows = C.rows_of(job['out'])
    _, crows = C.rows_of(cert_dir)
    frow, crow = ({r['window_id']: r for r in rows} for rows in (frows, crows))
    over = {}
    for r in profile['over']:
        over.setdefault(r['window'], set()).add(r['row'])
    result, t0 = [], time.time()
    gap = lambda x, y: np.sqrt(((x.astype(np.float64) - y.astype(np.float64)) ** 2).sum(-1)).reshape(len(x), 64, -1).max(axis=2) * 1000
    same = lambda x, y: np.logical_and.reduce([(x[k].reshape(len(x[k]), -1) == y[k].reshape(len(y[k]), -1)).all(axis=1) for k in C.KEYS])
    for r in L.window_list(job):
        _, windows = E.load_input(Path(job['inputs_root']) / r['window_id'] / 'INPUT.json', r['input_sha256'])
        (meta, arrays, _), = windows
        actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
        n = len(actions)
        picked = sorted(over.get(r['window_id'], set()) | {k * n // fixed for k in range(fixed)})
        fa, _ = C.shard(job['out'], frow[r['window_id']])
        ca, _ = C.shard(cert_dir, crow[r['window_id']])
        where = ca['run_position'] if 'run_position' in ca else np.arange(n)
        run_order = np.argsort(where, kind='stable')
        store = {k: {f: [None] * len(picked) for f in C.KEYS} for k in 'ABCD'}

        def run(tag, idx, mine, impose=None):
            """One batch; keeps the outputs, selections and margins of the tested actions mine = [(place in picked, row in batch)]."""
            sel.start(impose)
            out, *_ = L.run_rows(E, adapter, meta, arrays, actions, idx, len(idx))
            for t_, m in mine:
                for f in C.KEYS:
                    store[tag][f][t_] = out[f][m:m + 1]
            return [[x[m] for x in sel.layers] for _, m in mine], [[x[m] for x in sel.margins] for _, m in mine], sel.replaced

        def batches(places, size, of):
            """Batches of a packing that contain tested actions: start -> (actions of the batch in run order, tested members)."""
            got = {}
            for t_, p in enumerate(picked):
                start = int(places[p]) // size * size
                got.setdefault(start, []).append((t_, int(places[p]) - start))
            return [([int(x) for x in of[s:s + size]], m) for s, m in sorted(got.items())]

        first, other = batches(np.arange(n), job['batch'], np.arange(n)), batches(where, second['batch'], run_order)
        chosen, margin, replaced = {'A': [None] * len(picked), 'B': [None] * len(picked)}, [None] * len(picked), 0
        for tag, group in (('A', first), ('B', other)):
            for idx, mine in group:
                lay, mar, _ = run(tag, idx, mine)
                for (t_, _), x, y in zip(mine, lay, mar):
                    chosen[tag][t_] = x
                    if tag == 'A':
                        margin[t_] = torch.stack(y).numpy()
        for tag, group, give in (('C', other, 'A'), ('D', first, 'B')):
            for idx, mine in group:
                want = [torch.stack([chosen[give][t_][layer] for t_, _ in mine]) for layer in range(len(chosen['A'][0]))]
                replaced += run(tag, idx, mine, ([m for _, m in mine], want))[2]
        sa = chosen['A'][0]
        swaps = [torch.stack([(x != y).any(dim=-1) for x, y in zip(chosen['A'][t_], chosen['B'][t_])]).numpy() for t_ in range(len(picked))]
        s = {t: {f: np.concatenate(x) for f, x in store[t].items()} for t in store}
        sw, mg = np.stack(swaps), np.stack(margin)
        ab, ca_, db = gap(s['A']['traj'], s['B']['traj']), gap(s['C']['traj'], s['A']['traj']), gap(s['D']['traj'], s['B']['traj'])
        pf, pc = same(s['A'], {f: fa[f][picked] for f in C.KEYS}), same(s['B'], {f: ca[f][picked] for f in C.KEYS})
        for t, p in enumerate(picked):
            hit = np.argwhere(sw[t])
            result.append({'window': r['window_id'], 'row': int(p), 'listed_over': p in over.get(r['window_id'], set()), 'A_is_stored_formal': bool(pf[t]), 'B_is_stored_certificate': bool(pc[t]),
                           'AB_mm': float(ab[t].max()), 'CA_mm': float(ca_[t].max()), 'DB_mm': float(db[t].max()), 'swapped_layer_query': hit.tolist()[:64], 'n_swapped': int(len(hit)),
                           'first_layer': int(hit[:, 0].min()) if len(hit) else None, 'margin_at_swaps_m': [float(mg[t, i, q]) for i, q in hit[:64]],
                           'AB_worst_query': int(ab[t].argmax())})
        print(json.dumps({'event': 'window', 'index': r['index'], 'tested': len(picked), 'replaced': replaced, 'elapsed_s': round(time.time() - t0)}), flush=True)
    out_path.write_text(json.dumps({'job_sha256': v[1], 'second_job_sha256': v[5], 'profile_sha256': v[3], 'program_sha256': L.sha_file(__file__), 'flags': flags, 'layers': len(sa), 'labels_read': False, 'actions': result},
                                   sort_keys=True, indent=1) + '\n', encoding='utf-8')
    print('DIAG_DONE', len(result), L.sha_file(out_path), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
EOF_2
cat > chain_cause.sh <<'EOF_C'
set -u
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
W=$(cd "$(dirname "$0")" && pwd)
G=$(dirname "$W")
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
OS=f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6
cd "$W"
say() { echo "$(date -Is) $*"; }
one() {
  case $1 in
    06) PG=$P/tools/ledger_4090_r2.py; J=$P/jobs/checks_gpu1/gpu1_cert_off_s06.json; JS=caceea624ada5202ac048efac40a7f6bab20d540462d265af012f635a471cdd8;;
    07) PG=$P/tools/ledger_4090_s07_pc.py; J=$P/jobs/checks_gpu1_s07/gpu1_cert_off_s07.json; JS=25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276;;
  esac
  env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=$P/tools CUDA_VISIBLE_DEVICES=$CARD \
    $PY -B b10_float64.py run --program $PG --job $J --job-sha $JS --orders $G/B10_ORDERS.json --orders-sha $OS --helpers $W --b10 $G/b10_s$1 --workers $2 --limit $3 --out $4 > $4.out 2> $4.err
}
for s in 06 07; do
  until [ -e $G/b10_s$s/SUMMARY.json ]; do
    if grep -q "b10 $s \(not started\|rc 1\)" $G/chain.log || grep -q CHAIN_END $G/chain.log; then say "no B10 result for $s, stop"; exit 3; fi
    sleep 10
  done
  FREE=$(nvidia-smi -i $CARD --query-gpu=memory.free --format=csv,noheader,nounits)
  if [ "$FREE" -lt 9216 ]; then say "cause $s not started: card free $FREE MiB"; exit 4; fi
  say "cause $s start, card free $FREE MiB"
  one $s 6 0 cause_s$s
  say "cause $s rc $? $(tail -n 1 cause_s$s.out | cut -c1-1500) $(tail -n 2 cause_s$s.err)"
done
say CAUSE_END
EOF_C

cp $G/gate_evidence_mtr.py .
cat > SUMS.sha256 <<'EOF_SUMS'
c32d74dd9bb8e8345aa6e72924cf57e20fc538abe17a56cba67d343a4df410f7  b10_float64.py
d7c1c320317c8ae6bad11ef9610758fc715e31ca844041e265397c57ae73ba82  diag_full_s06.py
d6fc56b9b739b155071afef90df80fbfad6c2cd8949a71fc78f0a5f92b7ec537  diag_map_selection_r2.py
027c270d1fbae0e4d6219c1146c7aec0b498addc0761a315a3fa800c2bcae5ee  chain_cause.sh
15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5  gate_evidence_mtr.py
EOF_SUMS
sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK
setsid nohup nice -n 15 bash $W/chain_cause.sh > $W/chain.log 2>&1 < /dev/null &
echo "CHAIN_PID $!"
sleep 5
cat $W/chain.log
echo START_DONE
