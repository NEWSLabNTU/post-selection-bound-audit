nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
set -eu
umask 077
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
date -Is
[ "$(hostname)" = newslab-118-server ]
cd $P
sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK
df -BG --output=avail /home/thsxw/labdrive_home $P | tail -2
test -f /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008/epoch=040-b0000000000000000.ckpt.replica
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_future128_s08
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_formal_off_s08
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_cert_off_s08
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_formal_perm_s08
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_formal_batch64_s08
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_future1_s08
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_originals_s08
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu0_formal_off_s08
test ! -e /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu0_cert_off_s08
test ! -e ctl/gpu1_future128_s08
test ! -e ctl/gpu1_formal_off_s08
test ! -e ctl/gpu1_cert_off_s08
test ! -e ctl/gpu1_formal_perm_s08
test ! -e ctl/gpu1_formal_batch64_s08
test ! -e ctl/gpu1_future1_s08
test ! -e ctl/gpu1_originals_s08
test ! -e ctl/gpu0_formal_off_s08
test ! -e ctl/gpu0_cert_off_s08
mkdir log/checks_gpu1_s08_w2 jobs/checks_gpu1_s08_w2 diag_64_s08_w2 log/checks_gpu0_s08_w2 jobs/checks_gpu0_s08_w2
test ! -e $P/../payload/A1_DERIVED_FROM_06_SEED08.json
cat > $P/../payload/A1_DERIVED_FROM_06_SEED08.json <<'EOF_0'
{"CONTEXT_ENCODER":{"DROPOUT_OF_ATTN":0.1,"D_MODEL":256,"NAME":"MTREncoder","NUM_ATTN_HEAD":8,"NUM_ATTN_LAYERS":6,"NUM_CHANNEL_IN_MLP_AGENT":256,"NUM_CHANNEL_IN_MLP_MAP":64,"NUM_INPUT_ATTR_AGENT":39,"NUM_INPUT_ATTR_MAP":29,"NUM_LAYER_IN_MLP_AGENT":3,"NUM_LAYER_IN_MLP_MAP":5,"NUM_LAYER_IN_PRE_MLP_MAP":3,"NUM_OF_ATTN_NEIGHBORS":7,"USE_LOCAL_ATTN":true},"MOTION_DECODER":{"CENTER_OFFSET_OF_MAP":[30.0,0.0],"DROPOUT_OF_ATTN":0.1,"D_MODEL":512,"INTENTION_POINTS_FILE":"/tmp3/thsxw_mtr_formal/artifacts/nuplan_intention_points.pkl","LOSS_WEIGHTS":{"cls":1.0,"reg":1.0,"vel":0.5},"MAP_D_MODEL":256,"NAME":"MTRDecoder","NMS_DIST_THRESH":2.5,"NUM_ATTN_HEAD":8,"NUM_BASE_MAP_POLYLINES":256,"NUM_DECODER_LAYERS":6,"NUM_FUTURE_FRAMES":60,"NUM_MOTION_MODES":6,"NUM_WAYPOINT_MAP_POLYLINES":128,"OBJECT_TYPE":["VEHICLE"]},"WEIGHT_DECAY":0.01,"cache_path":"/tmp3/thsxw_mtr_formal/nuplan_142_inputs","center_offset_of_map":[30.0,0.0],"ckpt_path":null,"debug":false,"defaults":[{"method":"autobot"}],"devices":[0],"eval_argoverse2":false,"eval_batch_size":512,"eval_nuscenes":false,"eval_waymo":false,"exp_name":"mtr-nuplan","future_len":60,"grad_clip_norm":1000.0,"learning_rate":0.0001,"learning_rate_sched":[22,24,26,28],"line_type":["lane","stop_sign","road_edge","road_line","crosswalk","speed_bump"],"load_num_workers":8,"lr_clip":1e-06,"lr_decay":0.5,"manually_split_lane":true,"map_range":100,"masked_attributes":["z_axis","size"],"max_data_num":[null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null],"max_epochs":40,"max_num_agents":32,"max_num_roads":768,"max_points_per_lane":20,"method":{"CONTEXT_ENCODER":{"DROPOUT_OF_ATTN":0.1,"D_MODEL":256,"NAME":"MTREncoder","NUM_ATTN_HEAD":8,"NUM_ATTN_LAYERS":6,"NUM_CHANNEL_IN_MLP_AGENT":256,"NUM_CHANNEL_IN_MLP_MAP":64,"NUM_INPUT_ATTR_AGENT":39,"NUM_INPUT_ATTR_MAP":29,"NUM_LAYER_IN_MLP_AGENT":3,"NUM_LAYER_IN_MLP_MAP":5,"NUM_LAYER_IN_PRE_MLP_MAP":3,"NUM_OF_ATTN_NEIGHBORS":7,"USE_LOCAL_ATTN":true},"MOTION_DECODER":{"DROPOUT_OF_ATTN":0.1,"D_MODEL":512,"INTENTION_POINTS_FILE":"/tmp3/thsxw_mtr_formal/artifacts/nuplan_intention_points.pkl","LOSS_WEIGHTS":{"cls":1.0,"reg":1.0,"vel":0.5},"MAP_D_MODEL":256,"NAME":"MTRDecoder","NMS_DIST_THRESH":2.5,"NUM_ATTN_HEAD":8,"NUM_BASE_MAP_POLYLINES":256,"NUM_DECODER_LAYERS":6,"NUM_MOTION_MODES":6,"NUM_WAYPOINT_MAP_POLYLINES":128},"WEIGHT_DECAY":0.01,"center_offset_of_map":[30.0,0.0],"eval_batch_size":512,"future_len":60,"grad_clip_norm":1000.0,"learning_rate":0.0001,"learning_rate_sched":[22,24,26,28],"lr_clip":1e-06,"lr_decay":0.5,"manually_split_lane":true,"map_range":100,"max_epochs":40,"max_num_agents":32,"max_num_roads":768,"max_points_per_lane":20,"model_name":"MTR","num_points_each_polyline":20,"object_type":["VEHICLE"],"only_train_on_ego":false,"optimizer":"AdamW","past_len":21,"point_sampled_interval":1,"scheduler":"lambdaLR","train_batch_size":64,"vector_break_dist_thresh":1.0,"weight_decay":0.01},"model_name":"MTR","num_points_each_polyline":20,"nuscenes_dataroot":"/mnt/nas3_rcp_enac_u0900_vita_scratch/datasets/Prediction-Dataset/nuscenes/nuscenes_root","object_type":["VEHICLE"],"only_train_on_ego":false,"optimizer":"AdamW","overwrite_cache":false,"past_len":21,"point_sampled_interval":1,"remove_outliers":false,"scheduler":"lambdaLR","seed":20261008,"starting_frame":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],"store_data_in_memory":false,"train_batch_size":64,"train_data_path":["/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0001","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0002","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0003","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0004","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0005","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0006","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0007","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0008","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0009","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0010","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0011","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0012","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0013","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0014","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0015","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0016","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0017","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0018","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0019","/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-0020"],"trajectory_sample_interval":1,"use_cache":true,"vector_break_dist_thresh":1.0,"weight_decay":0.01}
EOF_0
echo '04d51faca65d48f2f729d2d3bfc11eae30c9cac40d61f60720c928e1f944565b  ../payload/A1_DERIVED_FROM_06_SEED08.json' | sha256sum -c --quiet
test ! -e $P/../payload/WEIGHTS_08_E40.json
cat > $P/../payload/WEIGHTS_08_E40.json <<'EOF_1'
{
 "a1_eval_config": "/home/thsxw/mtr_eval_118_20261212/payload/A1_DERIVED_FROM_06_SEED08.json",
 "epoch": 40,
 "run_id": "00000000000000000000000000000008",
 "weights": "/home/thsxw/labdrive_home/mtr_formal/nuplan/20261008/epoch=040-b0000000000000000.ckpt.replica",
 "weights_sha256": "0000000000000000000000000000000000000000000000000000000000000008"
}
EOF_1
echo '8c4c0a03b1ff3e7a69c956a950ac19071def495042ab76a1b81c2084c226ba8e  ../payload/WEIGHTS_08_E40.json' | sha256sum -c --quiet
test ! -e $P/diag_64_s08_w2/compare_ledgers.py
cat > $P/diag_64_s08_w2/compare_ledgers.py <<'EOF_2'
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
EOF_2
echo '8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d  diag_64_s08_w2/compare_ledgers.py' | sha256sum -c --quiet
test ! -e $P/diag_64_s08_w2/count_over.py
cat > $P/diag_64_s08_w2/count_over.py <<'EOF_3'
"""Prints the number of actions above 0.1 mm of a gap_profile.py record; refuses if its list has another length."""
import json
import sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
if d['above_0.1mm'] != len(d['over']):
    sys.exit('REFUSED: list length')
