nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
set -eu
umask 077
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
date -Is
[ "$(hostname)" = newslab-118-server ]
cd $P
sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK
echo '9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79  tools/ledger_4090_s07_pc.py' | sha256sum -c --quiet
df -BG --output=avail /home/thsxw/labdrive_home $P | tail -2
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_future128_s07
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_formal_off_s07
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_formal_perm_s07
test ! -e ctl/gpu1_future128_s07
test ! -e ctl/gpu1_formal_off_s07
test ! -e ctl/gpu1_formal_perm_s07
echo '25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276  jobs/checks_gpu1_s07/gpu1_cert_off_s07.json' | sha256sum -c --quiet
echo 'c1e65d2c7ac88c0fba6d6e018d7562a4e42c2e522ed6963a99e5f2853140f29f  jobs/checks_gpu1_s07/gpu1_formal_batch64_s07.json' | sha256sum -c --quiet
echo 'b175f0a361464bd131935ec8fa7047641f0b60d21b6a40f33f38483d0d2fcc2b  jobs/checks_gpu1_s07/gpu1_future1_s07.json' | sha256sum -c --quiet
echo '99c75e7e382741b6718cd7fd47abf2de53be105ea0b0dcb2030b1d6a68dcaeda  jobs/checks_gpu1_s07/gpu1_originals_s07.json' | sha256sum -c --quiet
test -f /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_cert_off_s07/LEDGER.jsonl
test -f /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_formal_batch64_s07/LEDGER.jsonl
mkdir log/checks_gpu1_s07_w2 jobs/checks_gpu1_s07_w2 diag_64_s07_w2
test ! -e $P/diag_64_s07_w2/compare_ledgers.py
cat > $P/diag_64_s07_w2/compare_ledgers.py <<'EOF_0'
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
echo '8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d  diag_64_s07_w2/compare_ledgers.py' | sha256sum -c --quiet
test ! -e $P/diag_64_s07_w2/count_over.py
cat > $P/diag_64_s07_w2/count_over.py <<'EOF_1'
"""Prints the number of actions above 0.1 mm of a gap_profile.py record; refuses if its list has another length."""
import json
import sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
if d['above_0.1mm'] != len(d['over']):
    sys.exit('REFUSED: list length')
print(d['above_0.1mm'])
EOF_1
echo '9444f43d0417fc3449717af9873163516b8561a846e7a1f0dd60c374e1b87c57  diag_64_s07_w2/count_over.py' | sha256sum -c --quiet
test ! -e $P/diag_64_s07_w2/diag_float64_s07.py
cat > $P/diag_64_s07_w2/diag_float64_s07.py <<'EOF_2'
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
    profile, cert_dir, out_path, fixed = json.loads(raw), Path(second['out']), Path(v[6]), int(v[7])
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
EOF_2
echo '5c211f809f2731c842a9997c4357a8b458aea0aa56691c8ce909996a286b3a66  diag_64_s07_w2/diag_float64_s07.py' | sha256sum -c --quiet
test ! -e $P/diag_64_s07_w2/diag_map_selection_s07.py
cat > $P/diag_64_s07_w2/diag_map_selection_s07.py <<'EOF_3'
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
import ledger_4090_s07_pc as L  # noqa: E402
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
EOF_3
echo '95232e590b56c84c44deb3b7ea312e01fd93dd0f9f5a63cb7c36d087371ac690  diag_64_s07_w2/diag_map_selection_s07.py' | sha256sum -c --quiet
test ! -e $P/diag_64_s07_w2/gap_profile.py
cat > $P/diag_64_s07_w2/gap_profile.py <<'EOF_4'
"""Where two ledgers of the same windows differ by more than the registered lines.  CPU, numpy only, no labels, read-only on both ledgers.
usage: python -B gap_profile.py A_DIR B_DIR OUT.json NAME
Digests are checked as in compare_ledgers.py (same folder).  Reported:
 - per action above 0.1 mm (max over 64 queries and 30 frames): window, action key, position in its batch of A, the queries above 0.1 mm with
   their largest gap, probability and whether they are kept / Top-1;
 - distribution of the per-action gap and of the per-query gap;
 - registered label-free quantities of Amendment 03 section 3 in the MTR form: e(a) = mean over 30 frames of the Top-1 displacement,
   e6(a) = largest per-query mean displacement over the 64 queries;
 - gap against position inside A's batch (0..127), to see whether the difference depends on position."""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_ledgers as C


