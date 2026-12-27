nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
set -eu
umask 077
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
date -Is
[ "$(hostname)" = newslab-118-server ]
cd $P
sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK
echo '468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262  tools/ledger_4090_s08_pc.py' | sha256sum -c --quiet
df -BG --output=avail /home/thsxw/labdrive_home $P | tail -2
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_formal_s08
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_certificate_s08
test ! -e ctl/prod_formal_s08
test ! -e ctl/prod_certificate_s08
echo '537463c8ff3be7335ab372c1d7eeaa5240db986198b44240bfbbe30a2f753790  chain_r3/tools/readback_ledger.py' | sha256sum -c --quiet
mkdir -p release
mkdir log/prod_s08_gpu1 jobs/prod_s08_gpu1 full_compare_s08 cause_full_s08
test ! -e $P/cause_full_s08/compare_ledgers.py
cat > $P/cause_full_s08/compare_ledgers.py <<'EOF_0'
"""Compare two MTR ledgers of the same windows action by action, or read an originals ledger.  CPU, numpy only, no labels.
usage: python -B compare_ledgers.py pair A_DIR B_DIR OUT.json NAME
       python -B compare_ledgers.py originals DIR OUT.json NAME
pair: both LEDGER.jsonl digests are checked against the headers, every shard against its listed digest; window order, action keys and input
tensor digests must be equal, else the pair is refused (exit 4).  Reported per pair (supplement CL1017-21 section 1): actions whose five
outputs (traj, probs, kept_ids, kept_traj, top1) are all bitwise equal, the largest absolute difference, top-1 changes with their probability
margins, actions above the 0.1 mm investigation line and the 1 mm line (64 query trajectories, 30 frames).  Exit 0 when comparable."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

KEYS = ('traj', 'probs', 'kept_ids', 'kept_traj', 'top1')
INVESTIGATE, LINE = 1e-4, 1e-3


def rows_of(d):
    d = Path(d)
    header = json.loads((d / 'HEADER.json').read_text(encoding='utf-8'))
    data = (d / 'LEDGER.jsonl').read_bytes()
    rows = [json.loads(x) for x in data.decode('utf-8').splitlines()]
    if hashlib.sha256(data).hexdigest() != header['ledger_jsonl_sha256'] or [r['window_id'] for r in rows] != header['window_order']:
        raise ValueError('ledger list differs from its header: %s' % d)
    return header, rows


def shard(d, row):
    data = (Path(d) / row['file']).read_bytes()
    if hashlib.sha256(data).hexdigest() != row['sha256']:
        raise ValueError('shard digest: %s' % row['file'])
    import io
    with np.load(io.BytesIO(data), allow_pickle=False) as z:
        a = {k: z[k] for k in z.files if k != 'side_json'}
        side = json.loads(bytes(z['side_json']).decode('utf-8'))
    return a, side


def xy_gap(a, b):
    return np.sqrt(((a.astype(np.float64) - b.astype(np.float64)) ** 2).sum(-1)).reshape(len(a), -1).max(axis=1)


def rows_equal(a, b):
    n = len(a['top1'])
    per = {k: (a[k].reshape(n, -1) == b[k].reshape(n, -1)).all(axis=1) if a[k].shape == b[k].shape and a[k].dtype == b[k].dtype else np.zeros(n, dtype=bool) for k in KEYS}
    return per, np.logical_and.reduce([per[k] for k in KEYS])


def blank():
    return {'actions': 0, 'bitwise_equal_actions': 0, 'per_field_equal': dict.fromkeys(KEYS, 0), 'max_abs': {'traj': 0.0, 'kept_traj': 0.0, 'probs': 0.0}, 'max_xy_gap_m': 0.0,
            'top1_changes': 0, 'kept_set_changes': 0, 'above_0.1mm': 0, 'above_1mm': 0, 'top1_change_margins': []}


def add(t, a, b, tag):
    per, eq = rows_equal(a, b)
    n = len(eq)
    t['actions'] += n
    t['bitwise_equal_actions'] += int(eq.sum())
    for k in KEYS:
        t['per_field_equal'][k] += int(per[k].sum())
    for k in ('traj', 'kept_traj', 'probs'):
        t['max_abs'][k] = max(t['max_abs'][k], float(np.abs(a[k].astype(np.float64) - b[k].astype(np.float64)).max()))
    gap = xy_gap(a['traj'], b['traj'])
    t['max_xy_gap_m'] = max(t['max_xy_gap_m'], float(gap.max()))
    t['above_0.1mm'] += int((gap > INVESTIGATE).sum())
    t['above_1mm'] += int((gap > LINE).sum())
    t['kept_set_changes'] += int((np.sort(a['kept_ids'], axis=1) != np.sort(b['kept_ids'], axis=1)).any(axis=1).sum())
    for j in np.flatnonzero(a['top1'] != b['top1']):
        p = np.sort(a['probs'][j].astype(np.float64))
        t['top1_changes'] += 1
        if len(t['top1_change_margins']) < 2000:
            t['top1_change_margins'].append({'window': tag, 'action': int(j), 'margin': float(p[-1] - p[-2])})
    return eq


def pair(da, db, name):
    ha, ra = rows_of(da)
    hb, rb = rows_of(db)
    if [r['window_id'] for r in ra] != [r['window_id'] for r in rb] or ha['model'].get('checkpoint_sha256') != hb['model'].get('checkpoint_sha256'):
        return {'pair': name, 'comparable': False, 'reason': 'windows or checkpoint differ'}
    t = blank()
    differing = []
    for x, y in zip(ra, rb):
        a, sa = shard(da, x)
        b, sb = shard(db, y)
        if any(not np.array_equal(a[k], b[k]) for k in ('a_type', 'o_slot', 'i_index')) or sa['tensor_sha256'] != sb['tensor_sha256'] or sa['slot_ids'] != sb['slot_ids'] or sa['cand_ids'] != sb['cand_ids']:
            return {'pair': name, 'comparable': False, 'reason': 'action keys or input tensors differ in window %s' % x['window_id']}
        eq = add(t, a, b, x['window_id'])
        if not eq.all():
            differing.append({'window': x['window_id'], 'differing_actions': int((~eq).sum()), 'of': len(eq)})
    return dict(t, pair=name, comparable=True, windows=len(ra), windows_differing=len(differing), differing=differing[:200], all_equal=t['bitwise_equal_actions'] == t['actions'],
                a={'dir': str(da), 'ledger': ha['ledger_jsonl_sha256'], 'strict': ha['strict_determinism'], 'order': ha['order'], 'batch': ha['batch_size'], 'device': ha['flags'].get('device_name')},
                b={'dir': str(db), 'ledger': hb['ledger_jsonl_sha256'], 'strict': hb['strict_determinism'], 'order': hb['order'], 'batch': hb['batch_size'], 'device': hb['flags'].get('device_name')})


def originals(d, name):
    h, rows = rows_of(d)
    out = {}
    for tag, j in (('alone_vs_first_in_natural_batch', 1), ('alone_vs_last_in_batch', 2)):
        out[tag] = blank()
    out['first_vs_last_in_batch'] = blank()
    for r in rows:
        a, _ = shard(d, r)
        pick = lambda j: {k: a[k][j:j + 1] for k in KEYS}
        add(out['alone_vs_first_in_natural_batch'], pick(0), pick(1), r['window_id'])
        add(out['alone_vs_last_in_batch'], pick(0), pick(2), r['window_id'])
        add(out['first_vs_last_in_batch'], pick(1), pick(2), r['window_id'])
    return dict(pair=name, comparable=True, windows=len(rows), comparisons=out, ledger=h['ledger_jsonl_sha256'], strict=h['strict_determinism'])


def main(v):
    res = pair(Path(v[1]), Path(v[2]), v[4]) if v[0] == 'pair' else originals(Path(v[1]), v[3])
    Path(v[3] if v[0] == 'pair' else v[2]).write_text(json.dumps(res, indent=1, sort_keys=True) + '\n', encoding='utf-8')
    brief = {k: w for k, w in res.items() if k not in ('top1_change_margins', 'differing')}
    if 'comparisons' in brief:
        brief['comparisons'] = {k: {q: w for q, w in x.items() if q != 'top1_change_margins'} for k, x in brief['comparisons'].items()}
    print('CMP ' + json.dumps(brief, sort_keys=True))
    return 0 if res['comparable'] else 4


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
EOF_0
echo '8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d  cause_full_s08/compare_ledgers.py' | sha256sum -c --quiet
test ! -e $P/cause_full_s08/diag_full_s08.py
cat > $P/cause_full_s08/diag_full_s08.py <<'EOF_1'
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
import ledger_4090_s08_pc as L  # noqa: E402
import compare_ledgers as C  # noqa: E402
from diag_map_selection_s08 import Selections  # noqa: E402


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
                chosen[t_] = [x[m].clone() for x in sel.layers]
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
echo 'c4e68adc693fd668d865a14a082bebc18eef1afdc23744090b645f9b1d38c950  cause_full_s08/diag_full_s08.py' | sha256sum -c --quiet
test ! -e $P/cause_full_s08/diag_map_selection_s08.py
cat > $P/cause_full_s08/diag_map_selection_s08.py <<'EOF_2'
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
import ledger_4090_s08_pc as L  # noqa: E402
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
echo '106022eccb1f905d29f4500abc7772cb105b4a47cf04af3c0ff5b91d1b7852a5  cause_full_s08/diag_map_selection_s08.py' | sha256sum -c --quiet
test ! -e $P/cause_full_s08/judge_float64_r2.py
cat > $P/cause_full_s08/judge_float64_r2.py <<'EOF_3'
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
EOF_3
echo '85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f  cause_full_s08/judge_float64_r2.py' | sha256sum -c --quiet
test ! -e $P/cause_full_s08/merge_cause.py
cat > $P/cause_full_s08/merge_cause.py <<'EOF_4'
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
EOF_4
echo '7da3366842fb9ffdd4f95ff3290b13cc78ac9a28a414628e33d1885d47cb9a15  cause_full_s08/merge_cause.py' | sha256sum -c --quiet
test ! -e $P/cause_full_s08/plan_cause.py
cat > $P/cause_full_s08/plan_cause.py <<'EOF_5'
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
EOF_5
echo 'ee5251cdde6873d5246fc40cc1a2bac869233a11f3bf5ea00a2c912da642fb5b  cause_full_s08/plan_cause.py' | sha256sum -c --quiet
test ! -e $P/cause_full_s08/run.sh
cat > $P/cause_full_s08/run.sh <<'EOF_6'
# cause run over the full comparison, one seed on one card: plan (CPU), then the parts one after another (GPU), then merge and judge (CPU)
# A finished part is kept; the same command continues.  A file STOP_AFTER_PART in this folder ends the run between two parts.
set -u
E=/home/thsxw/mtr_eval_118_20261212
P=$E/prod_r1
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
S=s08
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
PAUSE=60
cd $P/cause_full_$S || exit 2
exec 9> RUN.lock
flock -n 9 || { echo "another run of this folder is alive"; exit 9; }
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261008 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
end() { echo "$(date -Is) CAUSE_END $S $1"; exit "$2"; }
echo "$(date -Is) begin $S"
if [ ! -f PLAN.json ]; then
  env $ENVV CUDA_VISIBLE_DEVICES= nice -n 10 $PY -B plan_cause.py ../full_compare_$S/FULL_formal_vs_certificate_$S.json $L/prod_formal_$S $L/prod_certificate_$S . 5 $(cat LISTED.txt) 1500 > PLAN.out 2> PLAN.err < /dev/null
  RC=$?
  echo "$(date -Is) plan exit $RC"
  [ $RC -eq 0 ] || end "STOPPED: plan exit $RC" 1
fi
while read -r NAME SHA LISTED NEAR EST; do
  [ -f DIAG64_$NAME.json ] && continue
  [ -e STOP_AFTER_PART ] && end "PAUSED before $NAME" 3
  WAITS=0; FAILS=0; HOST=0
  while [ "$(awk '/^MemAvailable:/{print int($2/1048576)}' /proc/meminfo)" -lt 80 ]; do
    [ $HOST -eq 0 ] && echo "$(date -Is) $NAME waits for host memory"
    HOST=$((HOST+1)); [ $HOST -lt 1440 ] || end "STOPPED: $NAME host memory" 1
    sleep $PAUSE
  done
  while :; do
    N=$(ls $NAME.*.out 2> /dev/null | wc -l)
    [ $WAITS -eq 0 ] && echo "$(date -Is) $NAME try $N listed $LISTED companions $NEAR estimate $EST s"
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u diag_full_$S.py $P/jobs/prod_s08_gpu1/prod_formal_s08.json 2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f $NAME.json $SHA $P/jobs/prod_s08_gpu1/prod_certificate_s08.json 511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c DIAG64_$NAME.json $P/jobs/checks_gpu1_s08_w2/gpu1_formal_off_s08.json 4411d39cc198e29681d0d68391eb662dffe52f106bf6574f4f13525a5bfc6e81 > $NAME.$N.out 2> $NAME.$N.err < /dev/null
    RC=$?
    [ $RC -eq 137 ] && end "STOPPED: $NAME killed (137), not run again" 1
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
EOF_6
echo '8f458344582608d19ee291b6dc8b90cb7b3a4930d82eaf928efaaafcfcb16bfa  cause_full_s08/run.sh' | sha256sum -c --quiet
test ! -e $P/full_compare_s08/compare_ledgers.py
cat > $P/full_compare_s08/compare_ledgers.py <<'EOF_7'
"""Compare two MTR ledgers of the same windows action by action, or read an originals ledger.  CPU, numpy only, no labels.
usage: python -B compare_ledgers.py pair A_DIR B_DIR OUT.json NAME
       python -B compare_ledgers.py originals DIR OUT.json NAME
