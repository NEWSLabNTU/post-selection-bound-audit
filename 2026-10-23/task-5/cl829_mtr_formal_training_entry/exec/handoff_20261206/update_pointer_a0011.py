"""Update the live pointer exec/CURRENT_WOMD_241_NAS.json from a0010 to a0011 (user approval 12-06 21:4x: "Yes, update it").

Keeps a byte copy of the a0010 pointer in recovery11/CURRENT_WOMD_241_NAS.before_a0011.json first. Every new value is
read from an observed file: the #6151 receipt, the #6153 readback/returned files, the a0011 restart evidence (failed
exit) and the #6150 run_events (archive completions 22..25). Fields with no observed source for epoch 25
(prev_same_branch, publication allocated bytes, sha_readback) are left out of last_complete_checkpoint instead of guessed.
usage: python -B update_pointer_a0011.py
"""
import hashlib, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())
R = HERE / 'recovery11'
POINTER = HERE.parent / 'CURRENT_WOMD_241_NAS.json'
COPY = R / 'CURRENT_WOMD_241_NAS.before_a0011.json'
SSH = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log'


def win(p):
    return str(p).replace('/', '\\')


raw_old = POINTER.read_bytes()
old = json.loads(raw_old)
assert old['active_attempt'] == 'cl829-mtr-womd-s20261006-a0010' and old['active_training_pid'] == 1693936
with COPY.open('xb') as f:
    f.write(raw_old)

receipt = json.loads((R / 'observed/6151/TARGET_NAS_PARSE_RECEIPT.json').read_bytes())
resume = receipt[0]['resume']
restart = json.loads((R / 'observed/6151/restart_s20261006_nas.json').read_bytes())
old_receipt = json.loads((HERE / 'recovery10/observed/6117/TARGET_NAS_PARSE_RECEIPT.json').read_bytes())
parent_resume = old_receipt[0]['resume']
serial_launch = json.loads((R / 'observed/6153/serial_launch.json').read_bytes())
line, = [l for l in (SSH / '6153_10.4.42.241/stdout.txt').read_text(encoding='utf-8').splitlines() if l.startswith('CL829_CUDA_READBACK ')]
readback = json.loads(line.split(' ', 1)[1])
events = [json.loads(l) for l in (SSH / '6150_10.4.42.241/stdout.txt').read_text(encoding='utf-8').splitlines()
          if l.startswith('{') and '"kind":"nas_archive_complete"' in l]
archived = sorted(int(e['checkpoint'].rsplit('epoch=', 1)[1][:3]) for e in events)
assert archived == [22, 23, 24, 25], archived
archive25, = [e for e in events if 'epoch=025-' in e['checkpoint']]
assert archive25['checkpoint'] == resume['checkpoint']

new = dict(old)
new.update({
    'active_attempt': 'cl829-mtr-womd-s20261006-a0011',
    'active_training_pid': readback['launch']['pid'],
    'server_serial_pid': serial_launch['pid'],
    'server_package_root': '/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery11',
    'server_work_root': '/home/thsxw/mtr_formal_241/fr11',
    'status': 'running_after_fourth_cuda_recovery',
    'observed_utc': readback['observed_utc'],
    'cuda_recovery_readback': win(R / 'READBACK11_1.txt'),
    'cuda_recovery_record': win(R / 'LAUNCH_RECORD_20261206_2133_A0011.md'),
    'eta_stale_reason': 'Previous ETA preceded the fourth CUDA timeout. Recompute from complete resumed production epochs; no new benchmark.',
    'failure_readback': win(T5 / 'cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/records/EVENT_20261206_2103_A0010_EXIT.md'),
    'historical_attempts_preserved': old['historical_attempts_preserved'] + ['a0010'],
    'last_complete_checkpoint': {
        'branch_id': 'b' + resume['run_id'][:16],
        'checkpoint_path': resume['checkpoint'],
        'checkpoint_sha256': resume['sha256'],
        'epoch': resume['epoch'],
        'global_step': resume['global_step'],
        'kind': 'checkpoint_complete',
        'nas_archive': {'attempts': archive25['attempts'], 'replica': archive25['checkpoint_replica'], 'source_bytes': archive25['source_bytes']},
        'resume_origin': {'branch_id': 'b' + parent_resume['run_id'][:16], 'checkpoint_sha256': parent_resume['sha256'],
                          'epoch': parent_resume['epoch'], 'root_id': parent_resume['root_id'], 'run_id': parent_resume['run_id']},
        'root_id': resume['root_id'],
        'run_id': resume['run_id'],
        'source': 'a0011 parse receipt #6151 (lineage row qualified by the existing flow) and a0010 run_events #6150; prev_same_branch and publication readback not copied here'},
    'last_complete_epoch': resume['epoch'],
    'last_failure': {'exit_code': restart['evidence']['failed_exit']['exit_code'], 'observed_utc': restart['evidence']['failed_exit']['observed_utc']},
    'nas_new_publisher_production_publications_observed': old['nas_new_publisher_production_publications_observed'] + archived,
    'status_disposition': win(R / 'LAUNCH_RECORD_20261206_2133_A0011.md'),
    'status_handoff_rules': old['status_disposition'],
    'status_readback': win(R / 'READBACK11_1.txt'),
    'status_script': win(R / 'read_current.sh'),
    'verified_last_step': readback['last_step'],
})
assert new['last_complete_checkpoint']['branch_id'] in resume['checkpoint']
assert new['last_complete_checkpoint']['resume_origin']['branch_id'] == old['last_complete_checkpoint']['branch_id']
text = json.dumps(new, indent=2, sort_keys=True, ensure_ascii=False) + '\n'
POINTER.write_bytes(text.encode('utf-8'))
print('copy', COPY.name, hashlib.sha256(raw_old).hexdigest())
print('pointer', hashlib.sha256(text.encode()).hexdigest())
for k in sorted(new):
    if new[k] != old.get(k):
        print('changed', k)
