set -eu
p=3085109
python3 -I -S -B - <<'PY'
import json, os, signal
from pathlib import Path
root = Path('/tmp3/thsxw_mtr_formal')
attempt = 'cl829-mtr-nuplan-s20261006-a0001'
job = root/'control/cl829-mtr-nuplan-s20261006'/('runner-'+attempt)
out = root/'runs'/attempt
proc = Path('/proc/3085109')
pidfd = os.pidfd_open(3085109)
record = json.loads((job/'training.json').read_bytes())
stat = (proc/'stat').read_text().rsplit(')', 1)[1].split()
argv = (proc/'cmdline').read_bytes().rstrip(b'\0').split(b'\0')
assert proc.stat().st_uid == os.getuid() and record['pid'] == 3085109
assert Path('/proc/sys/kernel/random/boot_id').read_text().strip() == record['boot_id'] == 'f09d9693-5134-4609-b397-4f19fbd60060'
assert stat[19] == record['start_ticks'] == '278469126' and stat[0] != 'Z' and stat[1] == '3085098'
launch = record['command']
assert argv == [os.fsencode(a) for a in [launch[0], '-B', str(Path(launch[4]).with_name('train_entry.py')), *launch[5:]]]
assert not (job/'terminal.json').exists() and b'OSError: AF_UNIX path too long' in (job/'stderr.log').read_bytes()
assert [json.loads(r)['kind'] for r in (out/'RUN_LINEAGE.jsonl').read_bytes().splitlines()] == ['run_start']
assert not any(f.stat().st_size for f in out.glob('runs/*/step_log_rank0.jsonl'))
assert not any((out/'checkpoints').glob('*'))
print('Confirmed original child, socket error, zero steps and zero checkpoints')
signal.pidfd_send_signal(pidfd, signal.SIGKILL)
print('Sent SIGKILL once via pidfd to the confirmed a0001 main process')
PY