pair: both LEDGER.jsonl digests are checked against the headers, every shard against its listed digest; window order, action keys and input
tensor digests must be equal, else the pair is refused (exit 4).  Reported per pair (supplement CL1017-21 section 1): actions whose five
outputs (traj, probs, kept_ids, kept_traj, top1) are all bitwise equal, the largest absolute difference, top-1 changes with their probability
margins, actions above the 0.1 mm investigation line and the 1 mm line (64 query trajectories, 30 frames).  Exit 0 when comparable."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

KEYS = ('traj', 'probs', 'kept_ids', 'kept_traj', 'top1')
INVESTIGATE, LINE = 1e-4, 1e-3


def rows_of(d):
    d = Path(d)
    header = json.loads((d / 'HEADER.json').read_text(encoding='utf-8'))
    data = (d / 'LEDGER.jsonl').read_bytes()
    rows = [json.loads(x) for x in data.decode('utf-8').splitlines()]
    if hashlib.sha256(data).hexdigest() != header['ledger_jsonl_sha256'] or [r['window_id'] for r in rows] != header['window_order']:
        raise ValueError('ledger list differs from its header: %s' % d)
    return header, rows


def shard(d, row):
    data = (Path(d) / row['file']).read_bytes()
    if hashlib.sha256(data).hexdigest() != row['sha256']:
        raise ValueError('shard digest: %s' % row['file'])
    import io
    with np.load(io.BytesIO(data), allow_pickle=False) as z:
        a = {k: z[k] for k in z.files if k != 'side_json'}
        side = json.loads(bytes(z['side_json']).decode('utf-8'))
    return a, side


