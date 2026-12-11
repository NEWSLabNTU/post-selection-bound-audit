"""Relay the verified 243 LZF subset to 142 and 241 over existing pinned SSH hops."""

import argparse
import base64
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from relay_transfer_r3 import ORIGINAL_142, PIN_STORE_243, verify_source_pin


HERE = Path(__file__).resolve().parent
T5 = HERE.parent
RECORDS = HERE / 'records/supp04_20261129'
SOURCE = '/mnt/disk1/thsxw/cl722_supp04_20261129/sample1024'
ROOT = {'142': '/tmp3/thsxw_cl722_mtr_trial_20261128', '241': '/home/thsxw/cl722_supp04_20261129'}
HOST = {'142': '10.2.15.142', '241': '10.4.42.241', '243': '10.4.42.243'}
WRAPPER = {'142': T5 / 'cl447_wayformer_train_h5_build/remote/ssh142.py',
           '241': T5 / 'cl250_womd_eval_ledger_forward/phase_b/ssh_log.py'}
CAP = 4 * 2**30


RECEIVER = '''import hashlib, json, sys, time
from pathlib import Path
output = Path(sys.argv[1])
expected = int(sys.argv[2]); cap = int(sys.argv[3]); guard = sys.argv[4] == '142'
if guard:
    sys.path.insert(0, '/tmp3/thsxw_cl722_mtr_trial_20261128')
    from trial_guard import active_wayformer
    formal = active_wayformer()
    assert formal['pid'] == 1040823
total = 0; sha = hashlib.sha256(); start = time.monotonic()
with output.open('xb') as stream:
    while total < expected:
        if guard and active_wayformer() != formal:
            raise ValueError('Formal identity changed during receiver write')
        raw = sys.stdin.buffer.read(min(1024**2, expected - total))
        if not raw:
            raise ValueError('Receiver encountered shortened input')
        stream.write(raw); sha.update(raw); total += len(raw)
        if cap:
            time.sleep(max(0, total / cap - (time.monotonic() - start)))
    if sys.stdin.buffer.read(1):
        raise ValueError('Receiver byte bound exceeded')
print(json.dumps(dict(bytes=total, sha256=sha.hexdigest())))
'''


def ssh(host, remote):
    options = ['ssh', '-T', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'UpdateHostKeys=no',
               '-o', 'ConnectTimeout=15', '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=3',
               '-o', 'PasswordAuthentication=no', '-o', 'ProxyCommand=none', '-o', 'ProxyJump=none',
               '-o', f'Hostname={HOST[host]}', '-o', 'ClearAllForwardings=yes', '-o', 'ForwardAgent=no',
               '-o', 'PermitLocalCommand=no']
    if host == '142':
        options += ['-o', 'UserKnownHostsFile=' + str(ORIGINAL_142)]
    if host == '243':
        options += ['-o', 'UserKnownHostsFile=' + str(PIN_STORE_243), '-o', 'HostKeyAlgorithms=ssh-ed25519',
                    '-o', 'GlobalKnownHostsFile=none', '-o', 'KnownHostsCommand=none']
    return [*options, f'thsxw@{HOST[host]}', 'nvidia-smi -L >/dev/null && exec ' + remote]


def control(host, name, script):
    path = RECORDS / f'relay_{host}_{name}.sh'
    raw = ('set -euo pipefail\nnvidia-smi -L\ndate -Ins\n' + script).encode('utf-8')
    with path.open('xb') as stream:
        stream.write(raw)
    print('SUPP04_CONTROL_SHA', host, name, hashlib.sha256(raw).hexdigest(), flush=True)
    output = subprocess.run([sys.executable, '-B', str(WRAPPER[host]), HOST[host], '--script', str(path),
                            '--timeout', '95'], capture_output=True, encoding='utf-8', errors='replace', timeout=103)
    print(output.stdout, end='', flush=True)
    if output.returncode or not re.search(r'host=\S+ rc=0\s*$', output.stdout):
        raise RuntimeError(f'Relay control {host}/{name} failed: {output.stderr[-4300:]}')
    return output.stdout


