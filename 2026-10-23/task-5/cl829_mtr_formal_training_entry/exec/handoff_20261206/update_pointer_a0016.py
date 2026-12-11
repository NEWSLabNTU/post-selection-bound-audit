"""Update the live pointer exec/CURRENT_WOMD_241_NAS.json from a0012 to a0016 (2026-12-07 afternoon), approved by the
user in chat ("更新指针"; recovery16/USER_INSTRUCTION_20261207_1357_POINTER_A0016.md). update_pointer_a0013.py was
never run, so this one update covers a0012 -> a0013 (CUDA launch timeout), a0013 -> a0014 (CUDA launch timeout),
a0014 and a0015 (zero-step out of memory) -> a0016.

Keeps a byte copy of the a0012 pointer in recovery16/CURRENT_WOMD_241_NAS.before_a0016.json first. Every new value is
read from an observed file: probes #6213 (a0012 end) and #6233 (a0013 end) for NAS publications and the epoch-30 and
epoch-35 checkpoint rows; the restart evidence of the four stage calls for each failure; the a0016 parse receipt; the
launch call's readback and serial_launch. Derived from update_pointer_a0013.py.
usage: python -B update_pointer_a0016.py STAGE_N LAUNCH_N READBACK_TXT_NAME LAUNCH_RECORD_NAME [--dry]
  --dry: compute and print the changes, write nothing.
"""
import hashlib, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())
R = HERE / 'recovery16'
NW = HERE / 'night_watch_20261207'
POINTER = HERE.parent / 'CURRENT_WOMD_241_NAS.json'
COPY = R / 'CURRENT_WOMD_241_NAS.before_a0016.json'
SSH = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log'
OLD_SHA = 'd7fd28dd40fc046f4183152fb7544dab3b22050dcc67146f1cf3626a5acf45e2'   # pointer written at the a0012 update
ID = 'cl829-mtr-womd-s20261006-'
args = sys.argv[1:]
DRY = '--dry' in args
if DRY:
    args.remove('--dry')
STAGE_N, LAUNCH_N, READBACK_TXT, RECORD = args
assert STAGE_N.isdecimal() and LAUNCH_N.isdecimal()
assert (R / READBACK_TXT).is_file() and (R / RECORD).is_file()


def win(p):
    return str(p).replace('/', '\\')


def probe(facts):
    p = SSH / ('%04d_10.4.42.241/stdout.txt' % facts['probe_call'])
    raw = p.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == facts['probe_stdout_sha256'], p
    return p, raw.decode('utf-8').splitlines()


def archive_events(lines):
    # The probes print the archive lines more than once (grep section and run_events tail); keep one per checkpoint.
    events = {}
    for l in lines:
        if l.startswith('{') and '"kind":"nas_archive_complete"' in l:
            e = json.loads(l)
            assert events.setdefault(e['checkpoint'], e) == e
    return events


def epoch_of(c):
    return int(c.rsplit('epoch=', 1)[1][:3])


def checkpoint_row(lines, facts):
    rows = [json.loads(l) for l in lines if l.startswith('{') and '"kind":"checkpoint_complete"' in l]
    rows = [r for r in rows if r.get('root_id') == facts['root_id'] and r.get('epoch') == facts['completed_epochs']
            and r.get('checkpoint_sha256') == facts['checkpoint_sha256']]
    row, = rows
    assert row['checkpoint_path'] == facts['checkpoint_path'] and row['global_step'] == facts['global_step']
    return row


raw_old = POINTER.read_bytes()
assert hashlib.sha256(raw_old).hexdigest() == OLD_SHA
old = json.loads(raw_old)
assert old['active_attempt'] == ID + 'a0012' and old['active_training_pid'] == 1438838
assert old['nas_new_publisher_production_publications_observed'][-1] == 27

f12 = json.loads((NW / 'FACTS13_6213.json').read_bytes())   # a0012 end, read from probe #6213
f13 = json.loads((NW / 'FACTS14_6233.json').read_bytes())   # a0013 end, read from probe #6233
f15 = json.loads((R / 'FACTS16_USED.json').read_bytes())    # a0015 end, read from probe #6246
assert f12['root_id'] == ID + 'a0012' and f13['root_id'] == ID + 'a0013' and f15['root_id'] == ID + 'a0015'
p12, l12 = probe(f12)
p13, l13 = probe(f13)
p15, _ = probe(f15)
ev12, ev13 = archive_events(l12), archive_events(l13)
arch12 = sorted(epoch_of(c) for c in ev12)
arch13 = sorted(epoch_of(c) for c in ev13)
assert arch12 == f12['nas_archive_epochs'] == [28, 29, 30], arch12
assert arch13 == f13['nas_archive_epochs'] == [31, 32, 33, 34, 35], arch13

# Lineage: a0011 epoch 27 (old pointer) -> a0012 epoch 30 -> a0013 epoch 35.
row12 = checkpoint_row(l12, f12)
assert row12['resume_origin']['branch_id'] == old['last_complete_checkpoint']['branch_id']
assert row12['resume_origin']['checkpoint_sha256'] == old['last_complete_checkpoint']['checkpoint_sha256']
row13 = checkpoint_row(l13, f13)
assert row13['resume_origin']['root_id'] == f12['root_id']
assert row13['resume_origin']['checkpoint_sha256'] == row12['checkpoint_sha256']
assert f15['checkpoint_sha256'] == row13['checkpoint_sha256'] and f15['new_training_steps'] == 0