def xy_gap(a, b):
    return np.sqrt(((a.astype(np.float64) - b.astype(np.float64)) ** 2).sum(-1)).reshape(len(a), -1).max(axis=1)


def rows_equal(a, b):
    n = len(a['top1'])
    per = {k: (a[k].reshape(n, -1) == b[k].reshape(n, -1)).all(axis=1) if a[k].shape == b[k].shape and a[k].dtype == b[k].dtype else np.zeros(n, dtype=bool) for k in KEYS}
    return per, np.logical_and.reduce([per[k] for k in KEYS])


def blank():
    return {'actions': 0, 'bitwise_equal_actions': 0, 'per_field_equal': dict.fromkeys(KEYS, 0), 'max_abs': {'traj': 0.0, 'kept_traj': 0.0, 'probs': 0.0}, 'max_xy_gap_m': 0.0,
            'top1_changes': 0, 'kept_set_changes': 0, 'above_0.1mm': 0, 'above_1mm': 0, 'top1_change_margins': []}


def add(t, a, b, tag):
    per, eq = rows_equal(a, b)
    n = len(eq)
    t['actions'] += n
    t['bitwise_equal_actions'] += int(eq.sum())
    for k in KEYS:
        t['per_field_equal'][k] += int(per[k].sum())
    for k in ('traj', 'kept_traj', 'probs'):
        t['max_abs'][k] = max(t['max_abs'][k], float(np.abs(a[k].astype(np.float64) - b[k].astype(np.float64)).max()))
    gap = xy_gap(a['traj'], b['traj'])
    t['max_xy_gap_m'] = max(t['max_xy_gap_m'], float(gap.max()))
    t['above_0.1mm'] += int((gap > INVESTIGATE).sum())
    t['above_1mm'] += int((gap > LINE).sum())
    t['kept_set_changes'] += int((np.sort(a['kept_ids'], axis=1) != np.sort(b['kept_ids'], axis=1)).any(axis=1).sum())
    for j in np.flatnonzero(a['top1'] != b['top1']):
        p = np.sort(a['probs'][j].astype(np.float64))
        t['top1_changes'] += 1
        if len(t['top1_change_margins']) < 2000:
            t['top1_change_margins'].append({'window': tag, 'action': int(j), 'margin': float(p[-1] - p[-2])})
    return eq


def pair(da, db, name):
    ha, ra = rows_of(da)
    hb, rb = rows_of(db)
    if [r['window_id'] for r in ra] != [r['window_id'] for r in rb] or ha['model'].get('checkpoint_sha256') != hb['model'].get('checkpoint_sha256'):
        return {'pair': name, 'comparable': False, 'reason': 'windows or checkpoint differ'}
    t = blank()
    differing = []
    for x, y in zip(ra, rb):
        a, sa = shard(da, x)
        b, sb = shard(db, y)
        if any(not np.array_equal(a[k], b[k]) for k in ('a_type', 'o_slot', 'i_index')) or sa['tensor_sha256'] != sb['tensor_sha256'] or sa['slot_ids'] != sb['slot_ids'] or sa['cand_ids'] != sb['cand_ids']:
            return {'pair': name, 'comparable': False, 'reason': 'action keys or input tensors differ in window %s' % x['window_id']}
        eq = add(t, a, b, x['window_id'])
        if not eq.all():
            differing.append({'window': x['window_id'], 'differing_actions': int((~eq).sum()), 'of': len(eq)})
    return dict(t, pair=name, comparable=True, windows=len(ra), windows_differing=len(differing), differing=differing[:200], all_equal=t['bitwise_equal_actions'] == t['actions'],
                a={'dir': str(da), 'ledger': ha['ledger_jsonl_sha256'], 'strict': ha['strict_determinism'], 'order': ha['order'], 'batch': ha['batch_size'], 'device': ha['flags'].get('device_name')},
                b={'dir': str(db), 'ledger': hb['ledger_jsonl_sha256'], 'strict': hb['strict_determinism'], 'order': hb['order'], 'batch': hb['batch_size'], 'device': hb['flags'].get('device_name')})


