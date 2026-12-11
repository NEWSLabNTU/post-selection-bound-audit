"""Update the live pointer exec/CURRENT_WOMD_241_NAS.json from 07 a0001 to 07 a0002 (2026-12-08 19:4x), approved by the
user in chat ("Update the pointer"; s0708_recovery/USER_INSTRUCTION_20261208_194x_POINTER_S07_A0002.md).
Derived from update_pointer_s07_a0001_r2.py.

Keeps a byte copy of the a0001 pointer in s0708_recovery/CURRENT_WOMD_241_NAS.before_s07_a0002.json first. Every new
value is read from observed outputs, digest-checked: probe #6501 (a0001 failure, lineage, NAS publications), stage #6504
(receipt, restart document), launch #6505 (submission and readback of a0002).
usage: python -B update_pointer_s07_a0002.py [--dry]     --dry: compute and print the changes, write nothing.
"""
import base64, hashlib, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())
R = HERE / 's0708_recovery'
NW = HERE / 'night_watch_20261207'
POINTER = HERE.parent / 'CURRENT_WOMD_241_NAS.json'
COPY = R / 'CURRENT_WOMD_241_NAS.before_s07_a0002.json'
SSH = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log'
OLD_SHA = 'a25fc0d0789717628baa153fda2a7c811fb1da2cbb9885a23b27c5ba08bee364'   # pointer written at the 07 a0001 update
SOURCES = {6501: '2a302c76ff97dbcad5e4aeab0ff21f3cc66563833bb49d071cd2bd6b63aa6800',
           6504: 'a6221593a8941eb4149cd1e1d04cb729a8b3e9d1ea64e84856f6d44a42f66d9c',
           6505: '2e70de9b90d295f29e5ec9f37ce8b3b71a36482eac80fbb9ee5c771681e70845'}
S07 = 'cl829-mtr-womd-s20261007-'
DRY = '--dry' in sys.argv[1:]


def win(p):
    return str(p).replace('/', '\\')


def stdout(n):
    p = SSH / ('%04d_10.4.42.241/stdout.txt' % n)
    raw = p.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SOURCES[n], p
    return p, raw.decode('utf-8').splitlines()


def tagged(lines, tag):
    line, = [l for l in lines if l.startswith(tag + ' ')]
    return json.loads(line.split(' ', 1)[1])


raw_old = POINTER.read_bytes()
assert hashlib.sha256(raw_old).hexdigest() == OLD_SHA
old = json.loads(raw_old)
assert old['active_attempt'] == S07 + 'a0001' and old['active_training_pid'] == 3177161 and old['server_serial_pid'] == 322219

p01, l01 = stdout(6501)
probe = tagged(l01, 'CL829_S0708_PROBE')
assert probe['attempt'] == S07 + 'a0001' and probe['exit.json']['exit_code'] == 1
failure, = probe['run_failed']
assert failure['type'] == 'AcceleratorError' and 'launch timed out' in failure['message']
last = failure['last_complete_checkpoint']
row = probe['lineage_checkpoints'][-1]
assert row['epoch'] == last['epoch'] == 15 and row['checkpoint_sha256'] == last['checkpoint_sha256']
assert [r['epoch'] for r in probe['lineage_checkpoints']] == list(range(1, 16))
archived = {e['checkpoint']: e for e in probe['nas_archive_complete']}
assert row['checkpoint_path'] in archived
publications = sorted(int(c.rsplit('epoch=', 1)[1][:3]) for c in archived)
assert publications == list(range(1, 16)), publications

p04, l04 = stdout(6504)
files = {f['name']: base64.b64decode(f['base64']) for f in tagged(l04, 'CL829_S0708_FILES')}
receipt_sha = hashlib.sha256(files['TARGET_NAS_PARSE_RECEIPT.json']).hexdigest()
job = json.loads(files['TARGET_NAS_PARSE_RECEIPT.json'])[0]
assert job['seed'] == 20261007 and job['mode'] == 'resume' and job['scientific_binding_equal_to_parent'] is True
assert job['resume']['checkpoint'] == row['checkpoint_path'] and job['resume']['sha256'] == row['checkpoint_sha256']
restart_local = R / 's07_a0002/observed_6504/restart_s20261007_nas.json'
assert restart_local.read_bytes() == files['restart_s20261007_nas.json']

