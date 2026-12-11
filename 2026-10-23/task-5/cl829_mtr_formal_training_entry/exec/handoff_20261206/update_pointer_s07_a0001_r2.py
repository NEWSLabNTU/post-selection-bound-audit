"""Update the live pointer exec/CURRENT_WOMD_241_NAS.json from 06 a0016 to 07 a0001 (2026-12-07 21:4x), approved by the
user in chat ("更新指针：指到 07 a0001（pid 3177161）"; night_watch_20261207/USER_INSTRUCTION_20261207_2138_POINTER_S07_PS.md).

Keeps a byte copy of the a0016 pointer in night_watch_20261207/CURRENT_WOMD_241_NAS.before_s07_a0001.json first.
Seed-06 values move into a block completed_seed_20261006; the top-level per-seed fields describe seed 07. Every new value
is read from observed outputs, digest-checked: #6329 (06 exit 0 + seed_complete, 07 started), #6331 (07 training,
last step), #6337 (ps: 07 child command line and its parent, the driver).
usage: python -B update_pointer_s07_a0001_r2.py [--dry]   (r2: r1 crashed in --dry on one-word lines of #6337; nothing written)
     --dry: compute and print the changes, write nothing.
"""
import hashlib, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())
NW = HERE / 'night_watch_20261207'
POINTER = HERE.parent / 'CURRENT_WOMD_241_NAS.json'
COPY = NW / 'CURRENT_WOMD_241_NAS.before_s07_a0001.json'
SSH = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log'
OLD_SHA = '1d587f3a510b7d5449d607844d9aa00de9b304b024462137cb11e8e82f247a6c'   # pointer written at the a0016 update
SOURCES = {6329: 'ae7c06cdac741f1324dbffe37a50b1a39d5238b20448b44efd044ad0638848a1',
           6331: '8447f4f1467aef23d1660f83f7982814a151b5cadb84fd327f6f879088630dcc',
           6337: 'd7ced8b231cb9114f25f7808fa562b19192470cb4d7259782d5b15bd2f8a3e68'}
S06, S07 = 'cl829-mtr-womd-s20261006-', 'cl829-mtr-womd-s20261007-'
CONFIG07 = '770006333a04da818b4295f2f19f430bf315a23ac0db674361bb4a3e1a80147d'
DRY = '--dry' in sys.argv[1:]


def win(p):
    return str(p).replace('/', '\\')


def stdout(n):
    p = SSH / ('%04d_10.4.42.241/stdout.txt' % n)
    raw = p.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SOURCES[n], p
    return p, raw.decode('utf-8').splitlines()


def poll(n):
    p, lines = stdout(n)
    line, = [l for l in lines if l.startswith('CL829_POLL ')]
    return p, json.loads(line.split(' ', 1)[1])


raw_old = POINTER.read_bytes()
assert hashlib.sha256(raw_old).hexdigest() == OLD_SHA
old = json.loads(raw_old)
assert old['active_attempt'] == S06 + 'a0016' and old['active_training_pid'] == 323250 and old['server_serial_pid'] == 322219

p29, end = poll(6329)
p31, now = poll(6331)
for x in (end, now):
    assert x['attempt'] == S07 + 'a0001' and x['seed'] == 20261007 and x['work'] == '/home/thsxw/mtr_formal_241/fr16'
    assert x['prev_seed_exit']['exit_code'] == 0 and x['prev_seed_complete'] is True
    assert x['driver_last_line'] == 'CL829_NAS_SEED_STARTED 20261007 3177161' and x['serial_exit'] is None
    assert x['child_alive'] is True and x['child_exit'] is None and x['next_seed_launched'] is False
assert end['prev_seed_exit'] == now['prev_seed_exit']
child = int(now['driver_last_line'].split()[-1])
assert child == 3177161
assert now['last_step']['epoch'] == 1 and now['last_step']['global_step'] >= 1

p37, ps = stdout(6337)
rows = [l.split() for l in ps if l.startswith('thsxw ')]
mine = {int(r[1]): r for r in rows}
assert int(mine[child][2]) == old['server_serial_pid'], mine[child]
cmd = ' '.join(mine[child])
assert '/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/entry_evo/train_entry.py --mode train' in cmd
assert '--config /home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16/MTR_WOMD_S20261007_NAS.json --config-sha256 ' + CONFIG07 in cmd
other = [l for l in ps if len(l.split()) >= 2 and l.split()[1] == '3178547' and not l.startswith('thsxw ')]
assert other, 'co-tenant row absent'

moved = ('last_complete_checkpoint', 'last_complete_epoch', 'nas_new_publisher_production_publications_observed',
         'historical_attempts_preserved', 'failures_since_previous_pointer', 'last_failure', 'failure_type',
         'failure_readback', 'cuda_recovery_readback', 'cuda_recovery_record', 'verified_last_step', 'status',
         'status_readback', 'status_disposition', 'status_script', 'observed_utc', 'pointer_update_approval')
done06 = {k: old[k] for k in moved}
done06.update({
    'final_attempt': S06 + 'a0016', 'final_training_pid': old['active_training_pid'],
    'child_exit': end['prev_seed_exit'], 'seed_complete_written': True, 'evidence': win(p29),
    'chain_replay_before_end': win(HERE / 'recovery16/CHECK_COMPLETE_CHAIN_A0016_20261207.md'),
    'note': ('last_complete_checkpoint above is the epoch-35 resume origin of a0016 as held by the previous pointer. a0016 '
             'published epochs 36-40; the driver wrote seed_complete only after its complete_chain check (epochs 1..40, '
             'NAS replicas and readback receipts) passed. The epoch-40 lineage row itself was not read into this pointer.'),
})
new = dict(old)
new.update({
    'active_attempt': S07 + 'a0001',
    'active_seed': 20261007,
    'active_training_pid': child,
    'completed_seeds': [20261006],
    'completed_seed_20261006': done06,
    'future_seeds_serial': [20261008],
    'status': 'seed06_complete_seed07_first_attempt_training',
    'observed_utc': now['observed_utc'],
    'verified_last_step': now['last_step'],
    'last_complete_checkpoint': None,
    'last_complete_epoch': 0,
    'nas_new_publisher_production_publications_observed': [],
    'historical_attempts_preserved': [],
    'failures_since_previous_pointer': [],
    'last_failure': None,
    'failure_type': None,
    'failure_readback': None,
    'cuda_recovery_readback': None,
    'cuda_recovery_record': None,
    'status_readback': win(p31),
    'status_script': win(NW / 'poll_s07_a0001.sh'),
    'status_disposition': win(NW / 'NOTE_20261207_2115_06_DONE_07_STARTED.md'),
    'pointer_update_approval': win(NW / 'USER_INSTRUCTION_20261207_2138_POINTER_S07_PS.md'),
    'seed07_recovery_path': win(HERE / 's0708_recovery/RUNBOOK_S0708_20261207.md'),
    'gpu1_co_tenant_observed': {'pid': 3178547, 'owner': 'another account (not thsxw)', 'evidence': win(p37),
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