def originals(d, name):
    h, rows = rows_of(d)
    out = {}
    for tag, j in (('alone_vs_first_in_natural_batch', 1), ('alone_vs_last_in_batch', 2)):
        out[tag] = blank()
    out['first_vs_last_in_batch'] = blank()
    for r in rows:
        a, _ = shard(d, r)
        pick = lambda j: {k: a[k][j:j + 1] for k in KEYS}
        add(out['alone_vs_first_in_natural_batch'], pick(0), pick(1), r['window_id'])
        add(out['alone_vs_last_in_batch'], pick(0), pick(2), r['window_id'])
        add(out['first_vs_last_in_batch'], pick(1), pick(2), r['window_id'])
    return dict(pair=name, comparable=True, windows=len(rows), comparisons=out, ledger=h['ledger_jsonl_sha256'], strict=h['strict_determinism'])


def main(v):
    res = pair(Path(v[1]), Path(v[2]), v[4]) if v[0] == 'pair' else originals(Path(v[1]), v[3])
    Path(v[3] if v[0] == 'pair' else v[2]).write_text(json.dumps(res, indent=1, sort_keys=True) + '\n', encoding='utf-8')
    brief = {k: w for k, w in res.items() if k not in ('top1_change_margins', 'differing')}
    if 'comparisons' in brief:
        brief['comparisons'] = {k: {q: w for q, w in x.items() if q != 'top1_change_margins'} for k, x in brief['comparisons'].items()}
    print('CMP ' + json.dumps(brief, sort_keys=True))
    return 0 if res['comparable'] else 4


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
EOF_7
echo '8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d  full_compare_s08/compare_ledgers.py' | sha256sum -c --quiet
test ! -e $P/full_compare_s08/full_compare_r2.py
cat > $P/full_compare_s08/full_compare_r2.py <<'EOF_8'
"""All actions of two MTR ledgers of the same windows (formal against certificate), label-free.  CPU, read-only on both ledgers.
usage: python -B full_compare.py A_DIR B_DIR NAME OUT.json PROCS [key=value ...]      (no arguments: self-test on made-up arrays)
Reading, digests, the 0.1 mm and 1 mm lines and the 64-trajectory gap are those of compare_ledgers.py (seed 06, same folder); the Top-1 gap is that of
top1_gap.py (seed 06, same folder), each pass with its own Top-1.  Added here: the kept six.
Gap = largest xy distance over the 30 scored frames, per action the largest over the trajectories named.
Kept six: matched by query number, so another order is not a gap; an action whose set of six differs is counted in kept_set_changes and its unmatched
trajectories have no gap.  key=value: the named result must have this value, else exit 5.  Exit 0 done, 4 not comparable, 5 a named value differs."""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_ledgers as C  # noqa: E402
import top1_gap as T  # noqa: E402


def kept_gaps(a, b):
    """largest matched gap (30 frames), largest matched gap over all stored frames, set differs, order differs"""
    ia, ib = a['kept_ids'].astype(np.int64), b['kept_ids'].astype(np.int64)
    for i in (ia, ib):
        if i.shape[1] != 6 or i.min() < 0 or i.max() > 63 or (np.diff(np.sort(i, axis=1), axis=1) == 0).any():
            raise ValueError('kept numbers are not six different ones of 64')
    same = ia[:, :, None] == ib[:, None, :]
    xa, xb = (z['kept_traj'][..., :2].astype(np.float64) for z in (a, b))
    g30, gall = np.zeros(len(ia)), np.zeros(len(ia))
    for i in range(6):
        has = same[:, i].any(axis=1)
        j = same[:, i].argmax(axis=1)
        d = np.sqrt(((xa[:, i] - xb[np.arange(len(j)), j]) ** 2).sum(-1))
        g30 = np.maximum(g30, np.where(has, d[:, :30].max(axis=1), 0.0))
        gall = np.maximum(gall, np.where(has, d.max(axis=1), 0.0))
    return g30, gall, ~same.any(axis=2).all(axis=1), (ia != ib).any(axis=1)


def measure(a, b):
    e, g, ch = T.gaps(a, b)
    k30, kall, kset, korder = kept_gaps(a, b)
    eq = C.rows_equal(a, b)[1]
    p = np.abs(a['probs'].astype(np.float64) - b['probs'].astype(np.float64)).max(axis=1)
    q = np.sort(a['probs'].astype(np.float64), axis=1)
    in6 = (a['kept_ids'].astype(np.int64) == a['top1'].astype(np.int64)[:, None]).any(axis=1)
    return {'top1': e, 'kept': k30, 'kept_all_frames': kall, 'all64': g, 'top1_changed': ch, 'kept_set_changed': kset, 'kept_order_changed': korder & ~kset, 'equal': eq, 'probs': p,
            'margin': q[:, -1] - q[:, -2], 'top1_in_kept': in6}


def one(args):
    da, db, x, y = args
    a, sa = C.shard(da, x)
    b, sb = C.shard(db, y)
    if len(a['top1']) != x['n_actions'] or any(not np.array_equal(a[k], b[k]) for k in ('a_type', 'o_slot', 'i_index')) or sa['tensor_sha256'] != sb['tensor_sha256'] \
            or sa['slot_ids'] != sb['slot_ids'] or sa['cand_ids'] != sb['cand_ids']:
        raise ValueError('action keys or input tensors differ')
    return measure(a, b)


