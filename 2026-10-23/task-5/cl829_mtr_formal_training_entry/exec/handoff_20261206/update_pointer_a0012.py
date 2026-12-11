"""Update the live pointer exec/CURRENT_WOMD_241_NAS.json from a0011 to a0012 (user approval 12-07 00:1x: "Yes, update it").

Keeps a byte copy of the a0011 pointer in recovery12/CURRENT_WOMD_241_NAS.before_a0012.json first. Every new value is
read from an observed file: the #6181 receipt and restart evidence, the #6184 readback and serial_launch, and the
#6179 readback (RUN_LINEAGE last row for epoch 27, nas_archive_complete lines for epochs 26 and 27).
status_handoff_rules is left as it is.
usage: python -B update_pointer_a0012.py
"""
import hashlib, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())
R = HERE / 'recovery12'
POINTER = HERE.parent / 'CURRENT_WOMD_241_NAS.json'
COPY = R / 'CURRENT_WOMD_241_NAS.before_a0012.json'
SSH = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log'


def win(p):
    return str(p).replace('/', '\\')


raw_old = POINTER.read_bytes()
old = json.loads(raw_old)
assert old['active_attempt'] == 'cl829-mtr-womd-s20261006-a0011' and old['active_training_pid'] == 1333141
with COPY.open('xb') as f:
    f.write(raw_old)

receipt = json.loads((R / 'observed/6181/TARGET_NAS_PARSE_RECEIPT.json').read_bytes())
resume = receipt[0]['resume']
restart = json.loads((R / 'observed/6181/restart_s20261006_nas.json').read_bytes())
serial_launch = json.loads((R / 'observed/6184/serial_launch.json').read_bytes())
line, = [l for l in (SSH / '6184_10.4.42.241/stdout.txt').read_text(encoding='utf-8').splitlines() if l.startswith('CL829_CUDA_READBACK ')]
readback = json.loads(line.split(' ', 1)[1])
probe = (SSH / '6179_10.4.42.241/stdout.txt').read_text(encoding='utf-8').splitlines()
# The probe prints the archive lines twice (grep section and run_events tail); keep one per checkpoint.
events = {}
for l in probe:
    if l.startswith('{') and '"kind":"nas_archive_complete"' in l:
        e = json.loads(l)
        assert events.setdefault(e['checkpoint'], e) == e
archived = sorted(int(c.rsplit('epoch=', 1)[1][:3]) for c in events)
assert archived == [26, 27], archived
archive27 = events[resume['checkpoint']]
rows = [json.loads(l) for l in probe if l.startswith('{') and '"kind":"checkpoint_complete"' in l and '"epoch":27,' in l]
row, = rows
assert row['checkpoint_path'] == resume['checkpoint'] and row['checkpoint_sha256'] == resume['sha256']
assert row['epoch'] == resume['epoch'] == 27 and row['global_step'] == resume['global_step'] == 51327
assert row['resume_origin']['branch_id'] == old['last_complete_checkpoint']['branch_id']

new = dict(old)
checkpoint = dict(row)
checkpoint['nas_archive'] = {'attempts': archive27['attempts'], 'replica': archive27['checkpoint_replica'], 'source_bytes': archive27['source_bytes']}
checkpoint['source'] = 'a0011 RUN_LINEAGE last row and run_events nas_archive_complete read back in #6179; qualified by the a0012 parse receipt #6181'
new.update({
    'active_attempt': 'cl829-mtr-womd-s20261006-a0012',
    'active_training_pid': readback['launch']['pid'],
    'server_serial_pid': serial_launch['pid'],
    'server_package_root': '/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery12',
    'server_work_root': '/home/thsxw/mtr_formal_241/fr12',
    'status': 'running_after_fifth_cuda_recovery',
    'observed_utc': readback['observed_utc'],
    'cuda_recovery_readback': win(R / 'READBACK12_2.txt'),
    'cuda_recovery_record': win(R / 'LAUNCH_RECORD_20261207_0009_A0012.md'),
    'eta_stale_reason': 'Previous ETA preceded the fifth CUDA timeout. Recompute from complete resumed production epochs; no new benchmark.',
    'failure_readback': win(SSH / '6179_10.4.42.241/stdout.txt'),
    'historical_attempts_preserved': old['historical_attempts_preserved'] + ['a0011'],
    'last_complete_checkpoint': checkpoint,
    'last_complete_epoch': resume['epoch'],
    'last_failure': {'exit_code': restart['evidence']['failed_exit']['exit_code'], 'observed_utc': restart['evidence']['failed_exit']['observed_utc']},
    'nas_new_publisher_production_publications_observed': old['nas_new_publisher_production_publications_observed'] + archived,
    'status_disposition': win(R / 'LAUNCH_RECORD_20261207_0009_A0012.md'),
    'status_readback': win(R / 'READBACK12_2.txt'),
    'status_script': win(R / 'read_current.sh'),
    'verified_last_step': readback['last_step'],
})
assert readback['launch']['pid'] == 1438838 and serial_launch['pid'] == 1438817
text = json.dumps(new, indent=2, sort_keys=True, ensure_ascii=False) + '\n'
POINTER.write_bytes(text.encode('utf-8'))
print('copy', COPY.name, hashlib.sha256(raw_old).hexdigest())
print('pointer', hashlib.sha256(text.encode()).hexdigest())
for k in sorted(new):
    if new[k] != old.get(k):
        print('changed', k, json.dumps(new[k], sort_keys=True, ensure_ascii=False)[:300])