print(d['above_0.1mm'])
EOF_3
echo '9444f43d0417fc3449717af9873163516b8561a846e7a1f0dd60c374e1b87c57  diag_64_s08_w2/count_over.py' | sha256sum -c --quiet
test ! -e $P/diag_64_s08_w2/diag_float64_s08.py
cat > $P/diag_64_s08_w2/diag_float64_s08.py <<'EOF_4'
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
EOF_4
echo '5e065cc21bb964840298f2a86baa2f656a0fdbfe5b3f046e4a2106b54ca827db  diag_64_s08_w2/diag_float64_s08.py' | sha256sum -c --quiet
test ! -e $P/diag_64_s08_w2/diag_map_selection_s08.py
cat > $P/diag_64_s08_w2/diag_map_selection_s08.py <<'EOF_5'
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
EOF_5
echo '106022eccb1f905d29f4500abc7772cb105b4a47cf04af3c0ff5b91d1b7852a5  diag_64_s08_w2/diag_map_selection_s08.py' | sha256sum -c --quiet
test ! -e $P/diag_64_s08_w2/gap_profile.py
cat > $P/diag_64_s08_w2/gap_profile.py <<'EOF_6'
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
EOF_6
echo '80835da4dfa41524223ed8a4035eb6162f3d6fec23d8a5313792adfcc6b54ad2  diag_64_s08_w2/gap_profile.py' | sha256sum -c --quiet
test ! -e $P/diag_64_s08_w2/judge_float64_r2.py
cat > $P/diag_64_s08_w2/judge_float64_r2.py <<'EOF_7'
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
EOF_7
echo '85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f  diag_64_s08_w2/judge_float64_r2.py' | sha256sum -c --quiet
test ! -e $P/diag_64_s08_w2/run_diag_s08.sh
cat > $P/diag_64_s08_w2/run_diag_s08.sh <<'EOF_8'
# profile of each pair on the CPU; a pair with an action above 0.1 mm goes to the double-precision test and its five criteria.  Window names stay here.
set -u
E=/home/thsxw/mtr_eval_118_20261212
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
cd $P/diag_64_s08_w2 || exit 2
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261008 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
one() {     # NAME SECOND_LEDGER SECOND_JOB SECOND_SHA FIXED
  test -f $P/log/checks_gpu1_s08_w2/cmp/$1.rc && [ "$(cat $P/log/checks_gpu1_s08_w2/cmp/$1.rc)" = 0 ] || { echo "$1 NOT_COMPARED"; return 1; }
  env $ENVV CUDA_VISIBLE_DEVICES= nice -n 10 $PY -B gap_profile.py $O/gpu1_formal_off_s08 $O/$2 PROFILE_$1.json $1 > PROFILE_$1.out 2> PROFILE_$1.err || { echo "$1 PROFILE_FAILED"; return 1; }
  N=$($PY -B count_over.py PROFILE_$1.json) || return 1
  echo "$(date -Is) $1 above_0.1mm $N"
  [ "$N" -gt 0 ] || { echo "$1 NOTHING_OVER"; return 0; }
  for TRY in $(seq 1 1440); do
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u diag_float64_s08.py $P/jobs/checks_gpu1_s08_w2/gpu1_formal_off_s08.json 372c87518ececf6008fb47dbaef3508657331bb852f448d72d50a91a0442ae5c PROFILE_$1.json $(sha256sum PROFILE_$1.json | cut -d" " -f1) $P/$3 $4 DIAG64_$1.json $5 > DIAG_$1.$TRY.out 2> DIAG_$1.$TRY.err < /dev/null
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
one K6b gpu1_cert_off_s08 jobs/checks_gpu1_s08_w2/gpu1_cert_off_s08.json bfde9c446dfb1c94b6a59bd5cfd6cf6d0a8f6ae6024767f4fe79066f359e5b84 40 || BAD=1
one K5 gpu1_formal_perm_s08 jobs/checks_gpu1_s08_w2/gpu1_formal_perm_s08.json 0fca83bd730299393641ae2d50a83e994df32b72b87a3b5f988199a5e09efef6 10 || BAD=1
one K6a gpu1_formal_batch64_s08 jobs/checks_gpu1_s08_w2/gpu1_formal_batch64_s08.json d8c188b2c978d360ec14df23acd3aa387555f222211f3b30d12efb9c0e69cf70 10 || BAD=1
echo "$(date -Is) DIAG_ALL_END bad $BAD"
EOF_8
echo 'a366091438ff56465a9caad995f45ba289961b68bfc3a818314121921d83e39f  diag_64_s08_w2/run_diag_s08.sh' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu0_s08_w2/ORDER.txt
cat > $P/jobs/checks_gpu0_s08_w2/ORDER.txt <<'EOF_9'
gpu0_formal_off_s08 35b488a6452a19a42a2f394c747c97dd963bbbf8a42d4723594190f41902347a 13312
gpu0_cert_off_s08 57ac4e7473647beaeb191da7ce997f112e0b444eb4e03b18fb401adf1fb247bb 6949
EOF_9
echo '089b99e936b98c7a24bfddf76c94e371ae4d0fab7a87bf1d3e55222874f35530  jobs/checks_gpu0_s08_w2/ORDER.txt' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu0_s08_w2/PAIRS.txt
cat > $P/jobs/checks_gpu0_s08_w2/PAIRS.txt <<'EOF_10'
K4f pair gpu1_formal_off_s08 gpu0_formal_off_s08
K4c pair gpu1_cert_off_s08 gpu0_cert_off_s08
EOF_10
echo '680837c3fe7e7c3903b2d560936d0fadbc591415c915be459365739441dd8f92  jobs/checks_gpu0_s08_w2/PAIRS.txt' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu0_s08_w2/gpu0_cert_off_s08.json
cat > $P/jobs/checks_gpu0_s08_w2/gpu0_cert_off_s08.json <<'EOF_11'
{
 "batch": 1,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "0000000000000000000000000000000000000000000000000000000000000008",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu0_cert_off_s08",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_08_118_GPU0.json",
 "formal_config_sha256": "4b12168976da121d01302821cde1348c6124911af470a657e2f1e91ad5e7550d",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-24d17003-cd42-7adc-fa80-2da689e6f151",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_08_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "gpu0_cert_off_s08",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu0_cert_off_s08",
 "out_free_min": 500000000000,
 "packing": "certificate",
 "purpose": "check",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261008,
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
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu0_cert_off_s08",
 "status_s": 60,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 8
}
EOF_11
echo '57ac4e7473647beaeb191da7ce997f112e0b444eb4e03b18fb401adf1fb247bb  jobs/checks_gpu0_s08_w2/gpu0_cert_off_s08.json' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu0_s08_w2/gpu0_formal_off_s08.json
cat > $P/jobs/checks_gpu0_s08_w2/gpu0_formal_off_s08.json <<'EOF_12'
{
 "batch": 128,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "0000000000000000000000000000000000000000000000000000000000000008",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu0_formal_off_s08",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_08_118_GPU0.json",
 "formal_config_sha256": "4b12168976da121d01302821cde1348c6124911af470a657e2f1e91ad5e7550d",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-24d17003-cd42-7adc-fa80-2da689e6f151",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_08_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "gpu0_formal_off_s08",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu0_formal_off_s08",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "check",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261008,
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
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu0_formal_off_s08",
 "status_s": 60,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 2
}
EOF_12
echo '35b488a6452a19a42a2f394c747c97dd963bbbf8a42d4723594190f41902347a  jobs/checks_gpu0_s08_w2/gpu0_formal_off_s08.json' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu1_s08_w2/ORDER.txt
cat > $P/jobs/checks_gpu1_s08_w2/ORDER.txt <<'EOF_13'
gpu1_future128_s08 42f63fe7d293efd97a829cbffe7a52975da85dba162540924764e8e9bd7b7e0d 13312
gpu1_formal_off_s08 372c87518ececf6008fb47dbaef3508657331bb852f448d72d50a91a0442ae5c 13312
gpu1_cert_off_s08 bfde9c446dfb1c94b6a59bd5cfd6cf6d0a8f6ae6024767f4fe79066f359e5b84 6949
gpu1_formal_perm_s08 0fca83bd730299393641ae2d50a83e994df32b72b87a3b5f988199a5e09efef6 13312
gpu1_formal_batch64_s08 d8c188b2c978d360ec14df23acd3aa387555f222211f3b30d12efb9c0e69cf70 10985
gpu1_future1_s08 0a92df9583fad370be0cbe08f8d934e2ea24659a4a3a24f79c200af88f4cf55b 2623
gpu1_originals_s08 b990de0c7432b50323d2e01245076157ae13baa5f093279f0b224094de473b59 13312
EOF_13
echo '2fc1d095de74b5ee9995ee53310cb85cdc1eeca54ebb7ce2534e65498d01c2e9  jobs/checks_gpu1_s08_w2/ORDER.txt' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu1_s08_w2/PAIRS.txt
cat > $P/jobs/checks_gpu1_s08_w2/PAIRS.txt <<'EOF_14'
K6b pair gpu1_formal_off_s08 gpu1_cert_off_s08
K5 pair gpu1_formal_off_s08 gpu1_formal_perm_s08
K6a pair gpu1_formal_off_s08 gpu1_formal_batch64_s08
K7 originals gpu1_originals_s08 -
EOF_14
echo '61f8ec001578b9476dc0b98bd954293ce8853085f08868f91d98942f6a1fdfee  jobs/checks_gpu1_s08_w2/PAIRS.txt' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu1_s08_w2/gpu1_cert_off_s08.json
cat > $P/jobs/checks_gpu1_s08_w2/gpu1_cert_off_s08.json <<'EOF_15'
{
 "batch": 1,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "0000000000000000000000000000000000000000000000000000000000000008",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu1_cert_off_s08",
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
 "name": "gpu1_cert_off_s08",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_cert_off_s08",
 "out_free_min": 500000000000,
 "packing": "certificate",
 "purpose": "check",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261008,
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
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu1_cert_off_s08",
 "status_s": 60,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 8
}
EOF_15
echo 'bfde9c446dfb1c94b6a59bd5cfd6cf6d0a8f6ae6024767f4fe79066f359e5b84  jobs/checks_gpu1_s08_w2/gpu1_cert_off_s08.json' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu1_s08_w2/gpu1_formal_batch64_s08.json
cat > $P/jobs/checks_gpu1_s08_w2/gpu1_formal_batch64_s08.json <<'EOF_16'
{
 "batch": 64,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "0000000000000000000000000000000000000000000000000000000000000008",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu1_formal_batch64_s08",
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
 "name": "gpu1_formal_batch64_s08",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_formal_batch64_s08",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "check",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261008,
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
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu1_formal_batch64_s08",
 "status_s": 60,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 3
}
EOF_16
echo 'd8c188b2c978d360ec14df23acd3aa387555f222211f3b30d12efb9c0e69cf70  jobs/checks_gpu1_s08_w2/gpu1_formal_batch64_s08.json' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu1_s08_w2/gpu1_formal_off_s08.json
cat > $P/jobs/checks_gpu1_s08_w2/gpu1_formal_off_s08.json <<'EOF_17'
{
 "batch": 128,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "0000000000000000000000000000000000000000000000000000000000000008",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu1_formal_off_s08",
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
 "name": "gpu1_formal_off_s08",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_formal_off_s08",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "check",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261008,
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
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu1_formal_off_s08",
 "status_s": 60,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 2
}
EOF_17
echo '372c87518ececf6008fb47dbaef3508657331bb852f448d72d50a91a0442ae5c  jobs/checks_gpu1_s08_w2/gpu1_formal_off_s08.json' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu1_s08_w2/gpu1_formal_perm_s08.json
cat > $P/jobs/checks_gpu1_s08_w2/gpu1_formal_perm_s08.json <<'EOF_18'
{
 "batch": 128,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "0000000000000000000000000000000000000000000000000000000000000008",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu1_formal_perm_s08",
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
 "name": "gpu1_formal_perm_s08",
 "order": "permuted",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_formal_perm_s08",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "check",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261008,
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
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu1_formal_perm_s08",
 "status_s": 60,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 2
}
EOF_18
echo '0fca83bd730299393641ae2d50a83e994df32b72b87a3b5f988199a5e09efef6  jobs/checks_gpu1_s08_w2/gpu1_formal_perm_s08.json' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu1_s08_w2/gpu1_future128_s08.json
cat > $P/jobs/checks_gpu1_s08_w2/gpu1_future128_s08.json <<'EOF_19'
{
 "batch": 128,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "0000000000000000000000000000000000000000000000000000000000000008",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu1_future128_s08",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_08_118_GPU1.json",
 "formal_config_sha256": "602c88d17e32abe6e1d76499e468a2cd7589a9c3a92364a1c02ccd30d38f4f45",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "future",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_08_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "gpu1_future128_s08",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_future128_s08",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "check",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261008,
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
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu1_future128_s08",
 "status_s": 60,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 2
}
EOF_19
echo '42f63fe7d293efd97a829cbffe7a52975da85dba162540924764e8e9bd7b7e0d  jobs/checks_gpu1_s08_w2/gpu1_future128_s08.json' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu1_s08_w2/gpu1_future1_s08.json
cat > $P/jobs/checks_gpu1_s08_w2/gpu1_future1_s08.json <<'EOF_20'
{
 "batch": 1,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "0000000000000000000000000000000000000000000000000000000000000008",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu1_future1_s08",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_08_118_GPU1.json",
 "formal_config_sha256": "602c88d17e32abe6e1d76499e468a2cd7589a9c3a92364a1c02ccd30d38f4f45",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "future",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_08_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "gpu1_future1_s08",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_future1_s08",
 "out_free_min": 500000000000,
 "packing": "certificate",
 "purpose": "check",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261008,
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
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu1_future1_s08",
 "status_s": 60,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 3
}
EOF_20
echo '0a92df9583fad370be0cbe08f8d934e2ea24659a4a3a24f79c200af88f4cf55b  jobs/checks_gpu1_s08_w2/gpu1_future1_s08.json' | sha256sum -c --quiet
test ! -e $P/jobs/checks_gpu1_s08_w2/gpu1_originals_s08.json
cat > $P/jobs/checks_gpu1_s08_w2/gpu1_originals_s08.json <<'EOF_21'
{
 "batch": 128,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "0000000000000000000000000000000000000000000000000000000000000008",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/gpu1_originals_s08",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_08_118_GPU1.json",
 "formal_config_sha256": "602c88d17e32abe6e1d76499e468a2cd7589a9c3a92364a1c02ccd30d38f4f45",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "originals",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_08_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "gpu1_originals_s08",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_originals_s08",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "check",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261008,
 "selection": "all",
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/gpu1_originals_s08",
 "status_s": 60,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 2
}
EOF_21
echo 'b990de0c7432b50323d2e01245076157ae13baa5f093279f0b224094de473b59  jobs/checks_gpu1_s08_w2/gpu1_originals_s08.json' | sha256sum -c --quiet
test ! -e $P/payload/EVAL_08_118_GPU0.json
cat > $P/payload/EVAL_08_118_GPU0.json <<'EOF_22'
{
  "fields": {
    "accelerator": {
      "value": "gpu"
    },
    "accumulate_grad_batches": {
      "value": 4
    },
    "approved_environment_exceptions": {
      "value": [
        {
          "kind": "metadata_missing",
          "metadata_version": null,
          "module": "lightning_fabric",
          "real_path": "/home/thsxw/cl820/cl823/venv/lib/python3.10/site-packages/lightning_fabric/__init__.py",
          "sha256": "548300ef35a4c4cfde13441afe22592a90caf89bee6030595bc299d267916835",
          "version_attribute": "2.6.6"
        },
        {
          "kind": "version_attribute_missing",
          "metadata_version": "0.4.3",
          "module": "metadrive",
          "real_path": "/home/thsxw/cl820/venv/lib/python3.10/site-packages/metadrive/__init__.py",
          "sha256": "ea8917520e4b3bec24959e03a3458b64c02837f6f6c5792a24cafcf6ce77c532",
          "version_attribute": null
        },
        {
          "kind": "version_attribute_missing",
          "metadata_version": "0.0.1",
          "module": "scenarionet",
          "real_path": "/home/thsxw/cl820/venv/lib/python3.10/site-packages/scenarionet/__init__.py",
          "sha256": "9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228",
          "version_attribute": null
        }
      ]
    },
    "approved_verification_rule_version": {
      "value": "__PENDING_DECISION__"
    },
    "benchmark": {
      "value": false
    },
    "bound_import_sha256": {
      "value": {
        "h5py/__init__.py": "d4a46803087247cef67ee34a4d98d797be2f55b1f9230bc5f8a1fa358f8d1b87",
        "numpy/__init__.py": "6ae17b070c0f70a8e3cad89a510a256942e5a1f37ea5feb120cec167ed2a6236",
        "pytorch_lightning/trainer/trainer.py": "1f3e0b423fb88e68dbb2b1852ed71bbbb59f4c4a136acfc9cb5b77679b8e0b7b",
        "torch/optim/adamw.py": "54299056b7745c162192132bb6028f3387c05ff4203518ff0240058584968312",
        "torch/optim/lr_scheduler.py": "e5618b99182cb3fcbf6155e5b6f00fd471a0933272db098c375bdb90a64b2084",
        "torch/serialization.py": "ce5bc5ca6a8faa2b5aee2c72ff1f1d4b02c2a2d82e96886de74ae9fc436a7f67"
      }
    },
    "bound_source_sha256": {
      "value": {
        "unitraj/configs/config.yaml": "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b",
        "unitraj/configs/method/MTR.yaml": "19c28e26ffffb543b899757cabf93766dacc30f8412bc2a4346855f06eed2c74",
        "unitraj/data_analysis.py": "98f46730b3fe3f60c93287f585ead39d0cd11f2b24692bb2f63d1170b3eed51b",
        "unitraj/datasets/EMP_dataset.py": "9db63f17258e3133a25990a4cafa88c1852b1da22f478246bf5e2a3f0160b3d4",
        "unitraj/datasets/MTR_dataset.py": "4be79963d616b6074dceeb2bc2adddf0b26d7ec540d76e1bfb1349af629d0c6c",
        "unitraj/datasets/SMART_dataset.py": "5db232c8476a6609159e30f0802ce518e32983fa8f8330506964efbef06e46ad",
        "unitraj/datasets/__init__.py": "0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485",
        "unitraj/datasets/autobot_dataset.py": "620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41",
        "unitraj/datasets/base_dataset.py": "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3",
        "unitraj/datasets/common_utils.py": "f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a",
        "unitraj/datasets/fmae_dataset.py": "dc07eb4491d1757353c782f93226a28b872ce51cd8f2ce50508db5e48c735625",
        "unitraj/datasets/types.py": "ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850",
        "unitraj/datasets/wayformer_dataset.py": "d2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490",
        "unitraj/evaluation.py": "e46bdd2e3eefaa6abf1053f31f2cb61d1a50b79954cf8b1a10ac44e3059b2589",
        "unitraj/k_means.py": "311f5c7efa1666a5a2de9e061770b8df341b2bfdfd335cf00eecf62bce27d14e",
        "unitraj/models/__init__.py": "b9f44e55ab7cf669c2e82d8c6d28092249593f34503b45c56cb9b4eeacb7e120",
        "unitraj/models/autobot/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/autobot/autobot.py": "ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431",
        "unitraj/models/base_model/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/base_model/av2_eval.py": "ca9da8e5c7df534454cfc7cffc3a799f005020bff4aa3f1ed4a6fc513d09d267",
        "unitraj/models/base_model/base_model.py": "86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65",
        "unitraj/models/base_model/model_utils.py": "08ad9c6de9eadaba1bcb6a1defbe9717f4c705cc5e5b95b86994b6469b8e7086",
        "unitraj/models/base_model/waymo_eval.py": "0a71525d36dfcb1a5cf6d5212332981065d557b7405984f7632b75b031e52ed1",
        "unitraj/models/emp/emp.py": "adfcfb841beccd7c3d617ebf2421e7e293f25e9711d6cf96df2943b7bc30db5b",
        "unitraj/models/emp/layers/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/emp/layers/lane_embedding.py": "78e2dd22a7e303cf0be305253dfb6dad443fa454f421e3002b1726430ae538e6",
        "unitraj/models/emp/layers/multimodal_decoder_emp.py": "8d33e3339be4291af254669c04089de6c326ae577d3564231d7918cc5bd7c541",
        "unitraj/models/emp/layers/multimodal_decoder_emp_attn.py": "7e8c81656318d4622cfa8e398d8c529b3d4d90ae9824ecbd6e316a28431446c1",
        "unitraj/models/emp/layers/transformer_blocks.py": "69f19472f124529707c66e4d562aa83e7ecfc5950fdfaf1719be0f2e464a7aa2",
        "unitraj/models/emp/optim.py": "5a602966f2f5c923c504ce1108129c94995d0aaa45204d4910254b630e042aaa",
        "unitraj/models/emp/trainer_forecast.py": "26004319aeed1d9c16441403a42556925a7e38579dac05f635d1c990b07ccb53",
        "unitraj/models/fmae/layers/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/fmae/layers/agent_embedding.py": "2095a9785d7a3b1d08f0ddac18ba1f460a0c5f217ec6aaeb0856068d46adc307",
        "unitraj/models/fmae/layers/lane_embedding.py": "78e2dd22a7e303cf0be305253dfb6dad443fa454f421e3002b1726430ae538e6",
        "unitraj/models/fmae/layers/multimodal_decoder.py": "2c5b3c2d012f7680fae780f883a5282171a68e80fb0942acd29769f1323f12c4",
        "unitraj/models/fmae/layers/transformer_blocks.py": "486d85b2bfa0666667a9cf03010eb3f93b7ae074eef06eb9e853579a7cda40e5",
        "unitraj/models/fmae/model_forecast.py": "d8ea3e9a31cdd19117145904da551aab1071b01f75f6c3ab512506461589159f",
        "unitraj/models/fmae/model_mae.py": "abde00ca81e751fe338b0ae6dcc017ea77d8e64286dd06f7bd259bfe7c9338f9",
        "unitraj/models/fmae/multiagent/model_forecast_ma.py": "54eabc674a00c7739adc09368802067e072b5440ee0ab467af827ed418f3a3c8",
        "unitraj/models/fmae/multiagent/trainer_forecast_ma.py": "4107a2d12e018a688a6892d7ec51fc9864c99529f1d7821994430923b2cb35ca",
        "unitraj/models/fmae/optim.py": "5a602966f2f5c923c504ce1108129c94995d0aaa45204d4910254b630e042aaa",
        "unitraj/models/fmae/trainer_forecast.py": "d01f5d380b4380d77c80a10a42f5f3d5e1b4fe91127b3b47bf167646dc34c7f3",
        "unitraj/models/fmae/trainer_mae.py": "beb87d6f20ccce0fbd6f75b2ec931acef9ab4c189ed8286ce866c118c331c108",
        "unitraj/models/mtr/MTR.py": "9860bcbbf344d173a0f8ec3d7e8bb9f3455620720c728d28c31901a69514084b",
        "unitraj/models/mtr/MTR_utils.py": "0dab597def901219700e8d0624f8b4f876072031a0aa1bf465d3046da812c0df",
        "unitraj/models/mtr/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/mtr/cluster_64_center_dict_6s.pkl": "c4239e2f6261e1811de43fcf5a65e19245cf0cc1bbb281c52119bf250d7bab88",
        "unitraj/models/mtr/loss_utils.py": "edc9aa03798de0b879cbb59afe9a46ebfc7caa074e789d37ed3b8b9d37af7b0e",
        "unitraj/models/mtr/motion_utils.py": "ffbe20ea9751ad09902b8073314dd8f669255d87625f7bd00f9dfd8cf6bd6a3d",
        "unitraj/models/mtr/ops/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/mtr/ops/attention/__init__.py": "df954419d0f1abab3e751f1ff8da149cac7c63ef04ff090a818137f943c3d4be",
        "unitraj/models/mtr/ops/attention/attention_cuda.cpython-310-x86_64-linux-gnu.so": "33aceb13fe0cf8c0470b180771c6da2c6937ca6b6b52967d11d12a7e82cc71a3",
        "unitraj/models/mtr/ops/attention/attention_utils.py": "7d33b2cd30e33e61a813fd6d1a69822b36a5eda4d8047ebe2e61bb37f91dfba1",
        "unitraj/models/mtr/ops/attention/attention_utils_v2.py": "5996c142d8fda15c2d5cff39877f4923cd15f64459d3103b83a761cad926f6f3",
        "unitraj/models/mtr/ops/attention/src/attention_api.cpp": "8cc9dba7349667470924b7b3bda7a684435e0673729ab0fbbf0227170e771b1d",
        "unitraj/models/mtr/ops/attention/src/attention_func.cpp": "4294b7bc2b1112655bff967baffc5a818675e6c4dc95ecf6b1810f9cd09297a0",
        "unitraj/models/mtr/ops/attention/src/attention_func.h": "8631c606e93d87e420962a1bfb5d056868985f67a2e269d2632d35a70dc80ef8",
        "unitraj/models/mtr/ops/attention/src/attention_func_v2.cpp": "d14f672c471af98f4c44564a39e382505e9416bc965628a1c51c3b9bde6a85ce",
        "unitraj/models/mtr/ops/attention/src/attention_func_v2.h": "1f795da949659faadbd36a23226c2fdde5df5443a8161bfee799557f89ca634a",
        "unitraj/models/mtr/ops/attention/src/attention_value_computation_kernel.cu": "c9789ecac9f30bc2843e9d0d6368f6f65091228de64c5b3653a1f7d384becdc3",
        "unitraj/models/mtr/ops/attention/src/attention_value_computation_kernel_v2.cu": "35ebd7d88879b2ea663ca454c078b596add35f3b629614fa6a13e23fc81d6e98",
        "unitraj/models/mtr/ops/attention/src/attention_weight_computation_kernel.cu": "e30fb04e1b951747e1cc4fb4598836c533b68857ae2a3c146561f41bcadde04e",
        "unitraj/models/mtr/ops/attention/src/attention_weight_computation_kernel_v2.cu": "fe7a5d9487d1c965f10e3a74373d5a7475c2b455d1ad1f8fa0cd91e79f9c1cc1",
        "unitraj/models/mtr/ops/knn/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/mtr/ops/knn/knn_cuda.cpython-310-x86_64-linux-gnu.so": "0c4a5aa42dcc3a5cb42025d7e01bd2c9e9f7551dcce097370fbf3f090847d844",
        "unitraj/models/mtr/ops/knn/knn_utils.py": "f81e8e3e640c4afbf4a66bda090213f0ffa2a05c174594b8005c362b33e22084",
        "unitraj/models/mtr/ops/knn/src/knn.cpp": "760263b7ace1c5cde8dcc5361b1e03c415b99c8863c880f595f6f857b0ecdafc",
        "unitraj/models/mtr/ops/knn/src/knn_api.cpp": "3bccb8876a65232acb6d3af6e9441be2a59d786af11ce9af994ddc66739ecba8",
        "unitraj/models/mtr/ops/knn/src/knn_gpu.cu": "d3470c1c625fee36b5e1c104489f0ce14a382b107b5df98e82f75cd93a153c50",
        "unitraj/models/mtr/ops/knn/src/knn_gpu.h": "f32fbd2f47726f40c1ac86bfa500a4edd4db976038b67556f63372441ace8e9e",
        "unitraj/models/mtr/transformer/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/mtr/transformer/multi_head_attention.py": "0ffc5876485ad2e29ec1fd8f61025e8e1d43a51ec11a93314d28e2c8f7f4d32a",
        "unitraj/models/mtr/transformer/multi_head_attention_local.py": "c59488d3546cdac2685d7ffda18db832246b885dfdec901450b6679648744c4c",
        "unitraj/models/mtr/transformer/position_encoding_utils.py": "8593a16a0bff2465541a7fc82bbde569fb3def737e6a490b6317f39506484267",
        "unitraj/models/mtr/transformer/transformer_decoder_layer.py": "d07da43219c2425a4547a7340870a41e553295ad6962c0ad40057c00f86244c0",
        "unitraj/models/mtr/transformer/transformer_encoder_layer.py": "cb35661bffea9cdaee6ccced52861f3803309193c816b15090ef9fcb1e6cfa7f",
        "unitraj/models/smart/layers/__init__.py": "69c0b8f73dc49f3a66622efb84fb3dc75db22bfb7644ac9dd31bec2224a18e16",
        "unitraj/models/smart/layers/attention_layer.py": "f391838ac3a5e6d12cf495ed2f281e4785362d357553a7e43a2894d5a98911b0",
        "unitraj/models/smart/layers/fourier_embedding.py": "1de04281fc300c13e0ea87a1c34c57fedb1af433bc134043c8c4806d28781f00",
        "unitraj/models/smart/layers/mlp_layer.py": "ef054d47211d0b4d6db07f272aef45bd3774b42aeb07c4d3e116f0af8fefb323",
        "unitraj/models/smart/metrics/__init__.py": "57af72f3718ff4106b0127696088ed097993346b382341431120f246776a102e",
        "unitraj/models/smart/metrics/min_ade.py": "b07cf10b2b5bb5a4ad31f9b9dcca22726b123b10c8e8b09ea3e132a865012c93",
        "unitraj/models/smart/metrics/min_fde.py": "921afb62a19ef9064773de10238d5421190ca7d54c8b870d3e26c510d71f43ab",
        "unitraj/models/smart/metrics/next_token_cls.py": "5a2fde2d7cda4c47320f903556a7a978d22bc6430b6987686e25a5e39c341739",
        "unitraj/models/smart/metrics/utils.py": "0509024e44f66d19b54ab3f45dec89a7519140b8dd24bad35f6725a84be75e9c",
        "unitraj/models/smart/modules/__init__.py": "6c304a3d05f3eaa6fdbb67f253c45597a59cb4a8106855714e9eeb4635905144",
        "unitraj/models/smart/modules/smart_decoder.py": "f674d9e2ff77bb5e6413658fe135b5d34ad1caeb7dc9db6252cbc765efedb060",
        "unitraj/models/smart/smart.py": "4f9cffea3ba7817d090b37a7a51e6111f0e68449b03002e4903e223d6bd66c61",
        "unitraj/models/smart/smart_utils.py": "c4f0cad0e5086769f9f093963ae35e31ff37c761a84685c216ef1f92980f16e9",
        "unitraj/models/wayformer/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/wayformer/wayformer.py": "98c0ea8b7ce3e047e4cc6bfe225947e2e435fa9a3dbc4886e03eb0cdaf46f873",
        "unitraj/models/wayformer/wayformer_utils.py": "c77e50ce7bda331ba3182fad81bd94d1488426a10adea5110db844508d41f369",
        "unitraj/train.py": "0deb418f88847c1cddd04e630124f66c94b258787a1009842f6a2ff8d2fa03e3",
        "unitraj/utils/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/utils/config.py": "386d02bef38aa777ab45f166d05f523f89702a0a55409ac918496f04db75b56d",
        "unitraj/utils/submission_av2.py": "76ac26fd096d7524269ca8a9639535577a2f21fabf48cdb6a37ecd7db709480c",
        "unitraj/utils/tsne.py": "165467124c42e82f52047826b3db7b49d137192e7adfaa0fb5de30cf2d5d26f2",
        "unitraj/utils/utils.py": "a1e36373ad8509ecbf40999323375c9ecc7017962d60b7f7fd197a3d0ad0523a",
        "unitraj/utils/visualization.py": "55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80"
      }
    },
    "budget_failure_retention_reserve_bytes": {
      "value": 67108864
    },
    "budget_log_reserve_bytes": {
      "value": 268435456
    },
    "budget_recovery_copy_reserve_bytes": {
      "value": 268435456
    },
    "budget_reservation_bytes": {
      "value": 8589934592
    },
    "budget_save_hard_limit_bytes": {
      "value": 2147483648
    },
    "budget_verification_reserve_bytes": {
      "value": 16777216
    },
    "cache_path": {
      "value": "/home/thsxw/labdrive_home/cl820_sample1024"
    },
    "checkpoint_monitor": {
      "value": null
    },
    "controlled_stop": {
      "value": "__PENDING_DECISION__"
    },
    "coverage_declared": {
      "value": {
        "purpose": "two complete accumulation groups on the certified smoke subset"
      }
    },
    "data_order_seed": {
      "value": 20261008
    },
    "debug": {
      "value": false
    },
    "deterministic": {
      "value": true
    },
    "devices": {
      "value": [
        0
      ]
    },
    "drop_last": {
      "value": false
    },
    "entry_code_sha256": {
      "value": {
        "attention_reference.py": "a8e63d0bc4322a36ef6e060ceceee1e90acd6285b4d04cb2f927a7ced5b0255a",
        "entry_budget.py": "98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219",
        "entry_checkpoint.py": "1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6",
        "entry_config.py": "e2c900f0eceea096fbc2bad2240709a4d9f6c9a0d9df03f665799f1b48306548",
        "entry_determinism.py": "54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f",
        "entry_env.py": "697e7b5e0c89fe89274e66473db830b979d849eb5f833d4679790b8aea2cd841",
        "entry_launcher.py": "f397678f654e4e553a3c2ada444dc054820b6b7fc4d28078b3c45e51fb57f746",
        "entry_ledger.py": "829c778746aaa1b54842d6d4d29cb3165316c2b8a4ba81778ccd553c57c52988",
        "entry_lr_adapter.py": "eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0",
        "entry_samples.py": "3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd",
        "entry_stop.py": "6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9",
        "entry_verification.py": "69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be",
        "lineage_check.py": "0143da89810f0b29b5606c746b82535e88f6ce921056fe651281869ba1f9c7b0",
        "mtr_ordered_data.py": "9e888edb3462d74ad2c154920f8c9819713a344d35c99ba818d9be39167b0a15",
        "mtr_runtime.py": "4f45baec64f2a9c6baa86333d3fa4eb8f8b31f712740b4213f8b7d0b65141aba",
        "train_entry.py": "1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0"
      }
    },
    "exp_name": {
      "value": "cl829-smoke"
    },
    "first_seed_lineage_sha256": {
      "value": "__PENDING_DECISION__"
    },
    "float32_matmul_precision": {
      "value": "medium"
    },
    "formal_run_application": {
      "value": "__PENDING_DECISION__"
    },
    "formal_stage_cap_bytes": {
      "value": "__PENDING_DECISION__"
    },
    "frozen_h_manifest": {
      "value": {
        "path": "/home/thsxw/mtr_formal_118/smoke_v1/input/membership.jsonl",
        "sha256": "5024c7de939cb1282f37bada026dd160cac14e6c7665597fabf0d77f51620d7f"
      }
    },
    "frozen_root_record": {
      "value": {
        "path": "/home/thsxw/mtr_formal_118/smoke_v1/input/root_record.json",
        "sha256": "b382427a72af857628f54eb6d7f7b2da404c888ad15633e9f5e6377442a42c7a"
      }
    },
    "gpu_allocator_limit_mib": {
      "value": null
    },
    "gpu_bus_id": {
      "value": null
    },
    "h5_path_map": {
      "value": null
    },
    "interpreter_path": {
      "value": "/home/thsxw/cl820/cl823/venv/bin/python"
    },
    "learning_rate": {
      "value": 0.0001
    },
    "ledger_endpoint": {
      "value": null
    },
    "load_num_workers": {
      "value": 0
    },
    "local_budget": {
      "value": {
        "free_floor_bytes": 1,
        "quota_bytes": 8589934592
      }
    },
    "logger": {
      "value": "none"
    },
    "lr_scale_with_batch": {
      "value": false
    },
    "max_epochs": {
      "value": 40
    },
    "method_yaml": {
      "value": {
        "path": "/home/thsxw/cl820/cl823/src/unitraj/configs/method/MTR.yaml",
        "sha256": "19c28e26ffffb543b899757cabf93766dacc30f8412bc2a4346855f06eed2c74"
      }
    },
    "multistep_lr_adapter": {
      "value": "drop_verbose_keyword_v1"
    },
    "num_sanity_val_steps": {
      "value": 0
    },
    "output_dir": {
      "value": "/home/thsxw/mtr_formal_118/smoke_v1/runs/cl829-reference-smoke-b"
    },
    "parent_roots": {
      "value": "__PENDING_DECISION__"
    },
    "pin_memory": {
      "value": false
    },
    "precision": {
      "value": "32-true"
    },
    "preregistered_recovery_reasons": {
      "value": "__PENDING_DECISION__"
    },
    "profiler": {
      "value": "none"
    },
    "remove_outliers": {
      "value": false
    },
    "required_process_env": {
      "value": {
        "CUBLAS_WORKSPACE_CONFIG": ":4096:8",
        "CUDA_DEVICE_ORDER": "PCI_BUS_ID",
        "CUDA_VISIBLE_DEVICES": "GPU-24d17003-cd42-7adc-fa80-2da689e6f151",
        "PYTHONHASHSEED": "20261008",
        "PYTORCH_CUDA_ALLOC_CONF": "expandable_segments:True"
      }
    },
    "run_identity": {
      "value": "cl829-reference-smoke-b"
    },
    "run_phase": {
      "value": "server_test"
    },
    "seed": {
      "value": 20261008
    },
    "seed_policy": {
      "value": {
        "first": 20261006,
        "required_followups": [
          20261007,
          20261008
        ]
      }
    },
    "segment": {
      "value": {
        "compare_checkpoint_epochs": [
          1,
          2
        ],
        "max_epochs": 2,
        "sample_indices_file": {
          "path": "/home/thsxw/mtr_formal_118/smoke_v1/input/indices.json",
          "sha256": "656abe120dc1aaac07f8360af00dc771aa0e72f043c2862f1cb497357b0c7e2f"
        }
      }
    },
    "site_pth_bindings": {
      "value": {
        "files": {
          "cl820_runtime.pth": "ce6517cc321ee5dbb5a05e1e2988715684dbe48aadcb00696f47e4009c0a602b",
          "distutils-precedence.pth": "2638ce9e2500e572a5e0de7faed6661eb569d1b696fcba07b0dd223da5f5d224"
        },
        "purelib": "/home/thsxw/cl820/cl823/venv/lib/python3.10/site-packages"
      }
    },
    "stage_name": {
      "value": "mtr_training"
    },
    "stage_test_cap_bytes": {
      "value": 17179869184
    },
    "strategy": {
      "value": "auto"
    },
    "test_application": {
      "value": null
    },
    "train_batch_size": {
      "value": 64
    },
    "train_roots": {
      "value": [
        {
          "artifact_sha256": "bcb026f6226227cddd135092cc66ae3dcaf176bb45b9f4cc61b3e4f50114e2f8",
          "h5_dir": "/home/thsxw/labdrive_home/cl820_sample1024",
          "h_count": 1024,
          "max_data_num": null,
          "root_id": "cl820_sample1024",
          "starting_frame": 0,
          "train_data_path": "/home/thsxw/labdrive_home/cl820_sample1024"
        }
      ]
    },
    "train_shuffle": {
      "value": false
    },
    "unitraj_root": {
      "value": "/home/thsxw/cl820/cl823/src"
    },
    "upstream_config_yaml": {
      "value": {
        "path": "/home/thsxw/cl820/cl823/src/unitraj/configs/config.yaml",
        "sha256": "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b"
      }
    },
    "use_cache": {
      "value": true
    },
    "verification_roots": {
      "value": "__PENDING_DECISION__"
    },
    "write_domain": {
      "value": "/home/thsxw/mtr_formal_118/smoke_v1"
    }
  },
  "mtr": {
    "anchors": {
      "path": "/home/thsxw/mtr_eval_118_20261212/payload/nuplan_intention_points.pkl",
      "sha256": "c1d3ca46cde28bebfc4c41baf5f2cef699ceb242ccc4fea10bfdfd71633b38fa"
    },
    "dataset": "nuplan",
    "extra_purelib": [
      "/home/thsxw/cl820/venv/lib/python3.10/site-packages"
    ],
    "mount": {
      "fstype": "fuse.sshfs",
      "path": "/home/thsxw/labdrive_home",
      "source": "thsxw@140.112.28.100:/home"
    },
    "mount_status_path": "/home/thsxw/mtr_formal_118/smoke_v1/control/reference_mount_b.json",
    "order": {
      "path": "/home/thsxw/mtr_formal_118/smoke_v1/input/ordered.jsonl",
      "sha256": "3f713e0ef494e74ce92cd6734664db438cff702c92e622103207a8a54b0175a0"
    },
    "purpose": "smoke",
    "reference_backward": true,
    "registered_identity": "cl829-reference-smoke-118",
    "registration": {
      "path": "/home/thsxw/mtr_formal_118/smoke_v1/control/reference_smoke_registration.json",
      "sha256": "0c243b3ea84855468f39ea58f619f4d0bfcffa9220ce7b76f4c33323bda6ea1e"
    },
    "replica": {
      "mount": {
        "fstype": "fuse.sshfs",
        "path": "/home/thsxw/labdrive_home",
        "source": "thsxw@140.112.28.100:/home"
      },
      "path": "/home/thsxw/labdrive_home/mtr_formal/reference_smoke_b"
    },
    "restart": null
  },
  "schema": "cl94-run-config-v2",
  "status": "CL829_SMOKE_ONLY"
}
EOF_22
echo '4b12168976da121d01302821cde1348c6124911af470a657e2f1e91ad5e7550d  payload/EVAL_08_118_GPU0.json' | sha256sum -c --quiet
test ! -e $P/payload/EVAL_08_118_GPU1.json
cat > $P/payload/EVAL_08_118_GPU1.json <<'EOF_23'
{
  "fields": {
    "accelerator": {
      "value": "gpu"
    },
    "accumulate_grad_batches": {
      "value": 4
    },
    "approved_environment_exceptions": {
      "value": [
        {
          "kind": "metadata_missing",
          "metadata_version": null,
          "module": "lightning_fabric",
          "real_path": "/home/thsxw/cl820/cl823/venv/lib/python3.10/site-packages/lightning_fabric/__init__.py",
          "sha256": "548300ef35a4c4cfde13441afe22592a90caf89bee6030595bc299d267916835",
          "version_attribute": "2.6.6"
        },
        {
          "kind": "version_attribute_missing",
          "metadata_version": "0.4.3",
          "module": "metadrive",
          "real_path": "/home/thsxw/cl820/venv/lib/python3.10/site-packages/metadrive/__init__.py",
          "sha256": "ea8917520e4b3bec24959e03a3458b64c02837f6f6c5792a24cafcf6ce77c532",
          "version_attribute": null
        },
        {
          "kind": "version_attribute_missing",
          "metadata_version": "0.0.1",
          "module": "scenarionet",
          "real_path": "/home/thsxw/cl820/venv/lib/python3.10/site-packages/scenarionet/__init__.py",
          "sha256": "9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228",
          "version_attribute": null
        }
      ]
    },
    "approved_verification_rule_version": {
      "value": "__PENDING_DECISION__"
    },
    "benchmark": {
      "value": false
    },
    "bound_import_sha256": {
      "value": {
        "h5py/__init__.py": "d4a46803087247cef67ee34a4d98d797be2f55b1f9230bc5f8a1fa358f8d1b87",
        "numpy/__init__.py": "6ae17b070c0f70a8e3cad89a510a256942e5a1f37ea5feb120cec167ed2a6236",
        "pytorch_lightning/trainer/trainer.py": "1f3e0b423fb88e68dbb2b1852ed71bbbb59f4c4a136acfc9cb5b77679b8e0b7b",
        "torch/optim/adamw.py": "54299056b7745c162192132bb6028f3387c05ff4203518ff0240058584968312",
        "torch/optim/lr_scheduler.py": "e5618b99182cb3fcbf6155e5b6f00fd471a0933272db098c375bdb90a64b2084",
        "torch/serialization.py": "ce5bc5ca6a8faa2b5aee2c72ff1f1d4b02c2a2d82e96886de74ae9fc436a7f67"
      }
    },
    "bound_source_sha256": {
      "value": {
        "unitraj/configs/config.yaml": "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b",
        "unitraj/configs/method/MTR.yaml": "19c28e26ffffb543b899757cabf93766dacc30f8412bc2a4346855f06eed2c74",
        "unitraj/data_analysis.py": "98f46730b3fe3f60c93287f585ead39d0cd11f2b24692bb2f63d1170b3eed51b",
        "unitraj/datasets/EMP_dataset.py": "9db63f17258e3133a25990a4cafa88c1852b1da22f478246bf5e2a3f0160b3d4",
        "unitraj/datasets/MTR_dataset.py": "4be79963d616b6074dceeb2bc2adddf0b26d7ec540d76e1bfb1349af629d0c6c",
        "unitraj/datasets/SMART_dataset.py": "5db232c8476a6609159e30f0802ce518e32983fa8f8330506964efbef06e46ad",
        "unitraj/datasets/__init__.py": "0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485",
        "unitraj/datasets/autobot_dataset.py": "620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41",
        "unitraj/datasets/base_dataset.py": "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3",
        "unitraj/datasets/common_utils.py": "f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a",
        "unitraj/datasets/fmae_dataset.py": "dc07eb4491d1757353c782f93226a28b872ce51cd8f2ce50508db5e48c735625",
        "unitraj/datasets/types.py": "ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850",
        "unitraj/datasets/wayformer_dataset.py": "d2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490",
        "unitraj/evaluation.py": "e46bdd2e3eefaa6abf1053f31f2cb61d1a50b79954cf8b1a10ac44e3059b2589",
        "unitraj/k_means.py": "311f5c7efa1666a5a2de9e061770b8df341b2bfdfd335cf00eecf62bce27d14e",
        "unitraj/models/__init__.py": "b9f44e55ab7cf669c2e82d8c6d28092249593f34503b45c56cb9b4eeacb7e120",
        "unitraj/models/autobot/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/autobot/autobot.py": "ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431",
        "unitraj/models/base_model/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/base_model/av2_eval.py": "ca9da8e5c7df534454cfc7cffc3a799f005020bff4aa3f1ed4a6fc513d09d267",
        "unitraj/models/base_model/base_model.py": "86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65",
        "unitraj/models/base_model/model_utils.py": "08ad9c6de9eadaba1bcb6a1defbe9717f4c705cc5e5b95b86994b6469b8e7086",
        "unitraj/models/base_model/waymo_eval.py": "0a71525d36dfcb1a5cf6d5212332981065d557b7405984f7632b75b031e52ed1",
        "unitraj/models/emp/emp.py": "adfcfb841beccd7c3d617ebf2421e7e293f25e9711d6cf96df2943b7bc30db5b",
        "unitraj/models/emp/layers/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/emp/layers/lane_embedding.py": "78e2dd22a7e303cf0be305253dfb6dad443fa454f421e3002b1726430ae538e6",
        "unitraj/models/emp/layers/multimodal_decoder_emp.py": "8d33e3339be4291af254669c04089de6c326ae577d3564231d7918cc5bd7c541",
        "unitraj/models/emp/layers/multimodal_decoder_emp_attn.py": "7e8c81656318d4622cfa8e398d8c529b3d4d90ae9824ecbd6e316a28431446c1",
        "unitraj/models/emp/layers/transformer_blocks.py": "69f19472f124529707c66e4d562aa83e7ecfc5950fdfaf1719be0f2e464a7aa2",
        "unitraj/models/emp/optim.py": "5a602966f2f5c923c504ce1108129c94995d0aaa45204d4910254b630e042aaa",
        "unitraj/models/emp/trainer_forecast.py": "26004319aeed1d9c16441403a42556925a7e38579dac05f635d1c990b07ccb53",
        "unitraj/models/fmae/layers/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/fmae/layers/agent_embedding.py": "2095a9785d7a3b1d08f0ddac18ba1f460a0c5f217ec6aaeb0856068d46adc307",
        "unitraj/models/fmae/layers/lane_embedding.py": "78e2dd22a7e303cf0be305253dfb6dad443fa454f421e3002b1726430ae538e6",
        "unitraj/models/fmae/layers/multimodal_decoder.py": "2c5b3c2d012f7680fae780f883a5282171a68e80fb0942acd29769f1323f12c4",
        "unitraj/models/fmae/layers/transformer_blocks.py": "486d85b2bfa0666667a9cf03010eb3f93b7ae074eef06eb9e853579a7cda40e5",
        "unitraj/models/fmae/model_forecast.py": "d8ea3e9a31cdd19117145904da551aab1071b01f75f6c3ab512506461589159f",
        "unitraj/models/fmae/model_mae.py": "abde00ca81e751fe338b0ae6dcc017ea77d8e64286dd06f7bd259bfe7c9338f9",
        "unitraj/models/fmae/multiagent/model_forecast_ma.py": "54eabc674a00c7739adc09368802067e072b5440ee0ab467af827ed418f3a3c8",
        "unitraj/models/fmae/multiagent/trainer_forecast_ma.py": "4107a2d12e018a688a6892d7ec51fc9864c99529f1d7821994430923b2cb35ca",
        "unitraj/models/fmae/optim.py": "5a602966f2f5c923c504ce1108129c94995d0aaa45204d4910254b630e042aaa",
        "unitraj/models/fmae/trainer_forecast.py": "d01f5d380b4380d77c80a10a42f5f3d5e1b4fe91127b3b47bf167646dc34c7f3",
        "unitraj/models/fmae/trainer_mae.py": "beb87d6f20ccce0fbd6f75b2ec931acef9ab4c189ed8286ce866c118c331c108",
        "unitraj/models/mtr/MTR.py": "9860bcbbf344d173a0f8ec3d7e8bb9f3455620720c728d28c31901a69514084b",
        "unitraj/models/mtr/MTR_utils.py": "0dab597def901219700e8d0624f8b4f876072031a0aa1bf465d3046da812c0df",
        "unitraj/models/mtr/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/mtr/cluster_64_center_dict_6s.pkl": "c4239e2f6261e1811de43fcf5a65e19245cf0cc1bbb281c52119bf250d7bab88",
        "unitraj/models/mtr/loss_utils.py": "edc9aa03798de0b879cbb59afe9a46ebfc7caa074e789d37ed3b8b9d37af7b0e",
        "unitraj/models/mtr/motion_utils.py": "ffbe20ea9751ad09902b8073314dd8f669255d87625f7bd00f9dfd8cf6bd6a3d",
        "unitraj/models/mtr/ops/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/mtr/ops/attention/__init__.py": "df954419d0f1abab3e751f1ff8da149cac7c63ef04ff090a818137f943c3d4be",
        "unitraj/models/mtr/ops/attention/attention_cuda.cpython-310-x86_64-linux-gnu.so": "33aceb13fe0cf8c0470b180771c6da2c6937ca6b6b52967d11d12a7e82cc71a3",
        "unitraj/models/mtr/ops/attention/attention_utils.py": "7d33b2cd30e33e61a813fd6d1a69822b36a5eda4d8047ebe2e61bb37f91dfba1",
        "unitraj/models/mtr/ops/attention/attention_utils_v2.py": "5996c142d8fda15c2d5cff39877f4923cd15f64459d3103b83a761cad926f6f3",
        "unitraj/models/mtr/ops/attention/src/attention_api.cpp": "8cc9dba7349667470924b7b3bda7a684435e0673729ab0fbbf0227170e771b1d",
        "unitraj/models/mtr/ops/attention/src/attention_func.cpp": "4294b7bc2b1112655bff967baffc5a818675e6c4dc95ecf6b1810f9cd09297a0",
        "unitraj/models/mtr/ops/attention/src/attention_func.h": "8631c606e93d87e420962a1bfb5d056868985f67a2e269d2632d35a70dc80ef8",
        "unitraj/models/mtr/ops/attention/src/attention_func_v2.cpp": "d14f672c471af98f4c44564a39e382505e9416bc965628a1c51c3b9bde6a85ce",
        "unitraj/models/mtr/ops/attention/src/attention_func_v2.h": "1f795da949659faadbd36a23226c2fdde5df5443a8161bfee799557f89ca634a",
        "unitraj/models/mtr/ops/attention/src/attention_value_computation_kernel.cu": "c9789ecac9f30bc2843e9d0d6368f6f65091228de64c5b3653a1f7d384becdc3",
        "unitraj/models/mtr/ops/attention/src/attention_value_computation_kernel_v2.cu": "35ebd7d88879b2ea663ca454c078b596add35f3b629614fa6a13e23fc81d6e98",
        "unitraj/models/mtr/ops/attention/src/attention_weight_computation_kernel.cu": "e30fb04e1b951747e1cc4fb4598836c533b68857ae2a3c146561f41bcadde04e",
        "unitraj/models/mtr/ops/attention/src/attention_weight_computation_kernel_v2.cu": "fe7a5d9487d1c965f10e3a74373d5a7475c2b455d1ad1f8fa0cd91e79f9c1cc1",
        "unitraj/models/mtr/ops/knn/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/mtr/ops/knn/knn_cuda.cpython-310-x86_64-linux-gnu.so": "0c4a5aa42dcc3a5cb42025d7e01bd2c9e9f7551dcce097370fbf3f090847d844",
        "unitraj/models/mtr/ops/knn/knn_utils.py": "f81e8e3e640c4afbf4a66bda090213f0ffa2a05c174594b8005c362b33e22084",
        "unitraj/models/mtr/ops/knn/src/knn.cpp": "760263b7ace1c5cde8dcc5361b1e03c415b99c8863c880f595f6f857b0ecdafc",
        "unitraj/models/mtr/ops/knn/src/knn_api.cpp": "3bccb8876a65232acb6d3af6e9441be2a59d786af11ce9af994ddc66739ecba8",
        "unitraj/models/mtr/ops/knn/src/knn_gpu.cu": "d3470c1c625fee36b5e1c104489f0ce14a382b107b5df98e82f75cd93a153c50",
        "unitraj/models/mtr/ops/knn/src/knn_gpu.h": "f32fbd2f47726f40c1ac86bfa500a4edd4db976038b67556f63372441ace8e9e",
        "unitraj/models/mtr/transformer/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/mtr/transformer/multi_head_attention.py": "0ffc5876485ad2e29ec1fd8f61025e8e1d43a51ec11a93314d28e2c8f7f4d32a",
        "unitraj/models/mtr/transformer/multi_head_attention_local.py": "c59488d3546cdac2685d7ffda18db832246b885dfdec901450b6679648744c4c",
        "unitraj/models/mtr/transformer/position_encoding_utils.py": "8593a16a0bff2465541a7fc82bbde569fb3def737e6a490b6317f39506484267",
        "unitraj/models/mtr/transformer/transformer_decoder_layer.py": "d07da43219c2425a4547a7340870a41e553295ad6962c0ad40057c00f86244c0",
        "unitraj/models/mtr/transformer/transformer_encoder_layer.py": "cb35661bffea9cdaee6ccced52861f3803309193c816b15090ef9fcb1e6cfa7f",
        "unitraj/models/smart/layers/__init__.py": "69c0b8f73dc49f3a66622efb84fb3dc75db22bfb7644ac9dd31bec2224a18e16",
        "unitraj/models/smart/layers/attention_layer.py": "f391838ac3a5e6d12cf495ed2f281e4785362d357553a7e43a2894d5a98911b0",
        "unitraj/models/smart/layers/fourier_embedding.py": "1de04281fc300c13e0ea87a1c34c57fedb1af433bc134043c8c4806d28781f00",
        "unitraj/models/smart/layers/mlp_layer.py": "ef054d47211d0b4d6db07f272aef45bd3774b42aeb07c4d3e116f0af8fefb323",
        "unitraj/models/smart/metrics/__init__.py": "57af72f3718ff4106b0127696088ed097993346b382341431120f246776a102e",
        "unitraj/models/smart/metrics/min_ade.py": "b07cf10b2b5bb5a4ad31f9b9dcca22726b123b10c8e8b09ea3e132a865012c93",
        "unitraj/models/smart/metrics/min_fde.py": "921afb62a19ef9064773de10238d5421190ca7d54c8b870d3e26c510d71f43ab",
        "unitraj/models/smart/metrics/next_token_cls.py": "5a2fde2d7cda4c47320f903556a7a978d22bc6430b6987686e25a5e39c341739",
        "unitraj/models/smart/metrics/utils.py": "0509024e44f66d19b54ab3f45dec89a7519140b8dd24bad35f6725a84be75e9c",
        "unitraj/models/smart/modules/__init__.py": "6c304a3d05f3eaa6fdbb67f253c45597a59cb4a8106855714e9eeb4635905144",
        "unitraj/models/smart/modules/smart_decoder.py": "f674d9e2ff77bb5e6413658fe135b5d34ad1caeb7dc9db6252cbc765efedb060",
        "unitraj/models/smart/smart.py": "4f9cffea3ba7817d090b37a7a51e6111f0e68449b03002e4903e223d6bd66c61",
        "unitraj/models/smart/smart_utils.py": "c4f0cad0e5086769f9f093963ae35e31ff37c761a84685c216ef1f92980f16e9",
        "unitraj/models/wayformer/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/models/wayformer/wayformer.py": "98c0ea8b7ce3e047e4cc6bfe225947e2e435fa9a3dbc4886e03eb0cdaf46f873",
        "unitraj/models/wayformer/wayformer_utils.py": "c77e50ce7bda331ba3182fad81bd94d1488426a10adea5110db844508d41f369",
        "unitraj/train.py": "0deb418f88847c1cddd04e630124f66c94b258787a1009842f6a2ff8d2fa03e3",
        "unitraj/utils/__init__.py": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        "unitraj/utils/config.py": "386d02bef38aa777ab45f166d05f523f89702a0a55409ac918496f04db75b56d",
        "unitraj/utils/submission_av2.py": "76ac26fd096d7524269ca8a9639535577a2f21fabf48cdb6a37ecd7db709480c",
        "unitraj/utils/tsne.py": "165467124c42e82f52047826b3db7b49d137192e7adfaa0fb5de30cf2d5d26f2",
        "unitraj/utils/utils.py": "a1e36373ad8509ecbf40999323375c9ecc7017962d60b7f7fd197a3d0ad0523a",
        "unitraj/utils/visualization.py": "55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80"
      }
    },
    "budget_failure_retention_reserve_bytes": {
      "value": 67108864
    },
    "budget_log_reserve_bytes": {
      "value": 268435456
    },
    "budget_recovery_copy_reserve_bytes": {
      "value": 268435456
    },
    "budget_reservation_bytes": {
      "value": 8589934592
    },
    "budget_save_hard_limit_bytes": {
      "value": 2147483648
    },
    "budget_verification_reserve_bytes": {
      "value": 16777216
    },
    "cache_path": {
      "value": "/home/thsxw/labdrive_home/cl820_sample1024"
    },
    "checkpoint_monitor": {
      "value": null
    },
    "controlled_stop": {
      "value": "__PENDING_DECISION__"
    },
    "coverage_declared": {
      "value": {
        "purpose": "two complete accumulation groups on the certified smoke subset"
      }
    },
    "data_order_seed": {
      "value": 20261008
    },
    "debug": {
      "value": false
    },
    "deterministic": {
      "value": true
    },
    "devices": {
      "value": [
        0
      ]
    },
    "drop_last": {
      "value": false
    },
    "entry_code_sha256": {
      "value": {
        "attention_reference.py": "a8e63d0bc4322a36ef6e060ceceee1e90acd6285b4d04cb2f927a7ced5b0255a",
        "entry_budget.py": "98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219",
        "entry_checkpoint.py": "1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6",
        "entry_config.py": "e2c900f0eceea096fbc2bad2240709a4d9f6c9a0d9df03f665799f1b48306548",
        "entry_determinism.py": "54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f",
        "entry_env.py": "697e7b5e0c89fe89274e66473db830b979d849eb5f833d4679790b8aea2cd841",
        "entry_launcher.py": "f397678f654e4e553a3c2ada444dc054820b6b7fc4d28078b3c45e51fb57f746",
        "entry_ledger.py": "829c778746aaa1b54842d6d4d29cb3165316c2b8a4ba81778ccd553c57c52988",
        "entry_lr_adapter.py": "eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0",
        "entry_samples.py": "3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd",
        "entry_stop.py": "6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9",
        "entry_verification.py": "69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be",
        "lineage_check.py": "0143da89810f0b29b5606c746b82535e88f6ce921056fe651281869ba1f9c7b0",
        "mtr_ordered_data.py": "9e888edb3462d74ad2c154920f8c9819713a344d35c99ba818d9be39167b0a15",
        "mtr_runtime.py": "4f45baec64f2a9c6baa86333d3fa4eb8f8b31f712740b4213f8b7d0b65141aba",
        "train_entry.py": "1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0"
      }
    },
    "exp_name": {
      "value": "cl829-smoke"
    },
    "first_seed_lineage_sha256": {
      "value": "__PENDING_DECISION__"
    },
    "float32_matmul_precision": {
      "value": "medium"
    },
    "formal_run_application": {
      "value": "__PENDING_DECISION__"
    },
    "formal_stage_cap_bytes": {
      "value": "__PENDING_DECISION__"
    },
    "frozen_h_manifest": {
      "value": {
        "path": "/home/thsxw/mtr_formal_118/smoke_v1/input/membership.jsonl",
        "sha256": "5024c7de939cb1282f37bada026dd160cac14e6c7665597fabf0d77f51620d7f"
      }
    },
    "frozen_root_record": {
      "value": {
        "path": "/home/thsxw/mtr_formal_118/smoke_v1/input/root_record.json",
        "sha256": "b382427a72af857628f54eb6d7f7b2da404c888ad15633e9f5e6377442a42c7a"
      }
    },
    "gpu_allocator_limit_mib": {
      "value": null
    },
    "gpu_bus_id": {
      "value": null
    },
    "h5_path_map": {
      "value": null
    },
    "interpreter_path": {
      "value": "/home/thsxw/cl820/cl823/venv/bin/python"
    },
    "learning_rate": {
      "value": 0.0001
    },
    "ledger_endpoint": {
      "value": null
    },
    "load_num_workers": {
      "value": 0
    },
    "local_budget": {
      "value": {
        "free_floor_bytes": 1,
        "quota_bytes": 8589934592
      }
    },
    "logger": {
      "value": "none"
    },
    "lr_scale_with_batch": {
      "value": false
    },
    "max_epochs": {
      "value": 40
    },
    "method_yaml": {
      "value": {
        "path": "/home/thsxw/cl820/cl823/src/unitraj/configs/method/MTR.yaml",
        "sha256": "19c28e26ffffb543b899757cabf93766dacc30f8412bc2a4346855f06eed2c74"
      }
    },
    "multistep_lr_adapter": {
      "value": "drop_verbose_keyword_v1"
    },
    "num_sanity_val_steps": {
      "value": 0
    },
    "output_dir": {
      "value": "/home/thsxw/mtr_formal_118/smoke_v1/runs/cl829-reference-smoke-b"
    },
    "parent_roots": {
      "value": "__PENDING_DECISION__"
    },
    "pin_memory": {
      "value": false
    },
    "precision": {
      "value": "32-true"
    },
    "preregistered_recovery_reasons": {
      "value": "__PENDING_DECISION__"
    },
    "profiler": {
      "value": "none"
    },
    "remove_outliers": {
      "value": false
    },
    "required_process_env": {
      "value": {
        "CUBLAS_WORKSPACE_CONFIG": ":4096:8",
        "CUDA_DEVICE_ORDER": "PCI_BUS_ID",
        "CUDA_VISIBLE_DEVICES": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
        "PYTHONHASHSEED": "20261008",
        "PYTORCH_CUDA_ALLOC_CONF": "expandable_segments:True"
      }
    },
    "run_identity": {
      "value": "cl829-reference-smoke-b"
    },
    "run_phase": {
      "value": "server_test"
    },
    "seed": {
      "value": 20261008
    },
    "seed_policy": {
      "value": {
        "first": 20261006,
        "required_followups": [
          20261007,
          20261008
        ]
      }
    },
    "segment": {
      "value": {
        "compare_checkpoint_epochs": [
          1,
          2
        ],
        "max_epochs": 2,
        "sample_indices_file": {
          "path": "/home/thsxw/mtr_formal_118/smoke_v1/input/indices.json",
          "sha256": "656abe120dc1aaac07f8360af00dc771aa0e72f043c2862f1cb497357b0c7e2f"
        }
      }
    },
    "site_pth_bindings": {
      "value": {
        "files": {
          "cl820_runtime.pth": "ce6517cc321ee5dbb5a05e1e2988715684dbe48aadcb00696f47e4009c0a602b",
          "distutils-precedence.pth": "2638ce9e2500e572a5e0de7faed6661eb569d1b696fcba07b0dd223da5f5d224"
        },
        "purelib": "/home/thsxw/cl820/cl823/venv/lib/python3.10/site-packages"
      }
    },
    "stage_name": {
      "value": "mtr_training"
    },
    "stage_test_cap_bytes": {
      "value": 17179869184
    },
    "strategy": {
      "value": "auto"
    },
    "test_application": {
      "value": null
    },
    "train_batch_size": {
      "value": 64
    },
    "train_roots": {
      "value": [
        {
          "artifact_sha256": "bcb026f6226227cddd135092cc66ae3dcaf176bb45b9f4cc61b3e4f50114e2f8",
          "h5_dir": "/home/thsxw/labdrive_home/cl820_sample1024",
          "h_count": 1024,
          "max_data_num": null,
          "root_id": "cl820_sample1024",
          "starting_frame": 0,
          "train_data_path": "/home/thsxw/labdrive_home/cl820_sample1024"
        }
      ]
    },
    "train_shuffle": {
      "value": false
    },
    "unitraj_root": {
      "value": "/home/thsxw/cl820/cl823/src"
    },
    "upstream_config_yaml": {
      "value": {
        "path": "/home/thsxw/cl820/cl823/src/unitraj/configs/config.yaml",
        "sha256": "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b"
      }
    },
    "use_cache": {
      "value": true
    },
    "verification_roots": {
      "value": "__PENDING_DECISION__"
    },
    "write_domain": {
      "value": "/home/thsxw/mtr_formal_118/smoke_v1"
    }
  },
  "mtr": {
    "anchors": {
      "path": "/home/thsxw/mtr_eval_118_20261212/payload/nuplan_intention_points.pkl",
      "sha256": "c1d3ca46cde28bebfc4c41baf5f2cef699ceb242ccc4fea10bfdfd71633b38fa"
    },
    "dataset": "nuplan",
    "extra_purelib": [
      "/home/thsxw/cl820/venv/lib/python3.10/site-packages"
    ],
    "mount": {
      "fstype": "fuse.sshfs",
      "path": "/home/thsxw/labdrive_home",
      "source": "thsxw@140.112.28.100:/home"
    },
    "mount_status_path": "/home/thsxw/mtr_formal_118/smoke_v1/control/reference_mount_b.json",
    "order": {
      "path": "/home/thsxw/mtr_formal_118/smoke_v1/input/ordered.jsonl",
      "sha256": "3f713e0ef494e74ce92cd6734664db438cff702c92e622103207a8a54b0175a0"
    },
    "purpose": "smoke",
    "reference_backward": true,
    "registered_identity": "cl829-reference-smoke-118",
    "registration": {
      "path": "/home/thsxw/mtr_formal_118/smoke_v1/control/reference_smoke_registration.json",
      "sha256": "0c243b3ea84855468f39ea58f619f4d0bfcffa9220ce7b76f4c33323bda6ea1e"
    },
    "replica": {
      "mount": {
        "fstype": "fuse.sshfs",
        "path": "/home/thsxw/labdrive_home",
        "source": "thsxw@140.112.28.100:/home"
      },
      "path": "/home/thsxw/labdrive_home/mtr_formal/reference_smoke_b"
    },
    "restart": null
  },
  "schema": "cl94-run-config-v2",
  "status": "CL829_SMOKE_ONLY"
}
EOF_23
echo '602c88d17e32abe6e1d76499e468a2cd7589a9c3a92364a1c02ccd30d38f4f45  payload/EVAL_08_118_GPU1.json' | sha256sum -c --quiet
test ! -e $P/tools/chain_checks_s08.sh
cat > $P/tools/chain_checks_s08.sh <<'EOF_24'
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
 checks_gpu1_s08_w2) CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8;;
 checks_gpu0_s08_w2) CARD=GPU-24d17003-cd42-7adc-fa80-2da689e6f151;;
 *) echo "unknown set"; exit 2;;
