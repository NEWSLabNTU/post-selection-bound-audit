"""Verify locally saved CL788 r5 terminal evidence after a scope stop."""
from hashlib import sha256
import json
from pathlib import Path
import re


task = Path(__file__).resolve().parents[1]
root = task.parent
records = task / 'records'
ssh_log = root / 'cl471_wayformer_training/remote/ssh142_log'
window_actions = 7537
code_digest = '5d87e52a72f648e2e99ea97cc4cc8a953c393ee15af461c5305407e22ac89a8a'
control_digest = '1193500afc4f9c7fea6751181585f0d5d0388508273ac4ec13833c959f3ed6a8'


def demand(label, observed, expected):
    print(f'{label} observed={observed} expected={expected}')
    if observed != expected:
        raise ValueError(label)


def read_bound(path, expected):
    raw = path.read_bytes()
    demand(str(path.relative_to(root)) + ' sha256', sha256(raw).hexdigest(), expected)
    return raw


def get_record(number):
    base = ssh_log / f'{number:04d}_10.2.15.142'
    meta = json.loads((base / 'meta.json').read_bytes())
    demand(f'SSH #{number} rc', meta['rc'], 0)
    reply = read_bound(base / 'stdout.txt', meta['stdout_sha256']).decode('utf-8')
    read_bound(base / 'stderr.txt', meta['stderr_sha256'])
    return reply


def event(reply, tag):
    payloads = [v[len(tag) + 1:] for v in reply.splitlines() if v.startswith(tag + ' ')]
    demand(tag + ' row count', len(payloads), 1)
    return json.loads(payloads[0])


def read_step(number, op):
    reply = get_record(number)
    start = event(reply, 'CL788_R5_START')
    end = event(reply, 'CL788_R5_END')
    demand(f'{op} step and rc', (start['op'], end['op'], end['rc']), (op, op, 0))
    demand(f'{op} code hash in argv', start['command'][-1], code_digest)
    demand(f'{op} request hash in argv', start['command'][start['command'].index('--request-sha') + 1], end['request_sha256'])
    print('STEP', json.dumps(dict(op=op, start=start['time'], end=end['time'], remote_receipt=end['receipt']), sort_keys=True))
    return end


manifest = read_bound(task / 'SHA256SUMS_CL788_CODE_r5.txt', code_digest)
members = [line.split(None, 1) for line in manifest.decode().splitlines()]
demand('r5 code member count', len(members), 45)
for expected, name in members:
    read_bound(root / name, expected)
original = records / 'rehearsal_r4_exec_01/readback_174/model_check.json'
demand('original model control', json.loads(read_bound(original, control_digest))['status'], 'hold')

i1 = get_record(176)
i1_sha = re.findall(r'^I1_SHA \S+ observed=([0-9a-f]{64}) expected=([0-9a-f]{64})$', i1, re.M)
demand('I1 source rows', len(i1_sha), 2)
for observed, expected in i1_sha:
    demand('I1 server digest', observed, expected)
demand('I1 writer excerpt line count', len(re.findall(r'^I1_SOURCE ', i1, re.M)), 13)

preflight = get_record(177)
print('PREFLIGHT_DEVICE', json.dumps(event(preflight, 'CL788_142'), sort_keys=True))
print('PREFLIGHT_TRAINING', json.dumps(event(preflight, 'CL788_142_TRAINING'), sort_keys=True))

i2 = read_step(179, 'i2')
readback = records / 'rehearsal_r5_exec_01'
diag = json.loads(read_bound(readback / 'i2.json', i2['receipt']['sha256']))
read_bound(readback / 'i2.r5.gpu.json', i2['gpu']['receipt']['sha256'])
demand('I2 diagnostic receipt', (diag['all_passed'], diag['diagnostic_only'], diag['original_parameter_equal'], diag['controls_sha256']),
       (True, True, True, control_digest))
demand('I2 cases and passes', (len(diag['rows']), sum(r['passed'] for r in diag['rows'])), (16, 16))
diag_summary = []
for anchor in sorted({r['anchor_us'] for r in diag['rows']}):
    rows = [r for r in diag['rows'] if r['anchor_us'] == anchor]
    diag_summary.append(dict(anchor_us=anchor, count=len(rows), max_mm=1000 * max(r['max_xy_m'] for r in rows),
                             flips=sum(not r['top1_same'] for r in rows)))
