"""Reconcile the saved, label-free model-check readback against pilot inputs."""
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent / 'rehearsal_r4_exec_01' / 'readback_174'
EXPECTED = {
    'model_check.json': '1193500afc4f9c7fea6751181585f0d5d0388508273ac4ec13833c959f3ed6a8',
    'model_check.gpu.json': '18a8a9e1371e2952915fc9ddfd99cde1abd0795f52f1404981e3f05e9c82a863',
    'model_check.gpu.before.json': 'd84d12045b1f71b8964f7245a562731168c04436b6781ee41929240c0d9f0ad8',
    'WINDOW_COUNTS.json': 'ecf98a45cc1835f3000748692dc2054d13296e6387a6223444b68cebb0f222d7',
    'INPUT_PREFLIGHT.json': '50a611b6bbc87176af16a823cd9f427ae3799240c7be0ca9bce38aefc46d29a3',
}
def bound(name):
    data = (ROOT/name).read_bytes()
    got = sha256(data).hexdigest()
    print(name, 'observed SHA', got, 'expected', EXPECTED[name])
    if got != EXPECTED[name]:
        raise ValueError('saved evidence moved')
    return json.loads(data)

model = bound('model_check.json')
gpu = bound('model_check.gpu.json')
live = bound('model_check.gpu.before.json')
counts = {w['window_id']: w for w in bound('WINDOW_COUNTS.json')}
inputs = bound('INPUT_PREFLIGHT.json')
if len(counts) != 4 or set(counts) != {w['wid'] for w in model['results']}:
    raise ValueError('rehearsal control window identity disagrees')
if inputs['cache_sha256'] != model['cache_sha256']:
    raise ValueError('pilot input identity differs between receipts')

print('CONTROL_DEVICE', live['cuda_visible'], 'gpu_step_occupied_before_start=', any(
    x['uuid'] == live['cuda_visible'] for x in live['apps']))
print('MODEL_SETUP_IDENTITY', json.dumps(model['model'], sort_keys=True))
p_all = []
n_repeat = 0
for w in model['results']:
    c = counts[w['wid']]
    r = w['repeat']
    rp = r['same_top1'] and r['max_xy_m'] <= 1e-5 and r['max_probability'] <= 1e-6
    n_repeat += rp
    p = w['permutations']
    p_all.extend(p)
    print('WINDOW', json.dumps(dict(anchor_us=c['key']['anchor_us'], occupancy=c['n_occ'],
        coverage=c['coverage'], L=c['L'], actions=c['native']+c['deletions']+c['replacements'],
        repeat=r, repeat_pass=rp, permutations=len(p),
        permutation_xy_mm=[x['max_xy_m']*1000 for x in p],
        permutation_top1=[bool(x['top1_same']) for x in p],
        permutation_pass=[bool(x['passed']) for x in p]), sort_keys=True))
print('CONTROL_SUMMARY', json.dumps(dict(status=model['status'], repeat_pass=n_repeat, repeat_n=4,
    permutations_n=len(p_all), permutation_pass=sum(x['passed'] for x in p_all),
    flips=sum(not x['top1_same'] for x in p_all), largest_xy_mm=max(x['max_xy_m'] for x in p_all)*1000,
    median_training_baseline=gpu['baseline']['median_batch_s'],
    median_training_last=gpu['during'][-1]['median_batch_s'],
    max_guard_ratio=max(x['ratio'] for x in gpu['during']),
    measured_single_control_actions=gpu['actions'],
    peak_allocated_MiB=max(x['peak_allocated_bytes'] for x in gpu['forward_batches']) / (1 << 20),
    peak_reserved_MiB=max(x['peak_reserved_bytes'] for x in gpu['forward_batches']) / (1 << 20)
),sort_keys=True))