esac
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261008 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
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
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u tools/ledger_4090_s08_pc.py supervise --job "jobs/$SET/$JOB.json" --job-sha256 "$SHA" --gpu-increment-mib "$MIB" >> "$L/$JOB.out" 2>> "$L/$JOB.err" < /dev/null
    RC=$?
    test $RC -eq 4 || break
    sleep 60
  done
  echo "$RC" > "$L/$JOB.rc"
  echo "$(date -Is) end $JOB rc $RC"
  if [ $RC -eq 4 ]; then echo "card busy, chain ends"; break; fi
  compare
done < "$P/jobs/$SET/ORDER.txt"
if [ "$SET" = checks_gpu0_s08_w2 ]; then           # the two-card control needs the same two ledgers from GPU1
  for I in $(seq 1 1440); do
    if [ -f $O/gpu1_formal_off_s08/LEDGER.jsonl ] && [ -f $O/gpu1_cert_off_s08/LEDGER.jsonl ]; then break; fi
    [ -f $P/log/checks_gpu1_s08_w2/CHAIN_DONE ] && break
    sleep 60
  done
fi
compare
if [ "$SET" = checks_gpu0_s08_w2 ]; then
  env $ENVV CUDA_VISIBLE_DEVICES= $PY -B tools/judge_k4.py $L/cmp/K4f.json $L/cmp/K4c.json $L/K4_PASS.txt > $L/K4_JUDGE.out 2>&1
  RC=$?
  echo "$(date -Is) K4_JUDGE_EXIT $RC"