print('I2_SUMMARY', json.dumps(diag_summary))

i3 = json.loads((records / 'i3_r5_actual/I3_SUMMARY.json').read_bytes())
raw_i3 = event((records / 'I3_R5_RAW.txt').read_text(encoding='utf-8'), 'CL788_I3')
demand('I3 raw and file agree', i3 == raw_i3, True)
demand('I3 evidence row count', len(i3['rows']), 4)
demand('I3 violation rows', len(read_bound(records / 'i3_r5_actual/I3_VIOLATIONS.jsonl', i3['violations_sha256']).splitlines()), 0)
for key, expected in [('S0', 4), ('D', 124), ('R', 7409), ('candidate', 239)]:
    demand(f'I3 {key} checked', sum(r['checked'][key] for r in i3['rows']), expected)
    demand(f'I3 {key} violations', sum(r['slot_pair_or_candidate_violations'][key] for r in i3['rows']), 0)
print('I3_SUMMARY', json.dumps(i3, sort_keys=True))

digests = {}
for op, n, batches in [('formal', 180, {'128': 57, '42': 1, '56': 1, '69': 1, '74': 1}),
                       ('certificate', 181, {'1': 7537})]:
    end = read_step(n, op)
    completion, gpu = end['receipt_body'], end['gpu']
    demand(f'{op} complete windows and actions', (completion['windows'], completion['actions']), (4, window_actions))
    demand(f'{op} GPU measured actions and streams', (gpu['actions'], gpu['concurrency']), (window_actions, 1))
    demand(f'{op} GPU batch histogram', gpu['batch_histogram'], batches)
    demand(f'{op} GPU status', gpu['status'], 'pass')
    digests[op] = completion['ledger_sha256']
    print('LEDGER_SUMMARY', json.dumps(dict(
        op=op, batch_histogram=batches, logical_bytes=gpu['output_logical_bytes'],
        forward_seconds=gpu['forward_seconds'], gpu_step_wall_seconds=gpu['wall_seconds'],
        forward_actions_s=window_actions/gpu['forward_seconds'], gpu_step_actions_s=window_actions/gpu['wall_seconds'],
        peak_allocated_bytes=gpu['peak_allocated_bytes'], peak_reserved_bytes=gpu['peak_reserved_bytes'],
        baseline_batch_s=gpu['baseline']['median_batch_s'], guard_samples=gpu['guard_sample_count'],
        max_training_ratio=gpu['guard_max_ratio'],
        max_training_median_s=gpu['baseline']['median_batch_s']*gpu['guard_max_ratio'],
        ledger_sha256=digests[op], gpu_receipt=gpu['receipt']), sort_keys=True))

packing = read_step(182, 'compare')
p = packing['receipt_body']
demand('packing action count', p['actions'], window_actions)
demand('packing ledger identities', (p['formal_sha256'], p['certificate_sha256']), (digests['formal'], digests['certificate']))
demand('packing receipt', p['status'], 'ready')
demand('packing maximum classifies as ready under the registered threshold', 0 <= p['max_xy_mm'] <= 0.1, True)
print('PACKING_SUMMARY', json.dumps(p, sort_keys=True))

access = read_step(183, 'access_check')['receipt_body']
demand('access check points to packing receipt', access['packing_sha256'], packing['receipt']['sha256'])
demand('access check disposition', (access['status'], access['comparison'], access['decision_sha256']), ('settled', 'include', None))
print('ACCESS_SUMMARY', json.dumps(access, sort_keys=True))

expected_downloads = ('formal/COMPLETE.json', 'formal/HEADER.json', 'formal/INDEX.json', 'formal/formal.r5.gpu.json',
                      'certificate/COMPLETE.json', 'certificate/HEADER.json', 'certificate/INDEX.json',
                      'certificate/certificate.r5.gpu.json', 'packing_receipt.json', 'DIFFERENCES.jsonl', 'access_check.json')
print('LOCAL_READBACK_DIRECTORY', readback, sorted(p.name for p in readback.iterdir()))
for name in expected_downloads:
    demand('local readback exists ' + name, (readback / name).is_file(), False)
print('Scope: existing local evidence only. The receipt bodies above were printed by the 142 steps. Full per-action readback and a new remote postflight are pending.')
