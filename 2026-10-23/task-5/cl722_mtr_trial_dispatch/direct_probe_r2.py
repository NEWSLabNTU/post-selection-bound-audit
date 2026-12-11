"""Probe the two-host CL722 route under a separately approved ephemeral SSH agent."""
import hashlib
import json
import os
import shlex
import subprocess
import time
from collections import Counter
from pathlib import Path

import relay_transfer_r4 as relay


HERE = Path(__file__).resolve().parent
PIN = HERE.parent / 'cl471_wayformer_training/remote/known_hosts_142'
PIN_SHA = 'c2899cd6df9496d780e8c91f740d4ee85efb7cb357d60ac305a2e39df9d7ad6e'
GIT_SSH = r'C:\Program Files\Git\usr\bin\ssh.exe'
WORK243 = '/mnt/disk1/thsxw/cl722_direct_route_20261128'
WORK142 = '/tmp3/thsxw_cl722_mtr_trial_20261128'
SCRATCH = 'direct_route_probe_zeros_20261128.bin'
ZERO_BYTES = 8 * 1024 * 1024

RECEIVER = '''import hashlib, json, os, sys, time
from pathlib import Path
root = Path(sys.argv[1]); target = root / sys.argv[2]
size, rate = int(sys.argv[3]), int(sys.argv[4])
if root.resolve(strict=True) != root or target.parent != root or target.exists() or target.is_symlink():
    raise RuntimeError('scratch target is not a new path within the task directory')
started = time.monotonic()
with target.open('xb') as stream:
    left = size
    while left:
        raw = sys.stdin.buffer.read(min(left, 262144))
        if not raw or any(raw):
            raise RuntimeError('expected a zero-only probe stream')
        time.sleep(len(raw) / rate)
        stream.write(raw)
        left -= len(raw)
    stream.flush()
    os.fsync(stream.fileno())
print('DIRECT_SCRATCH', json.dumps({'bytes': size, 'path': str(target), 'rate_limit_bytes_s': rate,
      'elapsed_seconds': time.monotonic() - started, 'sha256': hashlib.sha256(target.read_bytes()).hexdigest()}))
'''


def git_path(path):
    value = path.as_posix()
    if len(value) > 2 and value[1] == ':':
        return '/' + value[0].lower() + value[2:]
    return value


def options(host, pin, forwarded=False, compression=False):
    args = ['-T', '-A' if forwarded else '-a', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o',
            f'UserKnownHostsFile={pin}', '-o', 'GlobalKnownHostsFile=none', '-o', 'KnownHostsCommand=none',
            '-o', 'HostKeyAlgorithms=ssh-ed25519', '-o', 'UpdateHostKeys=no', '-o',
            f'Hostname={host}', '-o', 'ProxyCommand=none', '-o', 'ProxyJump=none',
            '-o', 'PasswordAuthentication=no', '-o', 'ConnectTimeout=12', '-o', 'ServerAliveInterval=8',
            '-o', 'ServerAliveCountMax=3', '-o', 'ClearAllForwardings=yes', '-o', 'PermitLocalCommand=no',
            '-o', 'Compression=yes' if compression else 'Compression=no', f'thsxw@{host}']
    return args


def inner(command):
    return shlex.join(['ssh', *options('10.2.15.142', WORK243 + '/known_hosts_142'), command])


def via_243(script, timeout):
    relay.wire.verify_source_pin()
    source = [GIT_SSH, *options('10.4.42.243', git_path(relay.wire.PIN_STORE_243), forwarded=True),
              'bash --noprofile --norc -s']
    completed = subprocess.run(source, input=script.encode(), capture_output=True, timeout=timeout)
    print(completed.stdout.decode(errors='replace'), end='', flush=True)
    print(completed.stderr.decode(errors='replace'), end='', flush=True)
    if completed.returncode:
        raise RuntimeError(f'direct-route SSH probe status={completed.returncode}')
    return completed.stdout.decode()


def prepare_trust(pin):
    return f'''nvidia-smi -L
set -euo pipefail
umask 077
test -S "${{SSH_AUTH_SOCK:-}}"
task={WORK243}
if test "$(realpath -m -- "$task")" != "$task"; then exit 3; fi
mkdir -p -- "$task"
timeout 12s /usr/bin/python3 -I -S -B - <<'CL722_PIN'
import hashlib
from pathlib import Path
p = Path({WORK243!r}) / 'known_hosts_142'
raw = bytes.fromhex({pin.hex()!r})
if not p.exists():
    with p.open('xb') as f: f.write(raw)
if p.is_symlink() or hashlib.sha256(p.read_bytes()).hexdigest() != {PIN_SHA!r}:
    raise ValueError('task-local 142 pin mismatch')
print('DIRECT_142_PIN_SHA256', hashlib.sha256(p.read_bytes()).hexdigest())
CL722_PIN
'''


def direct_readback():
    original = relay.READBACK.read_text(encoding='utf-8')
    body = 'nvidia-smi -L\nset -euo pipefail\n' + inner('bash --noprofile --norc -s')
    body += " <<'CL722_READBACK'\n" + original + '\nCL722_READBACK\n'
    value = via_243(body, 55)
    marker = 'RELAY_READBACK '
    records = [json.loads(line[len(marker):]) for line in value.splitlines() if line.startswith(marker)]
    if len(records) != 1:
        raise RuntimeError(f'direct readback expected one identity record, received={len(records)}')
    products = {'0.h5': [31018435554], 'file_list.pkl': [8641290]}
    relay.validate_readback(records[0], {'0.h5': relay.OFFSET, 'file_list.pkl': 0}, products, Counter(), {})
    return records[0]


def main():
    if not os.environ.get('SSH_AUTH_SOCK'):
        raise RuntimeError('the separately approved ephemeral SSH agent is not active')
    relay.wire.verify_binding(PIN, PIN_SHA)
    relay.wire.verify_binding(relay.wire.LEDGER, relay.STOPPED_LEDGER_SHA256)
    via_243(prepare_trust(PIN.read_bytes()), 40)
    # A server identity or file-ownership mismatch here remains a hard stop.
    observation = direct_readback()
    print('DIRECT_IDENTITY_PASS', json.dumps(observation, sort_keys=True), flush=True)
    via_243('nvidia-smi -L\nset -euo pipefail\n' + inner('nvidia-smi -L >/dev/null && true') + '\n', 40)
    receiver = shlex.join(['nice', '-n', '19', 'ionice', '-c', '2', '-n', '7', 'timeout', '30s',
                           '/usr/bin/python3', '-I', '-S', '-B', '-c', RECEIVER, WORK142, SCRATCH,
                           str(ZERO_BYTES), str(relay.wire.RATE)])
    body = ('nvidia-smi -L\nset -euo pipefail\n'
            'timeout 20s nice -n 19 ionice -c 2 -n 7 dd if=/dev/zero bs=1048576 count=8 status=none | '
            + inner('nvidia-smi -L >/dev/null && exec ' + receiver) + '\n')
    started = time.monotonic()
    value = via_243(body, 55)
    prefix = 'DIRECT_SCRATCH '
    rows = [json.loads(line[len(prefix):]) for line in value.splitlines() if line.startswith(prefix)]
    if len(rows) != 1 or rows[0]['bytes'] != ZERO_BYTES or rows[0]['sha256'] != hashlib.sha256(bytes(ZERO_BYTES)).hexdigest():
        raise RuntimeError('zero-block transfer receipt is invalid')
    print('DIRECT_PROBE_PASS', json.dumps({'bytes': ZERO_BYTES, 'whole_probe_seconds': time.monotonic() - started,
                                           'receiver': rows[0]}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