def main(v):
    da, db, out, name = Path(v[0]), Path(v[1]), Path(v[2]), v[3]
    ha, ra = C.rows_of(da)
    hb, rb = C.rows_of(db)
    if [r['window_id'] for r in ra] != [r['window_id'] for r in rb]:
        raise SystemExit('windows differ')
    over, gaps, qgaps, e_top, e_64, pos = [], [], [], [], [], []
    for x, y in zip(ra, rb):
        a, sa = C.shard(da, x)
        b, sb = C.shard(db, y)
        if sa['tensor_sha256'] != sb['tensor_sha256']:
            raise SystemExit('input tensors differ')
        n = len(a['top1'])
        d = np.sqrt(((a['traj'].astype(np.float64) - b['traj'].astype(np.float64)) ** 2).sum(-1))      # (n, 64, 30)
        q = d.max(axis=2)
        g = q.max(axis=1)
        where = a['run_position'] if 'run_position' in a else np.arange(n)
        gaps.append(g)
        qgaps.append(q.reshape(-1))
        row = np.arange(n)
        e_top.append(np.sqrt(((a['traj'][row, a['top1']].astype(np.float64) - b['traj'][row, b['top1']].astype(np.float64)) ** 2).sum(-1)).mean(axis=1))
        e_64.append(d.mean(axis=2).max(axis=1))
        pos.append(where % ha['batch_size'] if ha.get('batch_size') else where)
        for j in np.flatnonzero(g > C.INVESTIGATE):
            qs = np.flatnonzero(q[j] > C.INVESTIGATE)
            over.append({'window': x['window_id'], 'kind': int(a['a_type'][j]), 'slot': int(a['o_slot'][j]), 'cand': int(a['i_index'][j]), 'row': int(j), 'batch_position': int(where[j] % ha['batch_size']),
                         'gap_mm': float(g[j] * 1000), 'queries_above': [{'q': int(k), 'gap_mm': float(q[j, k] * 1000), 'prob': float(a['probs'][j, k]), 'kept': bool(k in a['kept_ids'][j]), 'top1': bool(k == a['top1'][j])}
                                                                     for k in qs[np.argsort(-q[j, qs])][:8]], 'n_queries_above': int(len(qs)), 'median_query_gap_mm': float(np.median(q[j]) * 1000)})
    gaps, qgaps, e_top, e_64, pos = (np.concatenate(z) for z in (gaps, qgaps, e_top, e_64, pos))
    pct = lambda z: {str(p): float(np.percentile(z, p) * 1000) for p in (0, 50, 90, 99, 99.9, 100)}
    bins = {}
    for lo in range(0, int(pos.max()) + 1, 16):
        m = (pos >= lo) & (pos < lo + 16)
        if m.any():
            bins['%d-%d' % (lo, lo + 15)] = {'n': int(m.sum()), 'median_mm': float(np.median(gaps[m]) * 1000), 'above_0.1mm': int((gaps[m] > C.INVESTIGATE).sum())}
    res = {'pair': name, 'a': str(da), 'b': str(db), 'actions': len(gaps), 'above_0.1mm': int((gaps > C.INVESTIGATE).sum()), 'above_1mm': int((gaps > C.LINE).sum()),
           'queries': len(qgaps), 'queries_above_0.1mm': int((qgaps > C.INVESTIGATE).sum()), 'queries_above_1mm': int((qgaps > C.LINE).sum()),
           'gap_percentiles_mm': pct(gaps), 'query_gap_percentiles_mm': pct(qgaps), 'e_top1_percentiles_mm': pct(e_top), 'e_64_percentiles_mm': pct(e_64), 'by_batch_position': bins, 'over': over}
    out.write_text(json.dumps(res, indent=1, sort_keys=True) + '\n', encoding='utf-8')
    brief = {k: w for k, w in res.items() if k != 'over'}
    print('PROFILE ' + json.dumps(brief, sort_keys=True))
    for r in sorted(over, key=lambda r: -r['gap_mm'])[:60]:
        print('OVER %s row %d k%d s%d c%d pos %d gap %.3f nq %d median %.5f %s' % (r['window'][:10], r['row'], r['kind'], r['slot'], r['cand'], r['batch_position'], r['gap_mm'], r['n_queries_above'],
              r['median_query_gap_mm'], ' '.join('q%d:%.2f/p%.4f%s%s' % (z['q'], z['gap_mm'], z['prob'], 'K' if z['kept'] else '', 'T' if z['top1'] else '') for z in r['queries_above'][:4])))


