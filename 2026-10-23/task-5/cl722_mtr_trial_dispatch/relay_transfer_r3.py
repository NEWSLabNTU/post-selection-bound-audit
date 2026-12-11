"""Relay exactly the CL722 Stage A products in verified chunks without a local copy."""
import argparse
import hashlib
import json
import os
import shlex
import subprocess
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

from relay_io import BLOCK, CHUNK, NAMES, RATE


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
RECEIPT = ROOT / 'cl680_cl678_mtr_pilot_build_exec/fetched_r2/a/out/build_receipt.json'
PIN_STORE_243 = Path.home() / '.ssh' / 'known_hosts'
PIN_243 = 'SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc'
ORIGINAL_142 = ROOT / 'cl447_wayformer_train_h5_build/remote/known_hosts_142'
HOSTS = {'source': ('10.4.42.243', PIN_STORE_243), 'destination': ('10.2.15.142', ORIGINAL_142)}
RULING = HERE / 'RULING_CL722_RELAY_HOST_KEY.md'
RULING_DIGEST = 'bdcd11193caf28f45f78554a641d745281951c292fe0833f43e02111383ef364'
ORIGINAL_LEDGER_DIGEST = 'cddd7c6c396ec17c87e707db0118cd27d625fcbe1a57690100febaa5c4d2ca7b'
ORIGINAL_BINDING = '2c4d6badf10357cbacf06ac6dfa1dfc0f0f3d713ced0aefe0bb0a8e8106a97fc'
R2_STOPPED_LEDGER = 'f79b365ffbd415ad2c26abcddc727e6707e2beeb3f24efbd8d0a689d2ad9b719'
CHUNK_TIMEOUT_SECONDS = 1200
IO = HERE / 'relay_io.py'
LEDGER = HERE / 'relay_ledger_20261128.jsonl'
LOCK = HERE / 'relay_local_20261128.lock'
RETRIES = 3
TRANSIENT = ('connection reset', 'connection timed out', 'connection closed', 'broken pipe',
             'server not responding', 'connection aborted')


class TransferError(RuntimeError):
    def __init__(self, message, retryable=False):
        super().__init__(message)
        self.retryable = retryable


def sha(data):
    return hashlib.sha256(data).hexdigest()


def verify_binding(path, digest):
    observed = sha(path.read_bytes())
    if observed != digest:
        raise TransferError(f'bound digest expected={digest} observed={observed} file={path.name}')


def verify_command(argv, side, mode):
    address, host_key = HOSTS[side]
    if (argv[-2] != f'thsxw@{address}' or 'StrictHostKeyChecking=yes' not in argv
            or f'Hostname={address}' not in argv or 'UpdateHostKeys=no' not in argv or 'Compression=yes' not in argv):
        raise TransferError('SSH host or verification is outside the transfer boundary')
    if any(item.startswith('StrictHostKeyChecking=') and item != 'StrictHostKeyChecking=yes' for item in argv):
        raise TransferError('SSH verification flag changed')
    if f'UserKnownHostsFile={host_key}' not in argv or 'ProxyCommand=none' not in argv or 'ProxyJump=none' not in argv:
        raise TransferError('SSH host-key binding or direct client routing changed')
    if side == 'source' and not {'HostKeyAlgorithms=ssh-ed25519', 'GlobalKnownHostsFile=none',
                                 'KnownHostsCommand=none'} <= set(argv):
        raise TransferError('243 ED25519 trust binding changed')
    prefix, remote = argv[-1].split('&& exec ', 1)
    tokens = shlex.split(remote)
    if prefix != 'nvidia-smi -L >/dev/null ' or tokens[:8] != ['nice', '-n', '19', 'ionice', '-c', '2', '-n', '7']:
        raise TransferError('remote priority or command prefix differs')
    if side == 'source' and mode != 'source':
        raise TransferError('source endpoint must remain read-only')
    if tokens[-6] != mode or (mode == 'receive' and tokens[-1] != str(RATE)):
        raise TransferError('receiver mode or rate is missing from the command')
    if mode in ('source', 'receive') and tokens[8:10] != ['timeout', f'{CHUNK_TIMEOUT_SECONDS}s']:
        raise TransferError('chunk endpoint wall limit differs from the bound limit')