fi
nvidia-smi -i $CARD --query-gpu=memory.used --format=csv,noheader
date -Is > "$L/CHAIN_DONE"
EOF_24
echo 'a4e699bf9da90f09715c53eaacc39190e57aa8ce5d02e0d7ada8e13bbad06f4f  tools/chain_checks_s08.sh' | sha256sum -c --quiet
test ! -e $P/tools/judge_k4.py
cat > $P/tools/judge_k4.py <<'EOF_25'
"""Two-card control: may one seed be split over both cards of 118?  The rule of seed 06 (judge_checks.py, K4): the 32 check windows give bitwise the same
five outputs on GPU1 and GPU0, in the formal and in the certificate packing.   usage: python -B judge_k4.py K4f.json K4c.json PASS_FILE     (no arguments: self-test)
PASS_FILE is written only if both pairs hold; the production chain uses the second card only if that file exists.  Exit 0 yes, 1 no."""
import copy
import json
import sys
from pathlib import Path

ACTIONS = 18832


def holds(f, c):
    want = ((f, 128, 'gpu1_formal_off', 'gpu0_formal_off'), (c, 1, 'gpu1_cert_off', 'gpu0_cert_off'))
    return [bool(d and d.get('comparable') and d['actions'] == ACTIONS and d['bitwise_equal_actions'] == ACTIONS and d['all_equal'] and d['windows'] == 32 and d['a']['batch'] == d['b']['batch'] == size
                 and Path(d['a']['dir']).name.startswith(a) and Path(d['b']['dir']).name.startswith(b)) for d, size, a, b in want]