def summary(parts):
    m = {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}
    r = {'windows': len(parts), 'actions': len(m['equal']), 'bitwise_equal_actions': int(m['equal'].sum()), 'top1_changes': int(m['top1_changed'].sum()),
         'top1_change_largest_margin': float(m['margin'][m['top1_changed']].max()) if m['top1_changed'].any() else None,
         'kept_set_changes': int(m['kept_set_changed'].sum()), 'kept_order_changes': int(m['kept_order_changed'].sum()), 'top1_outside_kept': int((~m['top1_in_kept']).sum()),
         'probs_max_abs': float(m['probs'].max()), 'kept_all_frames_max_mm': float(m['kept_all_frames'].max()) * 1e3}
    per = {}
    for k in ('top1', 'kept', 'all64'):
        v = m[k]
        r.update({k + '_above_0.1mm': int((v > C.INVESTIGATE).sum()), k + '_above_1mm': int((v > C.LINE).sum()), k + '_max_mm': float(v.max()) * 1e3,
                  k + '_median_mm': float(np.median(v)) * 1e3, k + '_p99.9_mm': float(np.percentile(v, 99.9)) * 1e3})
        n = np.array([int((p[k] > C.INVESTIGATE).sum()) for p in parts])
        r.update({k + '_windows_above_0.1mm': int((n > 0).sum()), k + '_largest_window_count_above_0.1mm': int(n.max())})
        per[k] = n
    un = m['top1_changed']
    r['top1_same_number_above_0.1mm'] = int((m['top1'][~un] > C.INVESTIGATE).sum())
    r['top1_same_number_above_1mm'] = int((m['top1'][~un] > C.LINE).sum())
    r['top1_same_number_max_mm'] = float(m['top1'][~un].max()) * 1e3 if (~un).any() else None
    return r, per


def run(da, db, name, out, procs):
    ha, ra = C.rows_of(da)
    hb, rb = C.rows_of(db)
    if [r['window_id'] for r in ra] != [r['window_id'] for r in rb] or not ha['model'].get('checkpoint_sha256') or ha['model']['checkpoint_sha256'] != hb['model'].get('checkpoint_sha256'):
        print('NOT_COMPARABLE windows or checkpoint differ')
        return None
    jobs = [(da, db, x, y) for x, y in zip(ra, rb)]
    with ProcessPoolExecutor(procs) as ex:
        parts = list(ex.map(one, jobs))
    r, per = summary(parts)
    r.update(name=name, checkpoint_sha256=ha['model']['checkpoint_sha256'], labels_read=False,
             a={'ledger': ha['ledger_jsonl_sha256'], 'packing': ha['packing'], 'batch': ha['batch_size'], 'device': ha['flags'].get('device_name')},
             b={'ledger': hb['ledger_jsonl_sha256'], 'packing': hb['packing'], 'batch': hb['batch_size'], 'device': hb['flags'].get('device_name')})
    above = [{'window': x['window_id'], 'n': len(p['equal']), **{k: int(per[k][i]) for k in per}} for i, (x, p) in enumerate(zip(ra, parts)) if any(per[k][i] for k in per)]
    with open(out, 'x', encoding='utf-8') as f:
        f.write(json.dumps(dict(r, windows_above=above), indent=1, sort_keys=True) + '\n')
    print('FULL ' + json.dumps(r, sort_keys=True), flush=True)
    return r


def made_up(n=8):
    g = np.random.default_rng(7)
    p = g.random((n, 64))
    p = (p / p.sum(1, keepdims=True)).astype(np.float32)
    t = g.random((n, 64, 30, 2)).astype(np.float32)
    ids = np.argsort(-p, axis=1, kind='stable')[:, :6].astype(np.int64)
    return {'probs': p, 'traj': t, 'top1': p.argmax(1), 'kept_ids': ids, 'kept_traj': np.take_along_axis(t, ids[:, :, None, None], 1)}


def selftest():
    a, ok = made_up(), {}

    def case(name, edit, want):
        b = {k: v.copy() for k, v in a.items()}
        edit(b)
        r = summary([measure(a, b)])[0]
        got = {k: r[k] for k in want}
        ok[name] = got == want
        if got != want:
            print('  got', got, 'want', want)

    def shift(b, j, q, mm):
        b['traj'][j, q, 11, 0] += mm / 1e3
        b['kept_traj'] = np.take_along_axis(b['traj'], b['kept_ids'][:, :, None, None], 1)
    zero = {'top1_changes': 0, 'kept_set_changes': 0, 'kept_order_changes': 0, 'top1_above_0.1mm': 0, 'kept_above_0.1mm': 0, 'all64_above_0.1mm': 0}
    case('equal ledgers', lambda b: None, dict(zero, bitwise_equal_actions=8))
    case('2 mm outside the kept six', lambda b: shift(b, 2, int(np.argmin(a['probs'][2])), 2), dict(zero, **{'all64_above_0.1mm': 1, 'all64_above_1mm': 1, 'bitwise_equal_actions': 7}))
    case('0.5 mm on a kept one that is not Top-1', lambda b: shift(b, 3, int(a['kept_ids'][3, 4]), .5), dict(zero, **{'kept_above_0.1mm': 1, 'kept_above_1mm': 0, 'all64_above_0.1mm': 1}))
    case('2 mm on Top-1', lambda b: shift(b, 4, int(a['top1'][4]), 2), dict(zero, **{'top1_above_0.1mm': 1, 'top1_above_1mm': 1, 'kept_above_0.1mm': 1, 'kept_above_1mm': 1, 'all64_above_0.1mm': 1, 'all64_above_1mm': 1}))

    def swap(b):
        b['kept_ids'][1, [2, 3]] = b['kept_ids'][1, [3, 2]]
        b['kept_traj'][1, [2, 3]] = b['kept_traj'][1, [3, 2]]
    case('another order of the same six is no gap', swap, dict(zero, kept_order_changes=1))

    def other(b):
        b['kept_ids'][5, 5] = int(np.argmin(a['probs'][5]))
        b['kept_traj'] = np.take_along_axis(b['traj'], b['kept_ids'][:, :, None, None], 1)
    case('another set of six', other, dict(zero, kept_set_changes=1))

    def top(b):
        b['probs'][6, a['kept_ids'][6, 1]] = 1.0
        b['top1'] = b['probs'].argmax(1)
    case('another Top-1', top, dict(zero, **{'top1_changes': 1, 'top1_above_0.1mm': 1, 'top1_same_number_above_0.1mm': 0}))
    b = {k: v.copy() for k, v in a.items()}
    b['kept_ids'][0, 1] = b['kept_ids'][0, 0]
    try:
        measure(a, b)
        ok['a number kept twice is refused'] = False
    except ValueError:
        ok['a number kept twice is refused'] = True
    for k, v in ok.items():
        print('PASS' if v else 'FAIL', 'SELFTEST', k)
    return all(ok.values())