if __name__ == '__main__':
    main(sys.argv[1:])
EOF_4
echo '80835da4dfa41524223ed8a4035eb6162f3d6fec23d8a5313792adfcc6b54ad2  diag_64_s07_w2/gap_profile.py' | sha256sum -c --quiet
test ! -e $P/diag_64_s07_w2/judge_float64_r2.py
cat > $P/diag_64_s07_w2/judge_float64_r2.py <<'EOF_5'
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
EOF_5
echo '85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f  diag_64_s07_w2/judge_float64_r2.py' | sha256sum -c --quiet
test ! -e $P/diag_64_s07_w2/run_diag_s07.sh
cat > $P/diag_64_s07_w2/run_diag_s07.sh <<'EOF_6'
# profile of each pair on the CPU; a pair with an action above 0.1 mm goes to the double-precision test and its five criteria.  Window names stay here.
set -u
E=/home/thsxw/mtr_eval_118_20261212
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
cd $P/diag_64_s07_w2 || exit 2
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
one() {     # NAME SECOND_LEDGER SECOND_JOB SECOND_SHA FIXED
  test -f $P/log/checks_gpu1_s07_w2/cmp/$1.rc && [ "$(cat $P/log/checks_gpu1_s07_w2/cmp/$1.rc)" = 0 ] || { echo "$1 NOT_COMPARED"; return 1; }
  env $ENVV CUDA_VISIBLE_DEVICES= nice -n 10 $PY -B gap_profile.py $O/gpu1_formal_off_s07 $O/$2 PROFILE_$1.json $1 > PROFILE_$1.out 2> PROFILE_$1.err || { echo "$1 PROFILE_FAILED"; return 1; }
  N=$($PY -B count_over.py PROFILE_$1.json) || return 1
  echo "$(date -Is) $1 above_0.1mm $N"
  [ "$N" -gt 0 ] || { echo "$1 NOTHING_OVER"; return 0; }
  for TRY in $(seq 1 1440); do
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u diag_float64_s07.py $P/jobs/checks_gpu1_s07_w2/gpu1_formal_off_s07.json 3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f PROFILE_$1.json $(sha256sum PROFILE_$1.json | cut -d" " -f1) $P/$3 $4 DIAG64_$1.json $5 > DIAG_$1.$TRY.out 2> DIAG_$1.$TRY.err < /dev/null
    RC=$?
    [ $RC -eq 4 ] || break
    sleep 60
  done
  echo "$(date -Is) $1 DIAG_EXIT $RC try $TRY"
  [ $RC -eq 0 ] || return 1
  env $ENVV CUDA_VISIBLE_DEVICES= $PY -B judge_float64_r2.py DIAG64_$1.json --selftest > JUDGE_$1.out 2>&1
  RC=$?
  echo "$(date -Is) $1 JUDGE_EXIT $RC"
  return $RC
}
BAD=0
one K6b gpu1_cert_off_s07 jobs/checks_gpu1_s07/gpu1_cert_off_s07.json 25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276 40 || BAD=1
one K5 gpu1_formal_perm_s07 jobs/checks_gpu1_s07_w2/gpu1_formal_perm_s07.json 2b814a72213d4e429b22df1e21e6b23f1fd4297470787b9c76ab8dd284dae9c5 10 || BAD=1
one K6a gpu1_formal_batch64_s07 jobs/checks_gpu1_s07/gpu1_formal_batch64_s07.json c1e65d2c7ac88c0fba6d6e018d7562a4e42c2e522ed6963a99e5f2853140f29f 10 || BAD=1
echo "$(date -Is) DIAG_ALL_END bad $BAD"
EOF_6
echo '2686c38de2066d7d11b3bfd7c886c2775ffbffdcee3cfb690c036315b5dcbfe1  diag_64_s07_w2/run_diag_s07.sh' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu1_s07_w2/ORDER.txt
cat > $P/jobs/checks_gpu1_s07_w2/ORDER.txt <<'EOF_7'
gpu1_future128_s07 d9290838a95d9e7d62032c30e7a6d2d0cb60c4d3e08269302eec6eed8fef8f09 13312
gpu1_formal_off_s07 3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f 13312
gpu1_formal_perm_s07 2b814a72213d4e429b22df1e21e6b23f1fd4297470787b9c76ab8dd284dae9c5 13312
EOF_7
echo 'af6e98a58587699f564cb240dc27625b61862e5c7ec17bbe1a4c0690de43d325  jobs/checks_gpu1_s07_w2/ORDER.txt' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu1_s07_w2/PAIRS.txt
cat > $P/jobs/checks_gpu1_s07_w2/PAIRS.txt <<'EOF_8'
K6b pair gpu1_formal_off_s07 gpu1_cert_off_s07
K5 pair gpu1_formal_off_s07 gpu1_formal_perm_s07
K6a pair gpu1_formal_off_s07 gpu1_formal_batch64_s07
EOF_8
echo '2154f120e8f82e19fbf078350e6a3a2b03c0b2b337c94530c3e0c967b4c39977  jobs/checks_gpu1_s07_w2/PAIRS.txt' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu1_s07_w2/gpu1_formal_off_s07.json
cat > $P/jobs/checks_gpu1_s07_w2/gpu1_formal_off_s07.json <<'EOF_9'
{
 "batch": 128,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu1_formal_off_s07",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_07_118_GPU1.json",
 "formal_config_sha256": "48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_07_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "gpu1_formal_off_s07",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_formal_off_s07",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "check",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261007,
 "selection": [
  0,
  91,
  182,
  273,
  364,
  455,
  546,
  637,
  728,
  819,
  910,
  1002,
  1093,
  1184,
  1275,
  1366,
  1457,
  1548,
  1639,
  1730,
  1821,
  1912,
  2004,
  2095,
  2186,
  2277,
  2368,
  2459,
  2550,
  2641,
  2732,
  2823
 ],
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu1_formal_off_s07",
 "status_s": 60,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 2
}
EOF_9
echo '3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f  jobs/checks_gpu1_s07_w2/gpu1_formal_off_s07.json' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu1_s07_w2/gpu1_formal_perm_s07.json
cat > $P/jobs/checks_gpu1_s07_w2/gpu1_formal_perm_s07.json <<'EOF_10'
{
 "batch": 128,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu1_formal_perm_s07",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_07_118_GPU1.json",
 "formal_config_sha256": "48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_07_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "gpu1_formal_perm_s07",
 "order": "permuted",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_formal_perm_s07",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "check",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261007,
 "selection": [
  0,
  91,
  182,
  273,
  364,
  455,
  546,
  637,
  728,
  819,
  910,
  1002,
  1093,
  1184,
  1275,
  1366,
  1457,
  1548,
  1639,
  1730,
  1821,
  1912,
  2004,
  2095,
  2186,
  2277,
  2368,
  2459,
  2550,
  2641,
  2732,
  2823
 ],
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu1_formal_perm_s07",
 "status_s": 60,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 2
}
EOF_10
echo '2b814a72213d4e429b22df1e21e6b23f1fd4297470787b9c76ab8dd284dae9c5  jobs/checks_gpu1_s07_w2/gpu1_formal_perm_s07.json' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu1_s07_w2/gpu1_future128_s07.json
cat > $P/jobs/checks_gpu1_s07_w2/gpu1_future128_s07.json <<'EOF_11'
{
 "batch": 128,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu1_future128_s07",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_07_118_GPU1.json",
 "formal_config_sha256": "48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "future",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_07_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "gpu1_future128_s07",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_future128_s07",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "check",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261007,
 "selection": [
  0,
  91,
  182,
  273,
  364,
  455,
  546,
  637,
  728,
  819,
  910,
  1002,
  1093,
  1184,
  1275,
  1366,
  1457,
  1548,
  1639,
  1730,
  1821,
  1912,
  2004,
  2095,
  2186,
  2277,
  2368,
  2459,
  2550,
  2641,
  2732,
  2823
 ],
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu1_future128_s07",
 "status_s": 60,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 2
}
EOF_11
echo 'd9290838a95d9e7d62032c30e7a6d2d0cb60c4d3e08269302eec6eed8fef8f09  jobs/checks_gpu1_s07_w2/gpu1_future128_s07.json' | sha256sum -c --quiet
test ! -e $P/tools/chain_checks_s07.sh
cat > $P/tools/chain_checks_s07.sh <<'EOF_12'
# usage: bash chain_checks.sh SET   (SET = checks_gpu1 | checks_gpu0).  Runs the jobs of jobs/SET/ORDER.txt one after another on that card,
# and each comparison of PAIRS.txt as soon as both ledgers exist.  Starts nothing on a card that has another process.
set -u
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
SET=$1
L=$P/log/$SET
case $SET in
 checks_gpu1_s07_w2) CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8;;
 checks_gpu0) CARD=GPU-24d17003-cd42-7adc-fa80-2da689e6f151;;
 *) echo "unknown set"; exit 2;;