def selftest():
    d = lambda size, a, b: dict(comparable=True, actions=ACTIONS, bitwise_equal_actions=ACTIONS, all_equal=True, windows=32, a=dict(dir='/x/' + a, batch=size), b=dict(dir='/x/' + b, batch=size))
    f, c = d(128, 'gpu1_formal_off_s08', 'gpu0_formal_off_s08'), d(1, 'gpu1_cert_off_s08', 'gpu0_cert_off_s08')
    ok = {'both packings equal': holds(f, c) == [True, True]}
    one = copy.deepcopy(c)
    one.update(bitwise_equal_actions=ACTIONS - 1, all_equal=False)
    ok['must fail: one certificate action differs'] = holds(f, one) == [True, False]
    ok['must fail: a pair is missing'] = holds(f, None) == [True, False]
    ok['must fail: both ledgers of one card'] = holds(d(128, 'gpu1_formal_off_s08', 'gpu1_formal_off_s08'), c) == [False, True]
    ok['must fail: the formal pair given twice'] = holds(f, f) == [True, False]
    for k, v in ok.items():
        print('PASS' if v else 'FAIL', 'SELFTEST', k)
    return all(ok.values())


if __name__ == '__main__':
    if not selftest():
        sys.exit(3)
    if len(sys.argv) > 1:
        d = [json.loads(Path(p).read_text(encoding='utf-8')) if Path(p).is_file() else None for p in sys.argv[1:3]]
        h = holds(*d)
        for n, x, y in zip(('K4f', 'K4c'), h, d):
            print('PASS' if x else 'FAIL', n, 'missing' if not y else 'equal %s of %s' % (y.get('bitwise_equal_actions'), y.get('actions')))
        if all(h):
            with open(sys.argv[3], 'x', encoding='utf-8') as f:
                f.write('two-card control holds\n')
        sys.exit(0 if all(h) else 1)