def command(side, mode, name, token, offset, size):
    address, host_key = HOSTS[side]
    limit = f'{CHUNK_TIMEOUT_SECONDS}s' if mode in ('source', 'receive') else '1200s' if mode == 'full' else '150s'
    remote = ['nice', '-n', '19', 'ionice', '-c', '2', '-n', '7', 'timeout', limit, '/usr/bin/python3', '-I', '-S', '-B', '-c',
              IO.read_text(encoding='utf-8'), mode, name, token, str(offset), str(size), str(RATE)]
    trust = ['-o', 'HostKeyAlgorithms=ssh-ed25519', '-o', 'GlobalKnownHostsFile=none',
             '-o', 'KnownHostsCommand=none'] if side == 'source' else []
    argv = ['ssh', '-T', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'UpdateHostKeys=no',
            '-o', 'Compression=yes',
            *trust, '-o',
            f'UserKnownHostsFile={host_key}', '-o', 'PasswordAuthentication=no', '-o', 'ConnectTimeout=15',
            '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=4', '-o', 'ProxyCommand=none',
            '-o', 'ProxyJump=none', '-o', f'Hostname={address}', '-o', 'ClearAllForwardings=yes',
            '-o', 'ForwardAgent=no', '-o', 'PermitLocalCommand=no',
            f'thsxw@{address}', 'nvidia-smi -L >/dev/null && exec ' + shlex.join(remote)]
    verify_command(argv, side, mode)
    return argv


def verify_source_pin(expected=PIN_243):
    address, store = HOSTS['source']
    lookup = subprocess.run(['ssh-keygen', '-F', address, '-f', str(store)], capture_output=True, timeout=15)
    keys = [line for line in lookup.stdout.splitlines() if len(line.split()) >= 3
            and line.split()[1] == b'ssh-ed25519' and not line.startswith(b'#')]
    if lookup.returncode != 0 or len(keys) != 1:
        raise TransferError(f'243 standard trust store lookup rc={lookup.returncode} expected ED25519 pins=1 observed={len(keys)}')
    fingerprint = subprocess.run(['ssh-keygen', '-l', '-E', 'sha256', '-f', '-'], input=keys[0] + b'\n',
                                 capture_output=True, timeout=15)
    tokens = fingerprint.stdout.split()
    actual = tokens[1].decode('ascii') if fingerprint.returncode == 0 and len(tokens) > 2 else '<missing>'
    if actual != expected:
        raise TransferError(f'243 ED25519 host key expected={expected} observed={actual}')
    return actual


def save_event(stream, event, **fields):
    row = {'at': datetime.now().astimezone().isoformat(timespec='seconds'), 'event': event, **fields}
    stream.write(b'\n' + json.dumps(row, sort_keys=True).encode() + b'\n')
    stream.flush()
    os.fsync(stream.fileno())
    print(json.dumps(row, sort_keys=True), flush=True)


def read_events(stream):
    stream.seek(0)
    rows = []
    lines = stream.read().splitlines()
    pending = None
    for line_number, line in enumerate(lines):
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            following = next((item for item in lines[line_number + 1:] if item), None)
            if following is not None:
                try:
                    recovery = json.loads(following)
                except json.JSONDecodeError as exc:
                    raise TransferError('local ledger is corrupt before its final event') from exc
                if recovery.get('event') != 'torn_append_retained' or recovery.get('raw_sha256') != sha(line):
                    raise TransferError('local ledger is corrupt before its final event')
            else:
                pending = {'line': line_number + 1, 'raw_sha256': sha(line)}
    if pending is not None:
        save_event(stream, 'torn_append_retained', **pending)
    return rows


