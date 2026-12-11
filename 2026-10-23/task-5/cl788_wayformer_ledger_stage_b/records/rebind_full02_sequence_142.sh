#!/usr/bin/env bash
set -eu
nvidia-smi -L
umask 077
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
import select
import signal
import subprocess

root = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
script = root/'coordinate_full02.py'
python = '/home/thsxw/cl464/venv310/bin/python'
expected = '237d592108b0317edeec2b768e895b8c46062726567ba118974888782650f518'
mig = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
seed = root/'seed_20261006'
stamp = root/'sequence_env_r2.launch.json'
stdout = root/'sequence_env_r2.stdout.txt'
stderr = root/'sequence_env_r2.stderr.txt'
before = root/'sequence.launch.json'
command = [python, '-B', str(script), 'work']


def write(path, payload):
    with path.open('x', encoding='utf-8', newline='\n') as file:
        json.dump(payload,file,sort_keys=True)
        file.write('\n')
        file.flush()
        os.fsync(file.fileno())


def now():
    return datetime.now().astimezone().isoformat(timespec='milliseconds')


def verifiable_wait():
    return (not (seed/'initial.terminal.json').exists()
            and not (seed/'certificate_r7_a01').exists()
            and not (seed/'serial.launch.json').exists()
            and not (root/'sequence.terminal.json').exists())


if any(path.exists() for path in (stamp,stdout,stderr,root/'sequence_env_r2.replacement.json')) or not verifiable_wait():
    raise ValueError('expected a new replacement record and the currently waiting coordinator')
if sha256(script.read_bytes()).hexdigest() != expected:
    raise ValueError('installed coordinator differs from the recorded bytes')
old = json.loads(before.read_bytes())
if (old['pid'],old['command'],old['operator']['sha256'],old['operator']['path']) != (3019999,command,expected,str(script)):
    raise ValueError('original coordinator identity differs from the approved launch receipt')
observed = Path('/proc')/str(old['pid'])
identity = os.pidfd_open(old['pid'])
try:
    actual = (observed/'cmdline').read_bytes().split(b'\x00')[:-1]
    children = (observed/'task'/str(old['pid'])/'children').read_text().strip()
    theirs = (observed/'environ').read_bytes().split(b'\x00')
    if actual != [part.encode() for part in command] or children or any(
            item.startswith(b'CUDA_VISIBLE_DEVICES=') for item in theirs) or not verifiable_wait():
        raise ValueError('coordinator is no longer in the known pre-certificate waiting state')
    signal.pidfd_send_signal(identity,signal.SIGTERM)
    pending, _, _ = select.select([identity],[],[],5)
    if not pending:
        raise RuntimeError('old coordinator did not confirm exit within the replacement window')
finally:
    os.close(identity)
write(root/'sequence_env_r2.replacement.json',dict(old_pid=old['pid'],old_launch_sha256=sha256(before.read_bytes()).hexdigest(),
      cuda_visible=mig, no_certificate_before_replacement=True, terminated_at=now()))
if not verifiable_wait() and not (seed/'initial.terminal.json').is_file():
    raise RuntimeError('unexpected phase transition during replacement')
if (seed/'certificate_r7_a01').exists() or (seed/'serial.launch.json').exists() or (root/'sequence.terminal.json').exists():
    raise RuntimeError('another continuation is already present')
child_env = dict(os.environ, CUDA_VISIBLE_DEVICES=mig)
with stdout.open('xb',buffering=0) as out, stderr.open('xb',buffering=0) as err:
    proc = subprocess.Popen(command, env=child_env, stdin=subprocess.DEVNULL, stdout=out, stderr=err, start_new_session=True)
receipt = dict(pid=proc.pid, replaced_pid=old['pid'], time=now(), command=command, cuda_visible=mig,
               operator=old['operator'], r7_manifest_sha256=old['r7_manifest_sha256'], release_sha256=old['release_sha256'])
write(stamp,receipt)
print('FULL02_SEQUENCE_ENV_REBOUND',json.dumps(receipt,sort_keys=True),flush=True)
CL788_PY