EOF_25
echo '87bacccb81a75feab38d727ad2a9dc3960564b38c62d6b086296f3d9c30ba7d0  tools/judge_k4.py' | sha256sum -c --quiet
test ! -e $P/tools/ledger_4090_s08_pc.py
cat > $P/tools/ledger_4090_s08_pc.py <<'EOF_26'
"""MTR nuPlan evaluation on one RTX 4090 of 118: one job = one ledger over a list of registered windows.  No labels are read.

Accepted parts used unchanged: entry_tp.run_window / load_input / readback (r4 throughput tree), editor, formal_model_118.build.
PC candidate only. supervise --job JOB.json --job-sha256 H --gpu-increment-mib M [--second-increment-mib N]   starts W worker processes (own children only); windows are taken one by one from a shared list,
                                          largest first; each window becomes one shard, written by the same npz layout as entry.write_ledger,
                                          read back on the lab drive and listed with its digest.  A stopped job is continued with the same
                                          command: finished shards are kept after their digest is checked.
kinds: ledger (formal batch 128 | certificate batch 1; order natural | permuted; batch may differ for the batch-change check),
       originals (S0 alone, S0 first in its natural batch, S0 last in a batch of other actions), future (synthetic future fields).
A job with "purpose": "production" needs "release": a JSON file naming this job's content digest (job_core_sha256); checks do not.
r2: the per-process hash timing is taken out of the model identity before the workers are compared (it differs between processes in real mode).
second_card (optional, {gpu_uuid, formal_config, formal_config_sha256, workers}): with N > 0 and N MiB free there, further workers run on that card; else the job runs on one card.
Exit: 0 complete; 2 refused; 3 a worker failed or a window is missing; 4 the card is not free (nothing started).
"""
import argparse
import hashlib
import importlib
import io
import json
import os
import queue
import shutil
import subprocess
import sys
import threading
import time
import traceback
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
KEYS = ('traj', 'probs', 'kept_ids', 'kept_traj', 'top1')
SIZE = {'formal': 128, 'certificate': 1}


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def jwrite(p, obj):
    tmp = '%s.part%d' % (p, os.getpid())
    with open(tmp, 'w', encoding='utf-8') as f:
        f.write(json.dumps(obj, sort_keys=True, indent=1, ensure_ascii=False) + '\n')
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, p)