if __name__ == '__main__':
    if not selftest():
        sys.exit(3)
    if len(sys.argv) > 1:
        da, db, name, out, procs = sys.argv[1:6]
        r = run(Path(da), Path(db), name, Path(out), int(procs))
        if r is None:
            sys.exit(4)
        bad = [k for k, v in (z.split('=', 1) for z in sys.argv[6:]) if str(r.get(k)) != v]
        print('NAMED_VALUES %d of %d hold %s' % (len(sys.argv) - 6 - len(bad), len(sys.argv) - 6, bad))
        sys.exit(5 if bad else 0)
EOF_8
echo '0e9b8e4b93d6f7694f2b54e40f37d25f9a540b6db6815934117244c128c6913b  full_compare_s08/full_compare_r2.py' | sha256sum -c --quiet
test ! -e $P/full_compare_s08/listed_count.py
cat > $P/full_compare_s08/listed_count.py <<'EOF_9'
"""Prints how many actions of a full_compare_r2.py result are above 1 mm over the 64 trajectories, and how many change Top-1."""
import json
import sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
print(d['all64_above_1mm'], d['top1_changes'])
EOF_9
echo '632df5909f1ccfafdc8bb10b054a575cf22bd6ea09044a12436a961823fb8cff  full_compare_s08/listed_count.py' | sha256sum -c --quiet
test ! -e $P/full_compare_s08/top1_gap.py
cat > $P/full_compare_s08/top1_gap.py <<'EOF_10'
"""Supplement CL1017-27 section 1 item 2: per-action gap of the Top-1 trajectory (30 scoring frames, xy) between two stored ledgers.  CPU, no labels.
usage: python -B top1_gap.py OUT.json NAME:pair:DIR_A:DIR_B ... NAME:originals:DIR     (no arguments: self-test)
Top-1 of each pass is recomputed from its stored 64 probabilities (highest value, lowest index at a tie, design section 10.3 item 2) and must equal the
stored one.  e(a) is the largest distance over the 30 frames between the Top-1 trajectories of the two passes, each with its own Top-1.
Reported: actions above 0.1 mm, above 1 mm, the largest; and the largest 64-trajectory gap, which must equal the one of compare_ledgers.py."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_ledgers as C  # noqa: E402


def top1_xy(a):
    p = a['probs'].astype(np.float64)
    t = p.argmax(axis=1)
    if p.shape[1] != 64 or a['traj'].shape[1:] != (64, 30, 2) or not np.array_equal(t, a['top1'].astype(np.int64)):
        raise ValueError('stored Top-1 or shapes differ from the rule')
    return a['traj'].astype(np.float64)[np.arange(len(t)), t], t


def gaps(a, b):
    xa, ta = top1_xy(a)
    xb, tb = top1_xy(b)
    return np.sqrt(((xa - xb) ** 2).sum(-1)).max(axis=1), C.xy_gap(a['traj'], b['traj']), ta != tb


def report(name, parts, windows):
    e, g, ch = (np.concatenate([p[k] for p in parts]) for k in range(3))
    return {'name': name, 'windows': windows, 'actions': len(e), 'top1_above_0.1mm': int((e > C.INVESTIGATE).sum()), 'top1_above_1mm': int((e > C.LINE).sum()), 'top1_max_mm': float(e.max()) * 1e3,
            'top1_median_mm': float(np.median(e)) * 1e3, 'top1_changes': int(ch.sum()), 'all64_above_0.1mm': int((g > C.INVESTIGATE).sum()), 'all64_above_1mm': int((g > C.LINE).sum()), 'all64_max_mm': float(g.max()) * 1e3}


def one(spec):
    name, kind, *dirs = spec.split(':')
    ha, ra = C.rows_of(dirs[0])
    if kind == 'pair':
        hb, rb = C.rows_of(dirs[1])
        if ha['window_order'] != hb['window_order']:
            raise ValueError('windows differ')
        parts = []
        for x, y in zip(ra, rb):
            a, sa = C.shard(dirs[0], x)
            b, sb = C.shard(dirs[1], y)
            if any(not np.array_equal(a[k], b[k]) for k in ('a_type', 'o_slot', 'i_index')) or sa['tensor_sha256'] != sb['tensor_sha256']:
                raise ValueError('actions differ')
            parts.append(gaps(a, b))
        return [report(name, parts, len(ra))]
    rows = {'alone_vs_first': (0, 1), 'alone_vs_last': (0, 2), 'first_vs_last': (1, 2)}
    parts = {k: [] for k in rows}
    for x in ra:
        a, _ = C.shard(dirs[0], x)
        for k, (i, j) in rows.items():
            parts[k].append(gaps(*({f: a[f][q:q + 1] for f in C.KEYS} for q in (i, j))))
    return [report('%s_%s' % (name, k), v, len(ra)) for k, v in parts.items()]


def selftest():
    r = np.random.default_rng(7)
    p = r.random((5, 64)).astype(np.float32)
    a = {'probs': p, 'traj': r.random((5, 64, 30, 2)).astype(np.float32), 'top1': p.argmax(1)}
    cp = lambda: {k: v.copy() for k, v in a.items()}
    res = {}
    e, g, ch = gaps(a, cp())
    res['equal ledgers give zero'] = not e.any() and not g.any() and not ch.any()
    b = cp()
    other = (b['top1'][2] + 1) % 64
    b['traj'][2, other, 7, 0] += 0.002
    e, g, ch = gaps(a, b)
    res['a change outside Top-1 is seen only over 64'] = not e.any() and int((g > C.LINE).sum()) == 1
    b = cp()
    b['traj'][3, b['top1'][3], 29, 1] += 0.0005
    e, g, ch = gaps(a, b)
    res['a 0.5 mm change of Top-1 in the last frame counts above 0.1 mm, not above 1 mm'] = int((e > C.INVESTIGATE).sum()) == 1 and not (e > C.LINE).any() and e.argmax() == 3
    b = cp()
    b['probs'][1, (b['top1'][1] + 5) % 64] = 2.0
    b['top1'] = b['probs'].argmax(1)
    e, g, ch = gaps(a, b)
    res['a changed Top-1 compares two different trajectories'] = ch.tolist() == [False, True, False, False, False] and e[1] > 0.01 and not g.any()
    b = cp()
    b['top1'][0] = (b['top1'][0] + 1) % 64
    try:
        gaps(a, b)
        res['a stored Top-1 against the rule is refused'] = False
    except ValueError:
        res['a stored Top-1 against the rule is refused'] = True
    for k, v in res.items():
        print('PASS' if v else 'FAIL', 'SELFTEST', k)
    return all(res.values())


if __name__ == '__main__':
    if not selftest():
        sys.exit(3)
    if len(sys.argv) > 1:
        out = [x for spec in sys.argv[2:] for x in one(spec)]
        Path(sys.argv[1]).write_text(json.dumps(out, indent=1, sort_keys=True) + '\n', encoding='utf-8')
        for x in out:
            print('TOP1 ' + json.dumps(x, sort_keys=True))
        print('TOP1_ALL_END')
EOF_10
echo 'f08e0d197af12bcc7c15649537c78da030792837e617a65798ae0cde5e08fff8  full_compare_s08/top1_gap.py' | sha256sum -c --quiet
test ! -e $P/jobs/prod_s08_gpu1/ORDER.txt
cat > $P/jobs/prod_s08_gpu1/ORDER.txt <<'EOF_11'
prod_formal_s08 2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f afc948457db0a82c939a15cb099ce6af6fcd0db79c1bbb7d5548b73180dc1c09 13568 0
prod_certificate_s08 511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c 5fe6d50fbd305b28ccb0e841f36fecd78413f51474a337b37ef7633be3297af8 8192 8192
EOF_11
echo '10a45a847c28e0a8b310a252ea730ce64edfd900af681ae793ed70924de248df  jobs/prod_s08_gpu1/ORDER.txt' | sha256sum -c --quiet
test ! -e $P/jobs/prod_s08_gpu1/prod_certificate_s08.json
cat > $P/jobs/prod_s08_gpu1/prod_certificate_s08.json <<'EOF_12'
{
 "batch": 1,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/prod_certificate_s08",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_08_118_GPU1.json",
 "formal_config_sha256": "602c88d17e32abe6e1d76499e468a2cd7589a9c3a92364a1c02ccd30d38f4f45",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_08_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "prod_certificate_s08",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_certificate_s08",
 "out_free_min": 500000000000,
 "packing": "certificate",
 "purpose": "production",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "release": "/home/thsxw/mtr_eval_118_20261212/prod_r1/release/prod_certificate_s08.json",
 "schema": "cl829-mtr-ledger-job-v1",
 "second_card": {
  "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_08_118_GPU0.json",
  "formal_config_sha256": "4b12168976da121d01302821cde1348c6124911af470a657e2f1e91ad5e7550d",
  "gpu_uuid": "GPU-24d17003-cd42-7adc-fa80-2da689e6f151",
  "workers": 8
 },
 "seed": 20261008,
 "selection": "all",
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/prod_certificate_s08",
 "status_s": 300,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 8
}
EOF_12
echo '511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c  jobs/prod_s08_gpu1/prod_certificate_s08.json' | sha256sum -c --quiet
test ! -e $P/jobs/prod_s08_gpu1/prod_formal_s08.json
cat > $P/jobs/prod_s08_gpu1/prod_formal_s08.json <<'EOF_13'
{
 "batch": 128,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/prod_formal_s08",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_08_118_GPU1.json",
 "formal_config_sha256": "602c88d17e32abe6e1d76499e468a2cd7589a9c3a92364a1c02ccd30d38f4f45",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_08_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "prod_formal_s08",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_formal_s08",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "production",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "release": "/home/thsxw/mtr_eval_118_20261212/prod_r1/release/prod_formal_s08.json",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261008,
 "selection": "all",
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/prod_formal_s08",
 "status_s": 300,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 2
}
EOF_13
echo '2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f  jobs/prod_s08_gpu1/prod_formal_s08.json' | sha256sum -c --quiet
test ! -e $P/release/prod_certificate_s08.json
cat > $P/release/prod_certificate_s08.json <<'EOF_14'
{
 "job_core_sha256": "5fe6d50fbd305b28ccb0e841f36fecd78413f51474a337b37ef7633be3297af8",
 "release_doc_sha256": "079bfc3465cc1d672ddb2ab98005e69dd5b4f035ca1e6b309fab532afc4e47e6",
 "schema": "cl829-mtr-ledger-release-v1",
 "seed": 20261008
}
EOF_14
echo 'ab5bfe90cc8f284a84158b100974c465f524f75fd9c2847e84ca182061b77faf  release/prod_certificate_s08.json' | sha256sum -c --quiet
test ! -e $P/release/prod_formal_s08.json
cat > $P/release/prod_formal_s08.json <<'EOF_15'
{
 "job_core_sha256": "afc948457db0a82c939a15cb099ce6af6fcd0db79c1bbb7d5548b73180dc1c09",
 "release_doc_sha256": "079bfc3465cc1d672ddb2ab98005e69dd5b4f035ca1e6b309fab532afc4e47e6",
 "schema": "cl829-mtr-ledger-release-v1",
 "seed": 20261008
}
EOF_15
echo '7b54f40345797c68da5cecf47833a731481db33c29acdb734e55f6e2ce2f85ce  release/prod_formal_s08.json' | sha256sum -c --quiet
test ! -e $P/tools/after_prod_s08.sh
cat > $P/tools/after_prod_s08.sh <<'EOF_16'
# after both read-backs of the production: full comparison (CPU), then the double-precision cause run (GPU1).  Once; both folders keep their results.
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
S=s08
exec 9> $P/cause_full_s08/AFTER.lock
flock -n 9 || { echo "another run is alive"; exit 9; }
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for I in $(seq 1 11520); do
  grep -q "prod_certificate_$S \(READBACK_EXIT\|NOT_READ_BACK\)" $P/log/prod_s08_gpu1/readback.log 2> /dev/null && break
  sleep 60
done
for K in prod_formal_$S prod_certificate_$S; do
  grep -q "$K READBACK_EXIT 0$" $P/log/prod_s08_gpu1/readback.log || { echo "$(date -Is) AFTER_END STOPPED: $K was not read back"; exit 1; }
done
cd $P/full_compare_s08 || exit 2
if [ ! -f FULL_formal_vs_certificate_$S.json ]; then
  echo "$(date -Is) full start"
  nice -n 10 $PY -B full_compare_r2.py $L/prod_formal_$S $L/prod_certificate_$S formal_vs_certificate_$S FULL_formal_vs_certificate_$S.json 6 windows=2915 actions=2563170 labels_read=False > FULL.out 2>&1
  RC=$?
  echo "$(date -Is) FULL_EXIT $RC"
  [ $RC -eq 0 ] || { echo "$(date -Is) AFTER_END STOPPED: full comparison"; exit 1; }
fi
read -r LISTED CHANGED < <($PY -B listed_count.py FULL_formal_vs_certificate_$S.json | tr -d '\r')
echo "$(date -Is) listed above 1 mm $LISTED, Top-1 changes $CHANGED"
if [ "$LISTED" = 0 ] && [ "$CHANGED" = 0 ]; then echo "$(date -Is) AFTER_END NOTHING_TO_TEST"; exit 0; fi
cd $P/cause_full_s08 || exit 2
echo "$LISTED" > LISTED.txt
bash run.sh >> RUN.log 2>&1 < /dev/null
RC=$?
echo "$(date -Is) AFTER_END CAUSE_EXIT $RC"
exit $RC
EOF_16
echo '0c53c8dfe7e90d65ea1d0045818bea9d5f83ae30984ca2ffa89fab1d9f9f6125  tools/after_prod_s08.sh' | sha256sum -c --quiet
test ! -e $P/tools/chain_prod_s08.sh
cat > $P/tools/chain_prod_s08.sh <<'EOF_17'
# usage: bash chain_prod.sh SET CARD_UUID     Runs the production jobs of jobs/SET/ORDER.txt one after another on one card of 118.
# A job that ends with a failed worker (3) is continued with the same command, at most twice: the program keeps every shard whose digest is right.
# A busy card (4) is waited for, 120 s at a time, at most a day; nothing is started beside another process.  Any other end stops the chain.
set -u
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
PAUSE=60
SET=$1
CARD=$2
L=$P/log/$SET
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261008 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
cd "$P" || exit 2
while read -r JOB SHA CORE MIB SECOND; do
  [ -f $P/log/checks_gpu0_s08_w2/K4_PASS.txt ] || SECOND=0          # the second card only after the two-card control
  WAITS=0
  FAILS=0
  while :; do
    echo "$(date -Is) start $JOB waits $WAITS failures $FAILS second_card_mib $SECOND"
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u tools/ledger_4090_s08_pc.py supervise --job "jobs/$SET/$JOB.json" --job-sha256 "$SHA" --gpu-increment-mib "$MIB" --second-increment-mib "$SECOND" >> "$L/$JOB.out" 2>> "$L/$JOB.err" < /dev/null
    RC=$?
    if [ $RC -eq 4 ] && [ $WAITS -lt 1440 ]; then WAITS=$((WAITS+1)); sleep $PAUSE; continue; fi
    if [ $RC -eq 3 ] && [ $FAILS -lt 2 ]; then FAILS=$((FAILS+1)); SECOND=0; sleep 10; continue; fi
    break
  done
  echo "$RC" > "$L/$JOB.rc"
  echo "$(date -Is) end $JOB rc $RC"
  if [ $RC -ne 0 ]; then echo "$(date -Is) CHAIN_STOPPED at $JOB"; exit 1; fi
done < "$P/jobs/$SET/ORDER.txt"
echo "$(date -Is) CHAIN_COMPLETE"
EOF_17
echo '7da571f6320b9cf48ecca02a30dc576bed2c3e25f99de8d0fb650226154b17bc  tools/chain_prod_s08.sh' | sha256sum -c --quiet
test ! -e $P/tools/readback_s08.sh
cat > $P/tools/readback_s08.sh <<'EOF_18'
# full read-back of each production ledger once its exit code 0 is there; CPU only
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
cd $P/chain_r3/tools || exit 2
for i in $(seq 1 5760); do [ -f $P/log/prod_s08_gpu1/prod_formal_s08.rc ] && break; sleep 60; done
if [ "$(cat $P/log/prod_s08_gpu1/prod_formal_s08.rc 2>/dev/null)" = 0 ]; then
  nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B readback_ledger.py /home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_formal_s08 2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f /home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 2915 2563170 $P/log/prod_s08_gpu1/READBACK_prod_formal_s08.json > $P/log/prod_s08_gpu1/READBACK_prod_formal_s08.out 2>&1
  RC=$?
  echo "$(date -Is) prod_formal_s08 READBACK_EXIT $RC"
else
  echo "$(date -Is) prod_formal_s08 NOT_READ_BACK"
fi
for i in $(seq 1 5760); do [ -f $P/log/prod_s08_gpu1/prod_certificate_s08.rc ] && break; sleep 60; done
if [ "$(cat $P/log/prod_s08_gpu1/prod_certificate_s08.rc 2>/dev/null)" = 0 ]; then
  nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B readback_ledger.py /home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_certificate_s08 511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c /home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 2915 2563170 $P/log/prod_s08_gpu1/READBACK_prod_certificate_s08.json > $P/log/prod_s08_gpu1/READBACK_prod_certificate_s08.out 2>&1
  RC=$?
  echo "$(date -Is) prod_certificate_s08 READBACK_EXIT $RC"
else
  echo "$(date -Is) prod_certificate_s08 NOT_READ_BACK"
fi
EOF_18
echo 'b5a0302d05c8d02f9506d43ba61afefea2d722bbc663d30948ebf41ca668ae1e  tools/readback_s08.sh' | sha256sum -c --quiet
echo FILES_OK 19
setsid nohup bash tools/chain_prod_s08.sh prod_s08_gpu1 $CARD > log/prod_s08_gpu1/chain.log 2>&1 < /dev/null &
echo "CHAIN_PID $!"
setsid nohup bash tools/readback_s08.sh > log/prod_s08_gpu1/readback.log 2>&1 < /dev/null &
echo "READBACK_PID $!"
setsid nohup bash tools/after_prod_s08.sh > log/prod_s08_gpu1/after.log 2>&1 < /dev/null &
echo "AFTER_PID $!"
sleep 100
cat log/prod_s08_gpu1/chain.log
tail -n 4 log/prod_s08_gpu1/*.out | cut -c1-500
tail -c 600 log/prod_s08_gpu1/*.err
nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
echo START_DONE