p05, l05 = stdout(6505)
submitted = tagged(l05, 'CL829_S0708_SUBMITTED')
readback = tagged(l05, 'CL829_CUDA_READBACK')
assert submitted['parse_receipt_sha256'] == receipt_sha == readback['serial_launch']['parse_receipt_sha256']
assert readback['launch']['run_identity'] == S07 + 'a0002' and readback['launch']['runner_pid'] == submitted['pid']
assert readback['first_step']['epoch'] == 16 and readback['first_step']['global_step'] == row['global_step']
assert readback['binding_config_sha256_equal'] is True and readback['config_sha256_equal'] is True
assert readback['serial_exit'] is None and readback['native_end'] is None
assert any(e.get('kind') == 'rng_restored' and e['at_completed_epoch'] == 15 for e in readback['recovery_events'])
assert any(e.get('kind') == 'parent_chain_verified' and e['chain_epochs'] == list(range(1, 16)) for e in readback['recovery_events'])

checkpoint = dict(row, kind='checkpoint_complete')
a = archived[row['checkpoint_path']]
checkpoint['nas_archive'] = {'attempts': a['attempts'], 'replica': a['checkpoint_replica'], 'source_bytes': a['source_bytes']}
checkpoint['source'] = 'a0001 RUN_LINEAGE last row and run_events nas_archive_complete read back in #6501; qualified by the a0002 parse receipt #6504'
fail = {'attempt': 'a0001', 'exit_code': probe['exit.json']['exit_code'], 'observed_utc': probe['exit.json']['observed_utc'],
        'type': failure['type'], 'restart_evidence': win(restart_local)}
record = R / 'LAUNCH_RECORD_20261208_S07_A0002.md'
others = [l.split(', ') for l in l05 if l.startswith('GPU-3eb3c46a') and l.split(', ')[1] != str(readback['launch']['pid'])]
new = dict(old)
new.update({
    'active_attempt': S07 + 'a0002',
    'active_training_pid': readback['launch']['pid'],
    'server_serial_pid': submitted['pid'],
    'server_package_root': '/home/thsxw/mtr_formal_241/evo_nas_s07_a0002',
    'server_work_root': '/home/thsxw/mtr_formal_241/f702',
    'status': 'seed07_running_after_first_cuda_recovery',
    'observed_utc': readback['observed_utc'],
    'verified_last_step': {k: readback['last_step'][k] for k in ('epoch', 'batch_idx', 'global_step')},
    'last_complete_checkpoint': checkpoint,
    'last_complete_epoch': row['epoch'],
    'nas_new_publisher_production_publications_observed': publications,
    'historical_attempts_preserved': ['a0001'],
    'failures_since_previous_pointer': [fail],
    'last_failure': {'exit_code': fail['exit_code'], 'observed_utc': fail['observed_utc']},
    'failure_type': 'CUDA launch timeout (AcceleratorError) in epoch 16 of a0001',
    'failure_readback': win(p01),
    'cuda_recovery_readback': win(p05),
    'cuda_recovery_record': win(record),
    'status_readback': win(p05),
    'status_script': win(NW / 'poll_s07_a0002.sh'),
    'status_disposition': win(record),
    'pointer_update_approval': win(R / 'USER_INSTRUCTION_20261208_194x_POINTER_S07_A0002.md'),
    'gpu1_co_tenant_observed': {'pids': [int(o[1]) for o in others], 'used_mib': [int(o[2]) for o in others],
                                'owner': 'not this run (account not read)', 'evidence': win(p05),
                                'action': 'recorded only; no signal'},
})
text = json.dumps(new, indent=2, sort_keys=True, ensure_ascii=False) + '\n'
if not DRY:
    with COPY.open('xb') as f:
        f.write(raw_old)
    POINTER.write_bytes(text.encode('utf-8'))
    assert POINTER.read_bytes() == text.encode('utf-8') and COPY.read_bytes() == raw_old
print('MODE', 'dry (nothing written)' if DRY else 'written')
print('copy', COPY.name, hashlib.sha256(raw_old).hexdigest())
print('pointer', hashlib.sha256(text.encode('utf-8')).hexdigest())
for k in sorted(new):
    if new[k] != old.get(k):
        print('changed', k, json.dumps(new[k], sort_keys=True, ensure_ascii=False)[:300])