def core_sha(job):
    return sha_bytes(json.dumps({k: v for k, v in job.items() if k != 'release'}, sort_keys=True, separators=(',', ':')).encode('utf-8'))


def load_job(path, want):
    data = Path(path).read_bytes()
    if sha_bytes(data) != want:
        raise SystemExit('REFUSED: job digest')
    job = json.loads(data)
    if job['schema'] != 'cl829-mtr-ledger-job-v1' or job['kind'] not in ('ledger', 'originals', 'future') or job['purpose'] not in ('check', 'production', 'rehearsal'):
        raise SystemExit('REFUSED: job schema')
    if job['kind'] == 'ledger' and (job['order'] not in ('natural', 'permuted') or (job['purpose'] == 'production' and (job['order'] != 'natural' or job['batch'] != SIZE[job['packing']]))):
        raise SystemExit('REFUSED: a production ledger is natural order with the registered batch')
    if job['purpose'] == 'production':
        rel = json.loads(Path(job['release']).read_text(encoding='utf-8')) if job.get('release') and Path(job['release']).is_file() else {}
        if rel.get('schema') != 'cl829-mtr-ledger-release-v1' or rel.get('job_core_sha256') != core_sha(job) or rel.get('seed') != job['seed'] \
                or not all(len(str(rel.get(k, ''))) == 64 for k in ('release_doc_sha256',)):
            raise SystemExit('REFUSED: no release file naming this job')
    if 'second_card' in job:
        s = job['second_card']
        if job['kind'] != 'ledger' or set(s) != {'gpu_uuid', 'formal_config', 'formal_config_sha256', 'workers'} or s['gpu_uuid'] == job['gpu_uuid'] or type(s['workers']) is not int or s['workers'] < 1:
            raise SystemExit('REFUSED: second card')
    return job


def job_on(job, index):
    """The job as worker number index sees it: workers from job['workers'] on belong to the second card."""
    s = job.get('second_card')
    return dict(job, **{k: s[k] for k in ('gpu_uuid', 'formal_config', 'formal_config_sha256')}) if s and index >= job['workers'] else job


def same_model(ready, job):
    """All workers hold the same model under the same flags.  The three identity fields that name the card are compared with the card's own plan instead."""
    def bare(r):
        i = dict(r['identity'])
        i.pop('formal_config', None)
        i.pop('formal_config_sha256', None)
        if isinstance(i.get('required_process_env'), dict):
            i['required_process_env'] = {k: v for k, v in i['required_process_env'].items() if k != 'CUDA_VISIBLE_DEVICES'}
        return i
    if any(bare(r) != bare(ready[0]) or r['flags'] != ready[0]['flags'] for r in ready):
        return False
    if job['mode'] != 'real':
        return True
    plan = [(job_on(job, r['index']), r['identity']) for r in ready]
    return all(i['formal_config'] == j['formal_config'] and i['formal_config_sha256'] == j['formal_config_sha256'] and i['required_process_env']['CUDA_VISIBLE_DEVICES'] == j['gpu_uuid'] for j, i in plan)


def window_list(job):
    data = Path(job['windows_jsonl']).read_bytes()
    if sha_bytes(data) != job['windows_jsonl_sha256']:
        raise SystemExit('REFUSED: window list digest')
    rows = [json.loads(x) for x in data.decode('utf-8').splitlines()]
    if [r['index'] for r in rows] != list(range(len(rows))) or len(rows) != job['windows_total'] or not all(r['all_equal'] for r in rows):
        raise SystemExit('REFUSED: window list content')
    chosen = rows if job['selection'] == 'all' else [rows[i] for i in job['selection']]
    for r in chosen:
        occ = r['n_slots'] - 1
        r['n_actions'] = 1 + occ + occ * r['n_candidates']
    return chosen


# ------------------------------------------------------------------ forward passes --------------------------------------------------------

def run_rows(E, adapter, meta, arrays, actions, idx, bs):
    """The accepted per-batch work (build, identity and tensor checks, forward) for the actions idx in that order."""
    np = E.np
    s0, cand = ({f: arrays[p + f] for f in E.AGENT_FIELDS} for p in ('s0_', 'cand_'))
    preds, post, hashes, sizes = [], [], [], []
    for start in range(0, len(idx), bs):
        chunk = [actions[k] for k in idx[start:start + bs]]
        built = E.editor.build_actions(s0, cand, chunk)
        for j, (kind, o, i) in enumerate(chunk):
            post.append(E.editor.check_identity(meta['slot_ids'], kind, o, meta['cand_ids'], i, meta['target_id']))
            if any(not E.editor.arrays_equal(built[f][j, 0], s0[f][0]) for f in E.AGENT_FIELDS):
                raise ValueError('Target row changed')
            if kind == E.A_S0 and any(not E.editor.arrays_equal(built[f][j], s0[f]) for f in E.AGENT_FIELDS):
                raise ValueError('Native changed')
            if kind == E.A_REP and any(not E.editor.arrays_equal(built[f][j, -1], cand[f][i]) for f in E.AGENT_FIELDS):
                raise ValueError('Named candidate not at tail')
            hashes.append(E.editor.tensor_digest(built, j))
        preds.append(adapter.forward(built, arrays, meta))
        sizes.append(len(chunk))
    return {k: np.concatenate([p[k] for p in preds]) for k in preds[0]}, post, hashes, sizes


def ledger_window(E, adapter, meta, arrays, job):
    if job['order'] == 'natural':
        return E.run_window(adapter, meta, arrays, job['batch'])
    np = E.np
    actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
    seed = int(sha_bytes(('cl829-batch-position|%s' % meta['window_id']).encode())[:16], 16)
    perm = np.random.default_rng(seed).permutation(len(actions))
    out, post, hashes, sizes = run_rows(E, adapter, meta, arrays, actions, perm.tolist(), job['batch'])
    back = np.argsort(perm, kind='stable')                                     # stored in the canonical action order
    out = {k: v[back] for k, v in out.items()}
    out.update(a_type=np.asarray([a[0] for a in actions], dtype=np.int8), o_slot=np.asarray([a[1] for a in actions], dtype=np.int16),
               i_index=np.asarray([a[2] for a in actions], dtype=np.int32), run_position=back.astype(np.int32))
    side = dict(meta, n_actions=len(actions), post_ids=[post[k] for k in back], tensor_sha256=[hashes[k] for k in back], batches=sizes, order='permuted', permutation_seed=seed)
    return out, side


def originals_window(E, adapter, meta, arrays):
    """S0 in three packings: alone, first of its natural batch, last after other actions of the same window."""
    actions = E.editor.enumerate_actions(meta['slot_ids'], meta['cand_ids'])
    n = min(len(actions), 128)
    rows = []
    for idx, at in (([0], 0), (list(range(n)), 0), (list(range(1, n)) + [0], n - 1)):
        out, _, hashes, _ = run_rows(E, adapter, meta, arrays, actions, idx, 128)
        rows.append(({k: v[at:at + 1] for k, v in out.items()}, hashes[at]))
    if len({h for _, h in rows}) != 1:
        raise ValueError('S0 tensors differ between packings')
    out = {k: E.np.concatenate([r[0][k] for r in rows]) for k in KEYS}
    return out, dict(meta, n_actions=3, packings=['alone', 'first of %d' % n, 'last of %d' % n], tensor_sha256=[h for _, h in rows])


def build_adapter(E, job):
    if job['mode'] == 'synthetic':
        if job['purpose'] == 'production':
            raise ValueError('synthetic production')
        adapter = E.make_adapter(E.ROOT, 'synthetic', job['seed'])
        adapter.identity['checkpoint_hash_seconds'] = time.perf_counter() + os.getpid()  # as in real mode: differs per process
        return adapter, {'mode': 'synthetic'}
    import torch
    if os.environ.get('CUDA_VISIBLE_DEVICES') != job['gpu_uuid']:
        raise RuntimeError('CUDA_VISIBLE_DEVICES is not the planned card')
    sys.path.append(job['tools_dir'])
    built = importlib.import_module(job['build_module']).build(job['entry_dir'], job['formal_config'], job['formal_config_sha256'], job['lineage'], 40, 40, check_env=False, log=lambda s: None)
    built['identity']['float32_matmul_precision'] = 'highest'
    if built['identity']['checkpoint_sha256'] != job['checkpoint_sha256']:
        raise ValueError('checkpoint')
    built['entry'].entry_determinism.apply_mode(torch, bool(job['strict']), False)
    name = torch.cuda.get_device_name(0)
    if torch.cuda.device_count() != 1 or name != job['gpu_name']:
        raise RuntimeError('device %s' % name)
    adapter = E.make_adapter_formal(E.ROOT, job['seed'], built['model'], built['mtr_module'], built['identity'], 'cuda:0', 'highest')
    flags = {'deterministic_algorithms': torch.are_deterministic_algorithms_enabled(), 'cudnn_deterministic': torch.backends.cudnn.deterministic,
             'cudnn_benchmark': torch.backends.cudnn.benchmark, 'matmul_precision': torch.get_float32_matmul_precision(), 'device_name': name, 'mode': 'real'}
    if flags['deterministic_algorithms'] != bool(job['strict']) or flags['cudnn_benchmark']:
        raise RuntimeError('determinism flags %r' % flags)
    return adapter, flags


# ------------------------------------------------------------------ worker ----------------------------------------------------------------

class Writer(threading.Thread):
    """Writes shards to the lab drive, reads them back, lists them.  If the lab drive does not take a shard, the shard waits in the local
    spool and the write is repeated; the queue holds one shard, so the forward pass waits too."""

    def __init__(self, job, out, rows_path):
        super().__init__(daemon=True)
        self.job, self.out, self.rows_path, self.q, self.error = job, Path(out), rows_path, queue.Queue(maxsize=1), None
        self.busy = 0.0

    def put_shard(self, name, data, want):
        path = self.out / name
        tmp = path.with_name('.%s.part' % path.name)
        with open(tmp, 'wb') as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
        if sha_file(path) != want:
            raise OSError('readback digest differs')

    def run(self):
        while True:
            item = self.q.get()
            if item is None:
                return
            try:
                name, data, row = item
                t, spool, begun = time.time(), None, time.time()
                while True:
                    try:
                        self.put_shard(name, data, row['sha256'])
                        break
                    except OSError as e:
                        if spool is None:
                            spool = Path(self.job['spool']) / Path(name).name
                            spool.write_bytes(data)
                        print(json.dumps({'event': 'lab_drive_wait', 'file': name, 'error': repr(e), 'unix': time.time()}), flush=True)
                        if time.time() - begun > self.job['lab_drive_wait_s']:
                            raise
                        time.sleep(self.job.get('lab_drive_retry_s', 60))
                with open(self.rows_path, 'a', encoding='utf-8') as f:
                    f.write(json.dumps(row, sort_keys=True) + '\n')
                    f.flush()
                    os.fsync(f.fileno())
                if spool is not None:
                    os.unlink(spool)
                self.busy += time.time() - t
            except Exception as e:
                self.error = repr(e)
                while self.q.get() is not None:
                    pass
                return