receipt_raw = (R / ('observed/%s/TARGET_NAS_PARSE_RECEIPT.json' % STAGE_N)).read_bytes()
assert (R / ('observed/%s/TARGET_NAS_PARSE_RECEIPT.json' % LAUNCH_N)).read_bytes() == receipt_raw
resume = json.loads(receipt_raw)[0]['resume']
assert resume['checkpoint'] == row13['checkpoint_path'] and resume['sha256'] == row13['checkpoint_sha256']
assert resume['epoch'] == row13['epoch'] and resume['global_step'] == row13['global_step']
assert resume['root_id'] == row13['root_id'] and resume['run_id'] == row13['run_id']

fails = []
for att, folder, n in (('a0012', 'recovery13', '6214'), ('a0013', 'recovery14', '6235'),
                       ('a0014', 'recovery15', '6241'), ('a0015', 'recovery16', STAGE_N)):
    path = HERE / folder / 'observed' / n / 'restart_s20261006_nas.json'
    ev = json.loads(path.read_bytes())['evidence']
    assert ev['failed_attempt'] == ID + att
    fails.append({'attempt': att, 'exit_code': ev['failed_exit']['exit_code'],
                  'observed_utc': ev['failed_exit']['observed_utc'], 'type': ev['failure']['type'],
                  'restart_evidence': win(path)})
assert [f['type'] for f in fails] == ['AcceleratorError', 'AcceleratorError', 'OutOfMemoryError', 'OutOfMemoryError']

serial_launch = json.loads((R / ('observed/%s/serial_launch.json' % LAUNCH_N)).read_bytes())
line, = [l for l in (SSH / ('%04d_10.4.42.241/stdout.txt' % int(LAUNCH_N))).read_text(encoding='utf-8').splitlines()
         if l.startswith('CL829_CUDA_READBACK ')]
readback = json.loads(line.split(' ', 1)[1])
assert readback['serial_launch']['pid'] == serial_launch['pid']
assert readback['launch']['config_sha256'] == hashlib.sha256(
    (R / ('observed/%s/MTR_WOMD_S20261006_NAS.json' % STAGE_N)).read_bytes()).hexdigest()
assert readback['first_step']['epoch'] == resume['epoch'] + 1 and readback['first_step']['global_step'] == resume['global_step']
assert readback['serial_exit'] is None and readback['native_end'] is None
assert readback['all_entry_code_unchanged'] is True and readback['config_and_canonical_binding_equal'] is True

new = dict(old)
checkpoint = dict(row13)
a = ev13[resume['checkpoint']]
checkpoint['nas_archive'] = {'attempts': a['attempts'], 'replica': a['checkpoint_replica'], 'source_bytes': a['source_bytes']}
checkpoint['source'] = ('a0013 RUN_LINEAGE last row and run_events nas_archive_complete read back in #%d; qualified by the '
                        'a0016 parse receipt #%s' % (f13['probe_call'], STAGE_N))
new.update({
    'active_attempt': ID + 'a0016',
    'active_training_pid': readback['launch']['pid'],
    'server_serial_pid': serial_launch['pid'],
    'server_package_root': '/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16',
    'server_work_root': '/home/thsxw/mtr_formal_241/fr16',
    'status': 'running_after_seventh_cuda_recovery_and_two_oom_starts',
    'observed_utc': readback['observed_utc'],
    'cuda_recovery_readback': win(R / READBACK_TXT),
    'cuda_recovery_record': win(R / RECORD),
    'eta_stale_reason': ('Previous ETA preceded the sixth and seventh CUDA timeouts (a0012, a0013) and two zero-step '
                         'out-of-memory starts (a0014, a0015). Recompute from complete resumed production epochs; no new benchmark.'),
    'failure_readback': win(p15),
    'failure_type': ('CUDA out of memory at the first batch (a0014, a0015: another process took GPU1 memory after '
                     'admission); the earlier ends of this seed were CUDA launch timeouts'),
    'failures_since_previous_pointer': fails,
    'gpu_fallback_limit': win(HERE / 'recovery15/NOTE_20261207_1319_GPU0_BLOCKED_BY_BINDING.md'),
    'historical_attempts_preserved': old['historical_attempts_preserved'] + ['a0012', 'a0013', 'a0014', 'a0015'],
    'last_complete_checkpoint': checkpoint,
    'last_complete_epoch': resume['epoch'],
    'last_failure': {'exit_code': fails[-1]['exit_code'], 'observed_utc': fails[-1]['observed_utc']},
    'nas_new_publisher_production_publications_observed': old['nas_new_publisher_production_publications_observed'] + arch12 + arch13,
    'pointer_update_approval': win(R / 'USER_INSTRUCTION_20261207_1357_POINTER_A0016.md'),
    'status_disposition': win(R / RECORD),
    'status_readback': win(R / READBACK_TXT),
    'status_script': win(R / 'read_current.sh'),
    'verified_last_step': readback['last_step'],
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
