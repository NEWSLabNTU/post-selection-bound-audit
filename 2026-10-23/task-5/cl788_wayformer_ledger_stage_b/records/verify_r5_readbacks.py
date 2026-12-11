"""Audit completed four-window outputs using their actual terminal receipts."""
from hashlib import sha256
import json
from pathlib import Path
import statistics

task = Path(__file__).resolve().parents[1]
home = task.parent
readback = task/'records/rehearsal_r5_exec_01'
logs = home/'cl471_wayformer_training/remote/ssh142_log'
prior = (task/'records/rehearsal_r4_exec_01/readback_174/model_check.json').read_bytes()
control_digest = sha256(prior).hexdigest()
if control_digest != '1193500afc4f9c7fea6751181585f0d5d0388508273ac4ec13833c959f3ed6a8':
    raise ValueError('the held model-control receipt differs')

def read(path, wanted):
    raw = path.read_bytes()
    h = sha256(raw).hexdigest()
    print('DIGEST', path.name, f'observed={h}', f'expected={wanted}')
    if h != wanted:
        raise ValueError(f'file digest mismatch: {path}')
    return raw

def one(step, number):
    folder = logs/f'{number:04d}_10.2.15.142'
    meta = json.loads((folder/'meta.json').read_bytes())
    raw = read(folder/'stdout.txt',meta['stdout_sha256']).decode()
    end, = [json.loads(x.split(' ',1)[1]) for x in raw.splitlines() if x.startswith('CL788_R5_END ')]
    if meta['rc'] != 0 or end['op'] != step or end['rc'] != 0:
        raise ValueError('terminal status differs from completed step')
    return end

i2 = one('i2',179)
actual = json.loads(read(readback/'i2.json',i2['receipt']['sha256']))
if len(actual['rows']) != 16 or not actual['all_passed'] or not actual['diagnostic_only'] or not actual['original_parameter_equal']:
    raise ValueError('I2 case count, outcome or isolation differs')
if actual['controls_sha256'] != control_digest:
    raise ValueError('I2 does not share the original hold')
res = [r['max_xy_m'] for r in actual['rows']]
print('I2_SUMMARY',json.dumps(dict(cases=len(res), passed=sum(r['passed'] for r in actual['rows']),
                  highest_xy_mm=1000*max(res), top1_flips=sum(not r['top1_same'] for r in actual['rows']),
                  per_window_max_mm={a:1000*max(r['max_xy_m'] for r in actual['rows'] if r['anchor_us']==a)
                                     for a in sorted({r['anchor_us'] for r in actual['rows']})})))
i3 = json.loads((task/'records/i3_r5_actual/I3_SUMMARY.json').read_bytes())
none = read(task/'records/i3_r5_actual/I3_VIOLATIONS.jsonl',i3['violations_sha256'])
if none:
    raise ValueError('I3 rows need separate analysis')
print('I3_SUMMARY',json.dumps({k:sum(row['checked'][k] for row in i3['rows']) for k in ('S0','D','R','candidate')}))

metrics = {}
for op, number, size in (('formal',180,128),('certificate',181,1)):
    end = one(op,number)
    step = readback/op
    completion = json.loads(read(step/'COMPLETE.json',end['receipt']['sha256']))
    if completion != end['receipt_body'] or completion['windows'] != 4:
        raise ValueError('completion receipt differs from the recorded four-window run')
    ledger = json.loads(read(step/'INDEX.json',completion['ledger_sha256']))
    header = json.loads(read(step/'HEADER.json',ledger['header_sha256']))
    gpu = json.loads(read(step/(op+'.r5.gpu.json'),end['gpu']['receipt']['sha256']))
    if (header['controls_sha256'] != control_digest or header['control_record_utf8'].encode() != prior
            or header['fixed_permutation_hold'] is not True or header['batch_size'] != size):
        raise ValueError('ledger needs byte-exact original controls and its fixed batch')
    expected = {'128':57, '42':1, '56':1, '69':1, '74':1} if op=='formal' else {'1':7537}
    if (gpu['actions'] != 7537 or completion['actions'] != 7537 or gpu['status'] != 'pass'
            or gpu['batch_histogram'] != expected or gpu['concurrency'] != 1):
        raise ValueError('rehearsal action count or resource result differs')
    ratios = [d['ratio'] for d in gpu['during'] if d['ratio'] is not None]
    metrics[op] = dict(host_time=end['time'], actions=gpu['actions'], batch_histogram=gpu['batch_histogram'],
        forward_seconds=gpu['forward_seconds'], gpu_step_wall_seconds=gpu['wall_seconds'],
        forward_actions_s=gpu['actions']/gpu['forward_seconds'], gpu_step_actions_s=gpu['actions']/gpu['wall_seconds'],
        bytes=gpu['output_logical_bytes'],
        peak_allocated_GiB=max(r['peak_allocated_bytes'] for r in gpu['forward_batches'])/(1<<30),
        peak_reserved_GiB=max(r['peak_reserved_bytes'] for r in gpu['forward_batches'])/(1<<30),
        median_training_baseline_s=gpu['baseline']['median_batch_s'],
        median_training_last_s=gpu['during'][-1]['median_batch_s'],
        max_relative_training_increase=(max(ratios)-1) if ratios else None,
        ledger_sha256=completion['ledger_sha256'], original_hold_sha256=control_digest,
        guard_samples=len(gpu['during']), gpu_receipt_sha256=end['gpu']['receipt']['sha256'])
    print('LEDGER_SUMMARY',op,json.dumps(metrics[op],sort_keys=True))

packed = one('compare',182)
pack = json.loads(read(readback/'packing_receipt.json',packed['receipt']['sha256']))
differences = read(readback/'DIFFERENCES.jsonl',pack['differences_sha256'])
rows = [json.loads(line) for line in differences.splitlines()]
if (pack['actions'] != len(rows) or len(rows) != 7537 or pack['status'] != 'ready'
        or pack['formal_sha256'] != metrics['formal']['ledger_sha256']
        or pack['certificate_sha256'] != metrics['certificate']['ledger_sha256']
        or pack['top1_flips'] != sum(r['top1_flip'] for r in rows)
        or pack['max_xy_mm'] != max(r['max_xy_mm'] for r in rows)):
    raise ValueError('packing controls did not settle automatically')
print('PACKING_SUMMARY',json.dumps({**pack,'top1_e_median_mm':statistics.median(r['e_mm'] for r in rows),
                               'top1_e_max_mm':max(r['e_mm'] for r in rows),
                               'e6_max_mm':max(r['e6_mm'] for r in rows),
                               'max_probability_difference':max(r['max_probability_difference'] for r in rows)},sort_keys=True))
access = one('access_check',183)
a = json.loads(read(readback/'access_check.json',access['receipt']['sha256']))
if (a['status'] != 'settled' or a['comparison'] != 'include' or a['decision_sha256'] is not None
        or a['packing_sha256'] != packed['receipt']['sha256']):
    raise ValueError('access-check receipt differs from the label-free packing result')
print('ACCESS_CHECK_SUMMARY',json.dumps(a,sort_keys=True))