def parse_endpoint(rc, raw, kind):
    message = raw.decode('utf-8', errors='replace').strip()
    if rc:
        lowered = message.lower()
        transient = rc in (255, 124) and any(fragment in lowered for fragment in TRANSIENT)
        raise TransferError(f'{kind} rc={rc}: {message}', retryable=transient)
    prefix = 'CL722_' + kind + ' '
    rows = [json.loads(line[len(prefix):]) for line in message.splitlines() if line.startswith(prefix)]
    if len(rows) != 1:
        raise TransferError(f'{kind} endpoint produced {len(rows)} receipts: {message}')
    return rows[0]


def destination_check(mode, name, token, size):
    argv = command('destination', mode, name, token, 0, size)
    completed = subprocess.run(argv, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                               stderr=subprocess.PIPE, timeout=1320 if mode == 'full' else 210)
    return parse_endpoint(completed.returncode, completed.stderr, mode.upper())


def compare_digests(*digests):
    if len(set(digests)) != 1:
        raise TransferError(f'digest mismatch: {digests}')


def stream_chunk(name, token, offset, size):
    verify_source_pin()
    source = command('source', 'source', name, token, offset, size)
    destination = command('destination', 'receive', name, token, offset, size)
    local = hashlib.sha256()
    moved = 0
    with subprocess.Popen(destination, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE) as writer:
        with subprocess.Popen(source, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as reader:
            try:
                while payload := reader.stdout.read(BLOCK):
                    local.update(payload)
                    writer.stdin.write(payload)
                    moved += len(payload)
            except BrokenPipeError:
                reader.stdout.close()
            try:
                writer.stdin.close()
            except BrokenPipeError:
                pass
            source_log = reader.stderr.read()
            writer_log = writer.stderr.read()
            source_rc, writer_rc = reader.wait(), writer.wait()
    if source_rc or writer_rc:
        # A dropped source connection makes an otherwise healthy receiver report a short input.
        for rc, raw, kind in ((source_rc, source_log, 'SOURCE'), (writer_rc, writer_log, 'DESTINATION')):
            if rc == 255:
                parse_endpoint(rc, raw, kind)
    source_result = parse_endpoint(source_rc, source_log, 'SOURCE')
    writer_result = parse_endpoint(writer_rc, writer_log, 'DESTINATION')
    for result in (source_result, writer_result):
        if result['offset'] != offset or result['bytes'] != size or moved != size:
            raise TransferError(f'chunk size or offset mismatch: observed={moved} result={result}')
    compare_digests(source_result['sha256'], local.hexdigest(), writer_result['sha256'])
    return {**writer_result, 'source_sha256': source_result['sha256'], 'relay_sha256': local.hexdigest(),
            'source_command_sha256': sha(source[-1].encode()), 'destination_command_sha256': sha(destination[-1].encode())}


def exclusive_lock(stream):
    if os.name == 'nt':
        import msvcrt
        stream.seek(0)
        msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
    else:
        import fcntl
        fcntl.flock(stream.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)


def transition(stream, rows, binding):
    prior = [row for row in rows if row['event'] == 'resume_tooling_r3']
    identities = {'binding': binding, 'ruling_sha256': RULING_DIGEST, 'prior_ledger_sha256': R2_STOPPED_LEDGER,
                  'script_sha256': sha(Path(__file__).read_bytes()), 'endpoint_sha256': sha(IO.read_bytes()),
                  '243_ed25519': verify_source_pin(), 'chunk_timeout_seconds': CHUNK_TIMEOUT_SECONDS,
                  'ssh_compression': True, 'prior_host_key_stop_ledger_sha256': ORIGINAL_LEDGER_DIGEST}
    if len(prior) == 1:
        if any(prior[0].get(key) != value for key, value in identities.items()):
            raise TransferError('current continuation does not match the ledger authorization')
        suffix = rows[rows.index(prior[0]) + 1:]
        if any(row['event'] == 'stop' for row in suffix):
            raise TransferError('ledger records a new hard stop after this authorization')
        return
    if prior or sha(LEDGER.read_bytes()) != R2_STOPPED_LEDGER:
        raise TransferError('the preceding stopped ledger no longer matches the tooling retry evidence')
    if (not rows or rows[-1]['event'] != 'stop' or rows[-1].get('reason', '').strip() != 'SOURCE rc=124:'
            or any(row['event'] == 'chunk_verified' for row in rows)):
        raise TransferError('expected the documented source timeout with zero verified chunks')
    save_event(stream, 'resume_tooling_r3', **identities)


def relay(stream, binding):
    rows = read_events(stream)
    plans = [row for row in rows if row['event'] == 'plan']
    if len(plans) != 1:
        raise TransferError('expected one original transfer identity record')
    build = json.loads(RECEIPT.read_text(encoding='utf-8'))
    products = {'0.h5': (build['h5_bytes'], build['h5_sha256']),
                'file_list.pkl': (8641290, build['file_list_sha256'])}
    local_plan = {'binding': ORIGINAL_BINDING, 'chunk_bytes': CHUNK, 'rate_bytes_s': RATE,
                  'nice': 19, 'ionice_class': 2, 'ionice_level': 7, 'retry_bound': RETRIES,
                  'hosts': ['10.4.42.243', '10.2.15.142'], 'products': {name: list(pair) for name, pair in products.items()}}
    token = plans[0]['token']
    if any(plans[0].get(key) != value for key, value in local_plan.items()):
        raise TransferError('current transfer does not match its existing ledger identity')
    transition(stream, rows, binding)

    complete = {(row['name'], row['offset']) for row in rows if row['event'] == 'chunk_verified'}
    attempts = Counter((row['name'], row['offset']) for row in rows if row['event'] == 'chunk_attempt')
    finished = {row['name'] for row in rows if row['event'] == 'file_verified'}
    for name in NAMES:
        inspection = destination_check('inspect', name, token, 0)
        save_event(stream, 'destination_precheck', name=name, **inspection)
        if inspection['free_bytes'] < products[name][0]:
            raise TransferError('destination volume does not have room for the full product')
        if (name in finished or any(file_name == name for file_name, _ in complete)) and not inspection['exists']:
            raise TransferError(f'ledger has verified bytes but the transfer-owned file disappeared: {name}')

    for name, (size, digest) in products.items():
        for offset in range(0, size, CHUNK):
            key = name, offset
            if key in complete:
                continue
            while attempts[key] < RETRIES:
                attempts[key] += 1
                save_event(stream, 'chunk_attempt', name=name, offset=offset, attempt=attempts[key])
                try:
                    result = stream_chunk(name, token, offset, min(CHUNK, size - offset))
                except TransferError as exc:
                    save_event(stream, 'chunk_error', name=name, offset=offset, attempt=attempts[key],
                               retryable=exc.retryable, reason=str(exc))
                    if not exc.retryable:
                        raise
                    if attempts[key] < RETRIES:
                        time.sleep(5)
                else:
                    save_event(stream, 'chunk_verified', name=name, attempt=attempts[key], **result)
                    break
            else:
                raise TransferError(f'chunk retry bound exhausted for {name} at {offset}')
        final = destination_check('full', name, token, size)
        if final['bytes'] != size:
            raise TransferError(f'final length expected={size} observed={final["bytes"]}')
        compare_digests(digest, final['sha256'])
        save_event(stream, 'file_verified', name=name, expected_sha256=digest, **final)
    save_event(stream, 'transfer_verified', token=token)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--bound', type=Path, required=True)
    parser.add_argument('--bound-sha256', required=True)
    args = parser.parse_args()
    verify_binding(args.bound, args.bound_sha256)
    bound = json.loads(args.bound.read_text(encoding='utf-8'))
    for name in ('relay_transfer_r3.py', 'relay_io.py', 'check_relay_r3.py', 'ACCEPTANCE_PLAN_RELAY_r3.md'):
        verify_binding(HERE / name, bound[name])
    verify_binding(RULING, RULING_DIGEST)
    with LOCK.open('a+b') as lock:
        exclusive_lock(lock)
        with LEDGER.open('r+b') as ledger:
            try:
                relay(ledger, args.bound_sha256)
            except (OSError, ValueError, TransferError, subprocess.TimeoutExpired) as exc:
                save_event(ledger, 'stop', reason=str(exc))
                raise


if __name__ == '__main__':
    main()