esac
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
cd "$P"
mkdir -p "$L/cmp" "$P/ctl" "$P/spool" "$O"
compare() {
  while read -r NAME KIND A B; do
    test -e "$L/cmp/$NAME.rc" && continue
    test -f "$O/$A/LEDGER.jsonl" || continue
    if [ "$KIND" = pair ]; then
      test -f "$O/$B/LEDGER.jsonl" || continue
      env $ENVV CUDA_VISIBLE_DEVICES= $PY -B tools/compare_ledgers.py pair "$O/$A" "$O/$B" "$L/cmp/$NAME.json" "$NAME" > "$L/cmp/$NAME.out" 2> "$L/cmp/$NAME.err"
    else
      env $ENVV CUDA_VISIBLE_DEVICES= $PY -B tools/compare_ledgers.py originals "$O/$A" "$L/cmp/$NAME.json" "$NAME" > "$L/cmp/$NAME.out" 2> "$L/cmp/$NAME.err"
    fi
    echo $? > "$L/cmp/$NAME.rc"
    echo "$(date -Is) compare $NAME rc $(cat "$L/cmp/$NAME.rc")"
  done < "$P/jobs/$SET/PAIRS.txt"
}
while read -r JOB SHA MIB; do
  RC=4
  for TRY in $(seq 1 1440); do      # one reading a minute, at most a day
    if [ $TRY -eq 1 ] || [ $((TRY % 30)) -eq 0 ]; then echo "$(date -Is) start $JOB try $TRY"; fi
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u tools/ledger_4090_s07_pc.py supervise --job "jobs/$SET/$JOB.json" --job-sha256 "$SHA" --gpu-increment-mib "$MIB" >> "$L/$JOB.out" 2>> "$L/$JOB.err" < /dev/null
    RC=$?
    test $RC -eq 4 || break
    sleep 60
  done
  echo "$RC" > "$L/$JOB.rc"
  echo "$(date -Is) end $JOB rc $RC"
  if [ $RC -eq 4 ]; then echo "card busy, chain ends"; break; fi
  compare
done < "$P/jobs/$SET/ORDER.txt"
compare
nvidia-smi -i $CARD --query-gpu=memory.used --format=csv,noheader
date -Is > "$L/CHAIN_DONE"
EOF_12
echo '2f21cb0da4d866b1a9daad5b11a357b4cc76980f74d08c77363366febac4c928  tools/chain_checks_s07.sh' | sha256sum -c --quiet
echo FILES_OK 13
setsid nohup bash -c 'bash tools/chain_checks_s07.sh checks_gpu1_s07_w2 > log/checks_gpu1_s07_w2/chain.log 2>&1 < /dev/null; bash diag_64_s07_w2/run_diag_s07.sh > diag_64_s07_w2/RUN.log 2>&1 < /dev/null' > /dev/null 2>&1 < /dev/null &
echo "CHAIN_PID $!"
sleep 60
cat log/checks_gpu1_s07_w2/chain.log
tail -n 3 log/checks_gpu1_s07_w2/*.out | cut -c1-400
tail -c 600 log/checks_gpu1_s07_w2/*.err
echo START_DONE
