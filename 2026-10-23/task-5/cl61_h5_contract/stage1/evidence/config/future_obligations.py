"""Condition 1: future obligations = batches 7-20 by contract §3 (targets from A per batch) + dev estimate.
Inputs are the local read-only copies of each batch's committed conversion_binding.json (registered in
readonly_h5_inputs_and_filelock_20261026/FILES.json) and the A list 355221cd..."""
import csv
import gzip
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = Path(r'D:\Codex\2026-10-23\task-5\readonly_h5_inputs_and_filelock_20261026')
A = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_A\outputs\full_v1_0_2_final'
         r'\train_anchors_stride_02s_cap500.csv.gz')
A_SHA = '355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3'


def sha(b): return hashlib.sha256(b).hexdigest()


def reservation(targets):
    return ((((targets * 684254 * 5 + 3) // 4) + 4095) // 4096) * 4096 + 512 * 1024 * 1024


registered = {k: v['sha256'] for k, v in json.loads((BASE / 'FILES.json').read_text(encoding='utf-8'))['files'].items()}
assert sha(A.read_bytes()) == A_SHA
counts = {}
with gzip.open(A, 'rt', encoding='utf-8-sig', newline='') as handle:
    for x in csv.DictReader(handle):
        counts[(x['recording_id'], int(x['actual_anchor_timestamp_us']))] = (
            int(x['eligible_vehicle_target_count']), 'ego' in json.loads(x['eligible_vehicle_track_ids_json']))
batches = []
for n in range(6, 21):
    rel = 'runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-%04d/scenes/index/conversion_binding.json' % n
    path = BASE / 'originals' / rel
    raw = path.read_bytes()
    doc = json.loads(raw)
    keys = [(r['recording_id'], int(r['actual_anchor_timestamp_us'])) for r in doc['rows']]
    assert doc['batch_id'] == 'train-s02-batch-%04d' % n and len(set(keys)) == len(keys)
    targets = sum(counts[k][0] for k in keys)
    reg = [v for k, v in registered.items() if k.endswith(rel)]
    batches.append({'batch_id': doc['batch_id'], 'anchors': len(keys), 'a_targets': targets,
                    'ego_anchors': sum(counts[k][1] for k in keys), 'reservation_bytes': reservation(targets),
                    'conversion_binding_local_copy': str(path), 'sha256': sha(raw),
                    'sha256_registered_in_FILES_json': reg[0] if reg else None})
future = [b for b in batches if b['batch_id'] != 'train-s02-batch-0006']
dev_exact_x1000 = 2915 * 102 * 684254 * 125          # 2915 x 10.2 x 684254 x 1.25, scaled by 1000
dev = -(-dev_exact_x1000 // 1000)
doc = {'formula': 'reservation = ceil4K(targets x 684254 x 1.25) + 512 MiB (contract §3)', 'a_list_sha256': A_SHA,
       'batches': batches, 'batches_7_20_reservation_sum': sum(b['reservation_bytes'] for b in future),
       'batches_7_20_targets': sum(b['a_targets'] for b in future),
       'dev_estimate': {'bytes': dev, 'formula': 'ceil(2915 x 10.2 x 684254 x 1.25)', 'label': 'ESTIMATE'},
       'future_autobot_h5_total': sum(b['reservation_bytes'] for b in future) + dev}
raw = json.dumps(doc, indent=1).encode('utf-8')
(HERE / 'FUTURE_OBLIGATIONS.json').write_bytes(raw)
for b in batches:
    print(b['batch_id'], b['anchors'], b['a_targets'], b['reservation_bytes'], b['sha256'] == b['sha256_registered_in_FILES_json'])
print('7-20 sum', doc['batches_7_20_reservation_sum'], 'dev', dev, 'future total', doc['future_autobot_h5_total'], sha(raw))
