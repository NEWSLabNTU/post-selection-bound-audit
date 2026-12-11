"""Update the live pointer exec/CURRENT_WOMD_241_NAS.json from a0012 to a0013 after a night-watch resume
(resume asked by the user 12-07 01:45: "如果06停下来了你就赶快让它续泡"). Run only after the user approves this update, as
for a0011 and a0012 ("Yes, update it" each time); the night instruction does not itself approve it.

Keeps a byte copy of the a0012 pointer in recovery13/CURRENT_WOMD_241_NAS.before_a0013.json first. Every new value is
read from an observed file: the stage call's receipt and restart evidence, the launch call's readback and
serial_launch, and the failure probe (RUN_LINEAGE last row, nas_archive_complete lines). Copy of
update_pointer_a0012.py, one attempt later.
usage: python -B update_pointer_a0013.py STAGE_N LAUNCH_N READBACK_TXT_NAME LAUNCH_RECORD_NAME
"""
import hashlib, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())
R = HERE / 'recovery13'
POINTER = HERE.parent / 'CURRENT_WOMD_241_NAS.json'
COPY = R / 'CURRENT_WOMD_241_NAS.before_a0013.json'
SSH = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log'
STAGE_N, LAUNCH_N, READBACK_TXT, RECORD = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
assert STAGE_N.isdecimal() and LAUNCH_N.isdecimal()


def win(p):
    return str(p).replace('/', '\\')


facts = json.loads((R / 'FACTS13_USED.json').read_bytes())
E, S = facts['completed_epochs'], facts['global_step']
raw_old = POINTER.read_bytes()
old = json.loads(raw_old)
assert old['active_attempt'] == 'cl829-mtr-womd-s20261006-a0012' and old['active_training_pid'] == 1438838
with COPY.open('xb') as f:
    f.write(raw_old)

receipt = json.loads((R / ('observed/%s/TARGET_NAS_PARSE_RECEIPT.json' % STAGE_N)).read_bytes())
resume = receipt[0]['resume']
restart = json.loads((R / ('observed/%s/restart_s20261006_nas.json' % STAGE_N)).read_bytes())
serial_launch = json.loads((R / ('observed/%s/serial_launch.json' % LAUNCH_N)).read_bytes())
line, = [l for l in (SSH / ('%s_10.4.42.241/stdout.txt' % LAUNCH_N)).read_text(encoding='utf-8').splitlines() if l.startswith('CL829_CUDA_READBACK ')]
readback = json.loads(line.split(' ', 1)[1])
probe_path = SSH / ('%04d_10.4.42.241/stdout.txt' % facts['probe_call'])
assert hashlib.sha256(probe_path.read_bytes()).hexdigest() == facts['probe_stdout_sha256']
probe = probe_path.read_text(encoding='utf-8').splitlines()
# The probe prints the archive lines twice (grep section and run_events tail); keep one per checkpoint.
events = {}
for l in probe:
    if l.startswith('{') and '"kind":"nas_archive_complete"' in l:
        e = json.loads(l)
        assert events.setdefault(e['checkpoint'], e) == e
archived = sorted(int(c.rsplit('epoch=', 1)[1][:3]) for c in events)
assert archived == facts['nas_archive_epochs'] and archived[-1] == E, (archived, facts['nas_archive_epochs'])
archiveE = events[resume['checkpoint']]
rows = [json.loads(l) for l in probe if l.startswith('{') and '"kind":"checkpoint_complete"' in l and ('"epoch":%d,' % E) in l
        and ('"root_id":"cl829-mtr-womd-s20261006-a0012"') in l and ('"checkpoint_sha256":"%s"' % facts['checkpoint_sha256']) in l]
row, = rows
assert row['checkpoint_path'] == resume['checkpoint'] == facts['checkpoint_path'] and row['checkpoint_sha256'] == resume['sha256']
assert row['epoch'] == resume['epoch'] == E and row['global_step'] == resume['global_step'] == S
assert row['resume_origin']['branch_id'] == old['last_complete_checkpoint']['branch_id']

new = dict(old)
checkpoint = dict(row)
checkpoint['nas_archive'] = {'attempts': archiveE['attempts'], 'replica': archiveE['checkpoint_replica'], 'source_bytes': archiveE['source_bytes']}
checkpoint['source'] = 'a0012 RUN_LINEAGE last row and run_events nas_archive_complete read back in #%d; qualified by the a0013 parse receipt #%s' % (facts['probe_call'], STAGE_N)
new.update({
    'active_attempt': 'cl829-mtr-womd-s20261006-a0013',
    'active_training_pid': readback['launch']['pid'],
    'server_serial_pid': serial_launch['pid'],
    'server_package_root': '/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery13',
    'server_work_root': '/home/thsxw/mtr_formal_241/fr13',
    'status': 'running_after_sixth_cuda_recovery',
    'observed_utc': readback['observed_utc'],
    'cuda_recovery_readback': win(R / READBACK_TXT),
    'cuda_recovery_record': win(R / RECORD),
    'eta_stale_reason': 'Previous ETA preceded the sixth CUDA timeout. Recompute from complete resumed production epochs; no new benchmark.',
    'failure_readback': win(probe_path),
    'historical_attempts_preserved': old['historical_attempts_preserved'] + ['a0012'],
    'last_complete_checkpoint': checkpoint,
    'last_complete_epoch': resume['epoch'],
    'last_failure': {'exit_code': restart['evidence']['failed_exit']['exit_code'], 'observed_utc': restart['evidence']['failed_exit']['observed_utc']},
    'nas_new_publisher_production_publications_observed': old['nas_new_publisher_production_publications_observed'] + archived,
    'status_disposition': win(R / RECORD),
    'status_readback': win(R / READBACK_TXT),
    'status_script': win(R / 'read_current.sh'),
    'verified_last_step': readback['last_step'],
})
assert readback['serial_launch']['pid'] == serial_launch['pid']
text = json.dumps(new, indent=2, sort_keys=True, ensure_ascii=False) + '\n'
POINTER.write_bytes(text.encode('utf-8'))
print('copy', COPY.name, hashlib.sha256(raw_old).hexdigest())
print('pointer', hashlib.sha256(text.encode()).hexdigest())
for k in sorted(new):
    if new[k] != old.get(k):
        print('changed', k, json.dumps(new[k], sort_keys=True, ensure_ascii=False)[:300])