def stream(host, name, index, start, length, seconds):
    part = f'{ROOT[host]}/sample1024/{name}.chunk{index}'
    source = f'{SOURCE}/{name}'
    sender = (f'timeout {seconds}s nice -n 15 ionice -c 2 -n 7 dd if={shlex.quote(source)} bs=1048576 '
              f'skip={start} count={length} iflag=skip_bytes,count_bytes,fullblock status=none')
    cap = 4 * 2**20 if host == '142' else 0
    payload = base64.b64encode(RECEIVER.encode('utf-8')).decode('ascii')
    entry = shlex.quote(f'import base64; exec(base64.b64decode("{payload}"))')
    receiver = (f'timeout {seconds}s nice -n 15 ionice -c 2 -n 7 /usr/bin/python3 -B -c {entry} '
                f'{shlex.quote(part)} {length} {cap} {host}')
    with subprocess.Popen(ssh('243', sender), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as reader:
        with subprocess.Popen(ssh(host, receiver), stdin=reader.stdout, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as writer:
            reader.stdout.close()
            try:
                output, error = writer.communicate(timeout=seconds + 16)
                read_rc = reader.wait(timeout=8)
            except subprocess.TimeoutExpired:
                writer.terminate()
                reader.terminate()
                raise
            if writer.returncode or read_rc:
                raise RuntimeError(f'Relay chunk {host}/{name}/{index} failed: '
                                   f'{error[-1800:]!r} {reader.stderr.read()[-1800:]!r}')
    complete = json.loads(output)
    if complete['bytes'] != length:
        raise ValueError('Relay chunk byte count differs')
    complete.update(index=index, offset=start, file=name, destination=host)
    print('SUPP04_RELAY_CHUNK', json.dumps(complete, sort_keys=True), flush=True)
    return complete


def snapshot_script():
    return '''/usr/bin/python3 -B - <<'PY'
import json
from trial_guard import active_wayformer, read_bound
from timing_windows import snapshot
from pathlib import Path
run = active_wayformer()
assert run['pid'] == 1040823
plan = read_bound(Path('trial_input_plan.json'), 'b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc')
p = Path(plan['wayformer_timing_path'])
print('SUPP04_RELAY_SNAPSHOT', json.dumps({'run': run, 'path': str(p), 'snapshot': snapshot(p)}))
PY
'''


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--source-receipt', type=int, required=True)
    p.add_argument('--destination', choices=('142', '241'), required=True)
    args = p.parse_args()
    host = args.destination
    verify_source_pin()
    assert hashlib.sha256(ORIGINAL_142.read_bytes()).hexdigest() == 'c2899cd6df9496d780e8c91f740d4ee85efb7cb357d60ac305a2e39df9d7ad6e'
    evidence = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log' / f'{args.source_receipt:04d}_10.4.42.243' / 'stdout.txt'
    source = json.loads(re.search(r'^SUPP04_REPACK_RESULT (\{.+\})$', evidence.read_text(encoding='utf-8'), re.M)[1])
    files = source['files']['sample1024']
    if sum(v['bytes'] for v in files.values()) > CAP:
        raise ValueError('Subset exceeds the relay test byte budget')
    root = ROOT[host]
    first = control(host, 'before', f'cd {root}\numask 077\nmkdir -m 700 sample1024\n' + (snapshot_script() if host == '142' else ''))
    timing_start = json.loads(re.search(r'^SUPP04_RELAY_SNAPSHOT (\{.+\})$', first, re.M)[1]) if host == '142' else None
    start = time.monotonic()
    sent = {}
    for name, facts in files.items():
        count = 4 if name == '0.h5' else 1
        size = facts['bytes']
        bounds = [size * n // count for n in range(count + 1)]
        remaining = int(560 - (time.monotonic() - start))
        if remaining < 5:
            raise TimeoutError('Relay transfer wall budget exhausted')
        with ThreadPoolExecutor(max_workers=count) as pool:
            sent[name] = [pool.submit(stream, host, name, i, bounds[i], bounds[i+1] - bounds[i], remaining)
                          for i in range(count)]
            sent[name] = [future.result() for future in sent[name]]
    transfer_s = time.monotonic() - start
    if transfer_s > 600:
        raise TimeoutError('Relay transfer exceeded 10 minutes')
    body = f'cd {root}\nset -C\numask 077\n'
    for name, facts in files.items():
        parts = ' '.join(f'sample1024/{name}.chunk{p["index"]}' for p in sent[name])
        body += f'ionice -c 2 -n 7 cat {parts} > sample1024/{name}\n'
    if timing_start:
        literal = shlex.quote(json.dumps(timing_start, separators=(',', ':')))
        body += f'''/usr/bin/python3 -B - {literal} <<'PY'
import json, sys
from pathlib import Path
from trial_guard import active_wayformer
from phase_c_windows import clean_pair, snapshot
start = json.loads(sys.argv[1]); file = Path(start['path']); before = start['snapshot']
assert start['run'] == active_wayformer()
after = snapshot(file)
floor = {{'device': 2080, 'inode': 147861876, 'offset': 32336640}}
print('SUPP04_RELAY_R7', json.dumps(clean_pair(file, floor, before, after, include_median=True), sort_keys=True))
PY
'''
    for name, facts in files.items():
        body += f"printf '%s  %s\\n' {facts['sha256']} sample1024/{name} | ionice -c 2 -n 7 sha256sum -c -\n"
    after = control(host, 'after', body)
    verified_s = time.monotonic() - start
    value = {'destination': host, 'bytes': sum(v['bytes'] for v in files.values()), 'transfer_s': transfer_s,
             'streams_h5': 4, 'receiver_rate_cap_mib_s': 16 if host == '142' else None,
             'chunks': sent, 'transfer_mb_s': sum(v['bytes'] for v in files.values()) / transfer_s / 1e6,
             'write_verify_wall_s': verified_s}
    if timing_start:
        value['r7'] = json.loads(re.search(r'^SUPP04_RELAY_R7 (\{.+\})$', after, re.M)[1])
    with (RECORDS / f'relay_{host}_result.json').open('x', encoding='utf-8') as result:
        json.dump(value, result, indent=2, sort_keys=True)
    print('SUPP04_RELAY_RESULT', json.dumps(value, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
