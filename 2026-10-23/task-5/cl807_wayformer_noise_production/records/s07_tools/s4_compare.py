"""S4 comparison and the integrated S1/S6 cases on real seed-07 rehearsal records (dispatch 46d78c38 s3).

Reads ROOT (the S4 test root) after the job: the nine merged rehearsal receipts in ROOT/records, the nine single-process
receipts in ROOT/single/records, the shard completion records and ROOT/cpu_windows. Writes only below ROOT/tmp/s4_cases.
Checks:
  S4    the nine receipt files are byte-identical, each with status pass and scope rehearsal;
  S4-   one window left out of one shard (a copy of cpu_windows without shard 1's first record) is refused by the merge's
        coverage check; and a one-byte change to a receipt copy is reported as different (self-test of this comparison);
  SHARD the completion records of shards 0 and 1 of 2 cover 3 and 2 windows, all computed;
  S6    the restart run (cpu-shard 0 1 after the merge, with a planted temporary file) resumed 5, computed 0, and the
        planted file is gone; a truncated copy of a real record is refused (no final newline; half the bytes).
usage: python -B s4_compare.py ROOT
"""
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import sys

root = Path(sys.argv[1])
bundle = root / 'bundle'
sys.path[:0] = [str(bundle / 'cl807_wayformer_noise_production/code'), str(bundle / 'cl471_wayformer_training/cl787_stage_a')]
import cl807_shard_records as R  # noqa: E402

GATES = ('P', 'T', 'U', 'K', 'PREFIX', 'PSEUDO', 'CONSTRUCTED_LOCAL', 'ZERO_RS', 'RECON')
PLANTED = '.rehearsal_77b17ca113db3d88de17f98db50e47f61a7cc1d744c49d4a200c34bb6313ef16.json.4242.tmp'
results = []


def report(name, ok, detail):
    results.append(ok)
    print('S4_CASE', name, 'OK' if ok else 'UNEXPECTED', json.dumps(detail, sort_keys=True), flush=True)


def refused(fn, kind, fragment):
    try:
        fn()
    except kind as error:
        return fragment in str(error), f'{type(error).__name__}: {str(error)[:160]}'
    except Exception as error:  # noqa: BLE001
        return False, f'wrong exception {type(error).__name__}: {error}'
    return False, 'accepted'


wave = json.loads((root / 'WAVE.json').read_bytes())
steps = list(wave['windows'])

# S4: byte identity of the nine receipts
for gate in GATES:
    a = (root / 'records' / f'rehearsal_{gate}.json').read_bytes()
    b = (root / 'single/records' / f'rehearsal_{gate}.json').read_bytes()
    da, db = json.loads(a), json.loads(b)
    report(f'S4_receipt_{gate}', a == b and da['status'] == 'pass' and da['scope'] == 'rehearsal',
           dict(sharded_sha256=sha256(a).hexdigest(), single_sha256=sha256(b).hexdigest(), bytes=[len(a), len(b)],
                status=[da['status'], db['status']], scope=[da['scope'], db['scope']]))
# self-test of the comparison: one byte changed in a copy
a = (root / 'records/rehearsal_P.json').read_bytes()
mutated = a[:-2] + bytes([a[-2] ^ 1]) + a[-1:]
report('S4_selftest_one_byte_changed', mutated != a, dict(note='a one-byte change is seen as different'))

# shard completion records
for k, n in ((0, 3), (1, 2)):
    done = json.loads((root / f'cpu_shards/DONE_rehearsal_k{k}_of_2.json').read_bytes())
    report(f'SHARD_done_k{k}_of_2', done['windows']['rehearsal'] == dict(computed=n, resumed=0, windows=n),
           dict(windows=done['windows'], samples=done['samples'], maximum_ratio=done['maximum_ratio']))
measured = root / 'records/cpu_training_measured.json'
report('MERGE_cpu_training_measured_written', measured.is_file(),
       json.loads(measured.read_bytes()) if measured.is_file() else dict(present=False))

# S6 integrated: restart after completion
done = json.loads((root / 'cpu_shards/DONE_rehearsal_k0_of_1.json').read_bytes())
report('S6_restart_resumed_all', done['windows']['rehearsal'] == dict(computed=0, resumed=5, windows=5)
       and not (root / 'cpu_windows' / PLANTED).exists(),
       dict(windows=done['windows'], planted_temporary_present=(root / 'cpu_windows' / PLANTED).exists()))
identity = done['identity']

cases = root / 'tmp/s4_cases'
cases.mkdir(parents=True)
# S4 must fail: shard 1's first window (position 1) left out
left = cases / 'left_out'
left.mkdir()
skipped = R.record_name('rehearsal', steps[1])
for path in sorted((root / 'cpu_windows').iterdir()):
    if path.name.startswith('rehearsal_') and path.name != skipped:
        shutil.copyfile(path, left / path.name)
ok, why = refused(lambda: R.check_directory(left, {'rehearsal': steps}), ValueError, 'missing per-window records')
report('S4_window_left_out_of_shard_refused', ok, dict(left_out=skipped, outcome=why))
# the complete copy passes the same check
whole = cases / 'whole'
whole.mkdir()
for path in sorted((root / 'cpu_windows').iterdir()):
    if path.name.startswith('rehearsal_'):
        shutil.copyfile(path, whole / path.name)
try:
    R.check_directory(whole, {'rehearsal': steps})
    report('S1_complete_copy_passes', True, dict(records=len(steps)))
except ValueError as error:
    report('S1_complete_copy_passes', False, dict(outcome=str(error)))

# S6 must fail: truncated copies of a real record (position 4)
wid = steps[4]
source = root / 'cpu_windows' / R.record_name('rehearsal', wid)
record = json.loads(source.read_bytes())
truncated = cases / 'truncated'
truncated.mkdir()
target = truncated / source.name
full = source.read_bytes()
target.write_bytes(full)
try:
    R.load_record(target, identity, 'rehearsal', wid, 4, record['ordinal'])
    report('S6_full_real_record_loads', True, dict(window=wid, ordinal=record['ordinal']))
except ValueError as error:
    report('S6_full_real_record_loads', False, dict(outcome=str(error)))
os.unlink(target)
target.write_bytes(full[:-1])
ok, why = refused(lambda: R.load_record(target, identity, 'rehearsal', wid, 4, record['ordinal']), ValueError,
                  'not a complete commit')
report('S6_truncated_no_newline_refused', ok, dict(outcome=why))
os.unlink(target)
target.write_bytes(full[:len(full) // 2] + b'\n')
ok, why = refused(lambda: R.load_record(target, identity, 'rehearsal', wid, 4, record['ordinal']), ValueError,
                  'not complete JSON')
report('S6_truncated_half_refused', ok, dict(outcome=why))

bad = results.count(False)
print('S4_TOTAL', len(results), 'UNEXPECTED', bad)
print('S4_RESULT', 'PASS' if bad == 0 else 'FAIL')
sys.exit(0 if bad == 0 else 1)