def worker(a):
    t0 = time.time()
    job = job_on(load_job(a.job, a.job_sha256), a.index)
    ctl = Path(job['ctl'])
    sys.path.insert(0, job['r4_dir'])
    import entry_tp as E
    import torch
    torch.set_num_threads(1)
    chosen = window_list(job)
    adapter, flags = build_adapter(E, job)
    hash_s = adapter.identity.pop('checkpoint_hash_seconds', None)
    jwrite(ctl / ('ready_%02d.json' % a.index), {'index': a.index, 'pid': os.getpid(), 'card': os.environ.get('CUDA_VISIBLE_DEVICES'), 'flags': flags, 'identity': adapter.identity, 'checkpoint_hash_s': hash_s, 'build_s': round(time.time() - t0, 2)})
    while not (ctl / 'GO').exists():
        if (ctl / 'STOP').exists():
            return 0
        time.sleep(0.05)
    writer = Writer(job, job['out'], ctl / ('rows_%02d.jsonl' % a.index))
    writer.start()
    done = json.loads((ctl / 'DONE_BEFORE.json').read_text(encoding='utf-8'))
    order = sorted((r for r in chosen if r['window_id'] not in done), key=lambda r: (-r['n_actions'], r['index']))
    n = rows_done = 0
    t_load = t_run = t_queue = 0.0
    for r in order:
        if (ctl / 'STOP').exists() or writer.error:
            break
        try:
            os.close(os.open(ctl / 'claims' / r['window_id'], os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        t = time.time()
        _, windows = E.load_input(Path(job['inputs_root']) / r['window_id'] / 'INPUT.json', r['input_sha256'])
        (meta, arrays, digest), = windows
        if meta['window_id'] != r['window_id'] or digest != r['history_sha256']:
            raise ValueError('input identity')
        t1 = time.time()
        if job['kind'] == 'ledger':
            out, side = ledger_window(E, adapter, meta, arrays, job)
            if len(out['a_type']) != r['n_actions']:
                raise ValueError('action count')
        elif job['kind'] == 'originals':
            out, side = originals_window(E, adapter, meta, arrays)
        else:
            side = dict(meta, **E.future_independence_check(adapter, meta, arrays, job['batch']))
            out = {'pass': E.np.asarray(side['pass'])}
        side.update(input_sha256=digest, seed=job['seed'], packing=job.get('packing'), batch_size=job.get('batch'), strict=bool(job['strict']), checkpoint_sha256=adapter.identity['checkpoint_sha256'])
        t2 = time.time()
        buf = io.BytesIO()
        E.np.savez(buf, side_json=E.np.frombuffer(E.canonical_json(side).encode('utf-8'), dtype=E.np.uint8), **out)
        data = buf.getvalue()
        name = 'w/' + E.shard_key(r['window_id']) + '.npz'
        row = {'window_id': r['window_id'], 'file': name, 'sha256': sha_bytes(data), 'n_actions': int(side['n_actions']) if 'n_actions' in side else int(side['rows']),
               'bytes': len(data), 'index': r['index'], 'worker': a.index, 'run_s': round(t2 - t1, 4)}
        if job['kind'] == 'future':
            row['pass'] = bool(side['pass'])
        writer.q.put((name, data, row))
        t3 = time.time()
        t_load, t_run, t_queue = t_load + t1 - t, t_run + t2 - t1, t_queue + t3 - t2
        n, rows_done = n + 1, rows_done + row['n_actions']
    writer.q.put(None)
    writer.join()
    peak = torch.cuda.max_memory_reserved() if flags.get('mode') == 'real' else 0
    jwrite(ctl / ('end_%02d.json' % a.index), {'index': a.index, 'windows': n, 'actions': rows_done, 'load_s': t_load, 'run_s': t_run, 'queue_s': t_queue, 'write_s': writer.busy,
                                             'error': writer.error, 'peak_reserved': int(peak), 'ended': time.time()})
    return 3 if writer.error else 0


# ------------------------------------------------------------------ supervisor ------------------------------------------------------------

def card_free(job, increment_mib):
    # A signed per-job incremental budget includes all workers, contexts
    # and non-Torch allocations. Occupied memory is already excluded by free.
    cards = {'GPU-24d17003-cd42-7adc-fa80-2da689e6f151': '0', 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8': '1'}
    card = job['gpu_uuid']
    name = 'NVIDIA GeForce RTX 4090'
    if job['seed'] != 20261008 or card not in cards or job['gpu_name'] != name:
        return False, 'outside 118 s08 binding'
    if type(increment_mib) is not int or increment_mib <= 0:
        return False, 'missing per-job incremental MiB'
    q = ['nvidia-smi', '-i', card, '--query-gpu=index,uuid,name,memory.free',
         '--format=csv,noheader,nounits']
    mem = subprocess.run(q, capture_output=True, text=True, timeout=30)
    if mem.returncode or len(mem.stdout.splitlines()) != 1:
        return False, 'unavailable GPU reading'
    row = [s.strip() for s in mem.stdout.strip().split(',')]
    if len(row) != 4 or row[:3] != [cards[card], card, name] or not row[3].isdecimal():
        return False, 'identity or memory reading differs'
    available = int(row[3])
    return available >= increment_mib, dict(uuid=card, free_mib=available, incremental_mib=increment_mib)


def finished(job, rows_dir, chosen):
    """Rows of earlier runs of this job whose shard is on the lab drive with the listed digest."""
    want = {r['window_id'] for r in chosen}
    good = {}
    for p in sorted(rows_dir.glob('rows_*.jsonl')):
        for line in p.read_text(encoding='utf-8').splitlines():
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r['window_id'] in want and r['window_id'] not in good:
                f = Path(job['out']) / r['file']
                if f.is_file() and f.stat().st_size == r['bytes'] and sha_file(f) == r['sha256']:
                    good[r['window_id']] = r
    return good


def supervise(a):
    job = load_job(a.job, a.job_sha256)
    chosen = window_list(job)
    out, ctl, spool = Path(job['out']), Path(job['ctl']), Path(job['spool'])
    if job['mode'] == 'real':
        free, note = card_free(job, a.gpu_increment_mib)
        print(json.dumps({'event': 'card', 'free': free, 'note': note}), flush=True)
        if not free:
            return 4
    second = job.get('second_card') and a.second_increment_mib
    if second and job['mode'] == 'real':
        second, note = card_free(job_on(job, job['workers']), a.second_increment_mib)
        print(json.dumps({'event': 'second_card', 'free': second, 'note': note}), flush=True)
    if shutil.disk_usage(spool.parent).free < job['local_free_min'] or shutil.disk_usage(out.parent).free < job['out_free_min']:
        print('REFUSED: free space', shutil.disk_usage(spool.parent).free, shutil.disk_usage(out.parent).free)
        return 2
    if out.exists():
        if not (out / 'JOB.json').is_file() or sha_file(out / 'JOB.json') != a.job_sha256 or (out / 'LEDGER.jsonl').exists():
            print('REFUSED: output belongs to another job or is complete')
            return 2
    else:
        (out / 'w').mkdir(parents=True)
        (out / 'JOB.json').write_bytes(Path(a.job).read_bytes())
    done = {}
    if ctl.exists():                                                            # an earlier run of this job: keep its records aside
        if not (ctl / 'JOB_SHA256').is_file() or (ctl / 'JOB_SHA256').read_text() != a.job_sha256:
            print('REFUSED: control folder belongs to another job')
            return 2
        old = [p for p in ctl.parent.glob(ctl.name + '.run*')]
        ctl.rename(ctl.with_name('%s.run%02d' % (ctl.name, len(old) + 1)))
    for p in sorted(ctl.parent.glob(ctl.name + '.run*')):
        for k, v in finished(job, p, chosen).items():
            done.setdefault(k, v)
    ctl.mkdir(parents=True)
    (ctl / 'claims').mkdir()
    spool.mkdir(parents=True, exist_ok=True)
    (ctl / 'JOB_SHA256').write_text(a.job_sha256)
    jwrite(ctl / 'DONE_BEFORE.json', done)
    t0 = time.time()
    print(json.dumps({'event': 'start', 'unix': t0, 'job': job['name'], 'windows': len(chosen), 'kept': len(done), 'actions': sum(r['n_actions'] for r in chosen)}), flush=True)
    left = max(1, len(chosen) - len(done))
    numbers = list(range(min(job['workers'], left)))
    if second:
        numbers += [job['workers'] + i for i in range(min(job['second_card']['workers'], max(0, left - job['workers'])))]
    W = len(numbers)
    procs = [subprocess.Popen([sys.executable, '-B', '-u', str(Path(__file__).resolve()), 'worker', '--job', a.job, '--job-sha256', a.job_sha256, '--index', str(i)],
                              stdin=subprocess.DEVNULL, stdout=open(ctl / ('worker_%02d.out' % i), 'wb'), stderr=open(ctl / ('worker_%02d.err' % i), 'wb'),
                              env=dict(os.environ, CUDA_VISIBLE_DEVICES=job['second_card']['gpu_uuid']) if i >= job['workers'] else None) for i in numbers]
    failed, gone, last = False, False, t0
    while any(p.poll() is None for p in procs):
        if not failed and any(p.poll() not in (None, 0) for p in procs):
            failed = True
            (ctl / 'STOP').write_text('a worker failed')
        if not gone and not failed and len(list(ctl.glob('ready_*.json'))) == W:
            ids = [json.loads(p.read_text(encoding='utf-8')) for p in sorted(ctl.glob('ready_*.json'))]
            if not same_model(ids, job):
                failed = True
                (ctl / 'STOP').write_text('workers loaded different models')
            else:
                (ctl / 'GO').write_text('go')
                gone, t_go = True, time.time()
                print(json.dumps({'event': 'go', 'build_s': max(i['build_s'] for i in ids), 'flags': ids[0]['flags']}), flush=True)
        if time.time() - last >= job.get('status_s', 300):
            last = time.time()
            rows = [json.loads(x) for p in ctl.glob('rows_*.jsonl') for x in p.read_text(encoding='utf-8').splitlines()]
            print(json.dumps({'event': 'progress', 'unix': last, 'windows': len(rows) + len(done), 'of': len(chosen), 'actions': sum(r['n_actions'] for r in rows), 'since_go_s': round(last - t_go) if gone else None}), flush=True)
        time.sleep(0.2)
    rows = dict(done)
    for p in sorted(ctl.glob('rows_*.jsonl')):
        for x in p.read_text(encoding='utf-8').splitlines():
            r = json.loads(x)
            rows[r['window_id']] = r
    missing = [r['window_id'] for r in chosen if r['window_id'] not in rows]
    ends = [json.loads(p.read_text(encoding='utf-8')) for p in sorted(ctl.glob('end_*.json'))]
    ok = not failed and not missing and all(p.returncode == 0 for p in procs) and not any(e['error'] for e in ends)
    result = dict(job=job['name'], job_sha256=a.job_sha256, complete=ok, windows=len(chosen), written=len(rows), missing=len(missing), kept_from_before=len(done),
                  actions=sum(r['n_actions'] for r in rows.values()), bytes=sum(r['bytes'] for r in rows.values()), seconds=round(time.time() - t0, 1),
                  since_go_s=round(time.time() - t_go, 1) if gone else None, workers=ends, worker_rc=[p.returncode for p in procs],
                  worker_cards={p.name[6:8]: json.loads(p.read_text(encoding='utf-8'))['card'] for p in sorted(ctl.glob('ready_*.json'))}, program_sha256=sha_file(__file__), labels_read=False)
    if ok:
        identity = json.loads((ctl / 'ready_00.json').read_text(encoding='utf-8'))
        ordered = [rows[r['window_id']] for r in chosen]
        lines = ''.join(json.dumps({k: r[k] for k in ('window_id', 'file', 'sha256', 'n_actions')}, sort_keys=True, separators=(',', ':')) + '\n' for r in ordered).encode('utf-8')
        sys.path.insert(0, job['r4_dir'])
        import entry_tp as E
        r4 = Path(job['r4_dir'])
        header = {'version': 'mtr-query-ledger-1', 'kind': job['kind'], 'packing': job.get('packing'), 'batch_size': job.get('batch'), 'order': job.get('order'), 'strict_determinism': bool(job['strict']),
                  'cache_header_sha256': job['windows_jsonl_sha256'], 'model': identity['identity'], 'flags': identity['flags'], 'frame': E.FRAME, 'window_order': [r['window_id'] for r in chosen],
                  'code': dict({p.name: sha_file(p) for p in sorted(r4.glob('*.py'))}, **{'editor.py': sha_file(r4.parent / 'work/editor.py'), Path(__file__).name: sha_file(__file__)}),
                  'input_producer': job['input_producer'], 'job_sha256': a.job_sha256, 'ledger_jsonl_sha256': sha_bytes(lines), 'scientific_ledger': job['purpose'] == 'production'}
        jwrite(out / 'HEADER.json', header)
        (out / 'LEDGER.jsonl').write_bytes(lines)
        result.update(ledger_jsonl_sha256=sha_file(out / 'LEDGER.jsonl'), header_sha256=sha_file(out / 'HEADER.json'))
        if job['kind'] == 'future':
            result['future_pass'] = sum(bool(r['pass']) for r in ordered)
    jwrite(ctl / 'RESULT.json', result)
    if ok:
        jwrite(out / 'RESULT.json', result)
    print('RESULT ' + json.dumps(result, sort_keys=True), flush=True)
    return 0 if ok else 3


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('what', choices=('supervise', 'worker'))
    p.add_argument('--job', required=True)
    p.add_argument('--job-sha256', required=True)
    p.add_argument('--index', type=int, default=0)
    p.add_argument('--gpu-increment-mib', type=int)
    p.add_argument('--second-increment-mib', type=int, default=0)
    a = p.parse_args()
    if a.what == 'supervise':
        return supervise(a)
    try:
        return worker(a)
    except Exception:
        traceback.print_exc()
        return 3


if __name__ == '__main__':
    sys.exit(main())
EOF_26
echo '468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262  tools/ledger_4090_s08_pc.py' | sha256sum -c --quiet
echo FILES_OK 27
setsid nohup bash -c 'bash tools/chain_checks_s08.sh checks_gpu1_s08_w2 > log/checks_gpu1_s08_w2/chain.log 2>&1 < /dev/null; bash diag_64_s08_w2/run_diag_s08.sh > diag_64_s08_w2/RUN.log 2>&1 < /dev/null' > /dev/null 2>&1 < /dev/null &
echo "CHAIN_PID $!"
setsid nohup bash tools/chain_checks_s08.sh checks_gpu0_s08_w2 > log/checks_gpu0_s08_w2/chain.log 2>&1 < /dev/null &
echo "GPU0_CHAIN_PID $!"
sleep 60
cat log/checks_gpu1_s08_w2/chain.log log/checks_gpu0_s08_w2/chain.log
tail -n 3 log/checks_gpu1_s08_w2/*.out | cut -c1-400
tail -c 600 log/checks_gpu1_s08_w2/*.err
echo START_DONE
