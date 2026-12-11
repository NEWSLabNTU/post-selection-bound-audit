"""Resume the CL722 relay after the 142 drop, retaining every certified chunk."""
import argparse
import hashlib
import json
import subprocess
import threading
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

import relay_transfer_r3 as wire


HERE = Path(__file__).resolve().parent
RULING = HERE / 'RULING_CL722_RELAY_RESUME_AFTER_142_DROP.md'
RULING_SHA256 = 'e740e2b44eeb2b2ca52d3fc61cfcaea9a2f2ab07f8c95241ce379a652650fa66'
STOPPED_LEDGER_SHA256 = '49575b66ec30e77aed38d76ff27b22c5645f03ad019f9c1b94f8de4685f5d918'
READBACK = HERE / 'relay_readback_142.sh'
OFFSET = 13153337344
H5_INODE = 67174762
TOKEN = 'ee03feda7b3d4f06a64baf2f3703c0bb'
SEED = {'run_identity': 'formal-s20261008-v1', 'pid': 1040823, 'state': 'running',
        'card': 'gpu1', 'process_live': True}
BUDGET_S = 5 * 60 * 60
BACKOFF_S = (10, 20, 40, 60)
EVENT = 'continuation_r4_authorized'


class Budget:
    def __init__(self, deadline):
        self.deadline = deadline
        self.monotonic_deadline = time.monotonic() + max(0.0, deadline - time.time())

    def remaining(self):
        left = min(self.deadline - time.time(), self.monotonic_deadline - time.monotonic())
        if left <= 0:
            raise wire.TransferError('absolute five-hour relay continuation limit reached')
        return left

    def pause(self, seconds):
        time.sleep(min(seconds, self.remaining()))
        self.remaining()


def connection_error(error):
    excerpt = str(error).lower()
    trust_indicators = ('host key', 'remote host identification', 'permission denied', 'authentication')
    return (isinstance(error, wire.TransferError) and error.retryable
            and not any(text in excerpt for text in trust_indicators))


def run_ssh(argv, budget, cap, input_bytes=None):
    try:
        return subprocess.run(argv, input=input_bytes, stdin=subprocess.DEVNULL if input_bytes is None else None,
                              capture_output=True, timeout=min(cap, budget.remaining()))
    except subprocess.TimeoutExpired:
        budget.remaining()
        raise


def validate_readback(observed, certified, products, attempts, identities):
    current = {key: observed.get(key) for key in SEED}
    if current != SEED:
        raise wire.TransferError(f'Wayformer prior run expected={SEED} observed={current}')
    if observed.get('task_root_canonical') is not True or observed.get('token') != TOKEN:
        raise wire.TransferError('142 task root or ledger ownership token differs')
    for name in wire.NAMES:
        paths = observed['files'][name]
        destination, anchor = paths['destination'], paths['anchor']
        if name == 'file_list.pkl' and destination is None and anchor is None:
            if certified[name] or name in identities:
                raise wire.TransferError(f'previously observed transfer-owned path disappeared: {name}')
            continue
        if not destination or not anchor or destination != anchor or not destination['regular'] or destination['links'] != 2:
            raise wire.TransferError(f'142 destination ownership facts differ for {name}: {paths}')
        identity = (destination['device'], destination['inode'])
        if name == '0.h5' and identity[1] != H5_INODE:
            raise wire.TransferError(f'0.h5 inode expected={H5_INODE} observed={identity[1]}')
        if name == 'file_list.pkl' and not any(file == name for file, _ in attempts):
            raise wire.TransferError('file_list.pkl exists before a receiver attempt was recorded')
        if name in identities and identities[name] != identity:
            raise wire.TransferError(f'142 destination device or inode changed for {name}')
        minimum, maximum = certified[name], products[name][0]
        if not minimum <= destination['bytes'] <= maximum:
            raise wire.TransferError(f'{name} size expected within [{minimum}, {maximum}] observed={destination["bytes"]}')
        identities[name] = identity


def readback_142(budget):
    argv = wire.command('destination', 'inspect', '0.h5', TOKEN, 0, 0)
    argv[-1] = 'bash --noprofile --norc -s'
    result = run_ssh(argv, budget, 45, READBACK.read_bytes())
    if result.returncode:
        wire.parse_endpoint(result.returncode, result.stderr, '142 readback')
    marker = 'RELAY_READBACK '
    raw = result.stdout.decode('utf-8', errors='strict')
    rows = [json.loads(line[len(marker):]) for line in raw.splitlines() if line.startswith(marker)]
    if len(rows) != 1:
        raise wire.TransferError(f'142 readback expected one identity record, observed={len(rows)} stdout={raw!r}')
    return rows[0]


def close_owned_clients(clients):
    for child in clients:
        if child.poll() is None:
            try:
                child.terminate()
            except ProcessLookupError:
                pass


def copy_chunk(name, offset, size, budget):
    wire.verify_source_pin()
    source = wire.command('source', 'source', name, TOKEN, offset, size)
    destination = wire.command('destination', 'receive', name, TOKEN, offset, size)
    local = hashlib.sha256()
    moved = 0
    budget.remaining()
    with subprocess.Popen(destination, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE) as writer:
        with subprocess.Popen(source, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as reader:
            delay = max(0.0, min(budget.deadline - time.time(), budget.monotonic_deadline - time.monotonic()))
            deadline = threading.Timer(delay, close_owned_clients, args=((reader, writer),))
            deadline.start()
            try:
                try:
                    while payload := reader.stdout.read(wire.BLOCK):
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
            finally:
                deadline.cancel()
                deadline.join()
    budget.remaining()
    for rc, raw, side in ((source_rc, source_log, 'SOURCE'), (writer_rc, writer_log, 'DESTINATION')):
        if rc and any(text in raw.lower() for text in (b'host key', b'remote host identification')):
            raise wire.TransferError(f'{side} host identity check failed: {raw.decode(errors="replace")}')
    for rc, raw, side in ((source_rc, source_log, 'SOURCE'), (writer_rc, writer_log, 'DESTINATION')):
        if rc == 255:
            wire.parse_endpoint(rc, raw, side)
    sent = wire.parse_endpoint(source_rc, source_log, 'SOURCE')
    received = wire.parse_endpoint(writer_rc, writer_log, 'DESTINATION')
    for proof in (sent, received):
        if proof['offset'] != offset or proof['bytes'] != size or moved != size:
            raise wire.TransferError(f'chunk expected size/offset={size}/{offset} observed bytes={moved} proof={proof}')
    wire.compare_digests(sent['sha256'], local.hexdigest(), received['sha256'])
    return {**received, 'source_sha256': sent['sha256'], 'relay_sha256': local.hexdigest(),
            'source_command_sha256': wire.sha(source[-1].encode()),
            'destination_command_sha256': wire.sha(destination[-1].encode())}


def certify_file(name, size, expected, budget):
    argv = wire.command('destination', 'full', name, TOKEN, 0, size)
    result = run_ssh(argv, budget, 1320)
    proof = wire.parse_endpoint(result.returncode, result.stderr, 'FULL')
    if proof['bytes'] != size:
        raise wire.TransferError(f'whole {name} size expected={size} observed={proof["bytes"]}')
    wire.compare_digests(expected, proof['sha256'])
    return proof


def start_or_resume(stream, rows, binding):
    ledger = [row for row in rows if row['event'] == EVENT]
    fields = {'binding': binding, 'ruling_sha256': RULING_SHA256, 'script_sha256': wire.sha(Path(__file__).read_bytes()),
              'prior_ledger_sha256': STOPPED_LEDGER_SHA256, 'max_wall_seconds': BUDGET_S,
              'deadline_basis': '17,873,739,500 bytes pending at prior median 2.03 MiB/s, plus hashes and reconnection headroom',
              'backoff_seconds': list(BACKOFF_S)}
    if len(ledger) == 1:
        entry = ledger[0]
        if any(entry.get(key) != value for key, value in fields.items()):
            raise wire.TransferError('r4 authorization differs from its original binding')
        if any(row['event'] == 'stop' for row in rows[rows.index(entry) + 1:]):
            raise wire.TransferError('r4 ledger already has a new terminal stop')
        return Budget(entry['deadline_epoch'])
    if ledger or wire.sha(wire.LEDGER.read_bytes()) != STOPPED_LEDGER_SHA256:
        raise wire.TransferError('stopped ledger SHA-256 does not match the supplied drop ruling')
    if rows[-1].get('reason') != f'chunk retry bound exhausted for 0.h5 at {OFFSET}':
        raise wire.TransferError('stopped offset differs from the drop ruling')
    deadline = time.time() + BUDGET_S
    wire.save_event(stream, EVENT, **fields, start_offset=OFFSET, deadline_epoch=deadline,
                    deadline_local=datetime.fromtimestamp(deadline).astimezone().isoformat(timespec='seconds'))
    return Budget(deadline)


def recover(stream, budget, certified, products, attempts, identities, reason):
    trial = 0
    while True:
        budget.remaining()
        try:
            observed = readback_142(budget)
            validate_readback(observed, certified, products, attempts, identities)
        except wire.TransferError as error:
            if not connection_error(error):
                raise
            delay = BACKOFF_S[min(trial, len(BACKOFF_S) - 1)]
            wire.save_event(stream, 'readback_connection_wait', delay_seconds=delay, reason=str(error))
            budget.pause(delay)
            trial += 1
        else:
            wire.save_event(stream, 'resumption_readback_verified', reason=reason,
                            certified_prefix_bytes=certified, observed=observed)
            return


def transfer(stream, binding):
    rows = wire.read_events(stream)
    plan = rows[0]
    if plan['event'] != 'plan' or plan['token'] != TOKEN or plan['chunk_bytes'] != wire.CHUNK:
        raise wire.TransferError('original ledger ownership or chunk geometry changed')
    build = json.loads(wire.RECEIPT.read_text(encoding='utf-8'))
    products = plan['products']
    if products != {'0.h5': [build['h5_bytes'], build['h5_sha256']],
                    'file_list.pkl': [8641290, build['file_list_sha256']]}:
        raise wire.TransferError('original ledger product binding differs from the Stage A receipt')
    certified = dict.fromkeys(wire.NAMES, 0)
    identities = {}
    finished = set()
    for row in rows:
        name = row.get('name')
        if row['event'] == 'chunk_verified':
            offset = certified[name]
            if offset != row['offset'] or row['bytes'] != min(wire.CHUNK, products[name][0] - offset):
                raise wire.TransferError(f'noncontiguous certified prefix for {name} at {offset}')
            wire.compare_digests(row['source_sha256'], row['relay_sha256'], row['sha256'])
            certified[name] += row['bytes']
        elif row['event'] == 'resumption_readback_verified':
            for item, facts in row['observed']['files'].items():
                destination = facts['destination']
                if destination:
                    identities[item] = (destination['device'], destination['inode'])
        elif row['event'] == 'file_verified':
            size, expected = products[name]
            wire.compare_digests(expected, row['sha256'])
            if row['bytes'] != size or certified[name] != size:
                raise wire.TransferError(f'inconsistent whole-file receipt for {name}')
            finished.add(name)
    if certified['0.h5'] < OFFSET:
        raise wire.TransferError('original 49 certified chunks are missing')
    attempts = Counter((row['name'], row['offset']) for row in rows if row['event'] == 'chunk_attempt')
    budget = start_or_resume(stream, rows, binding)
    recover(stream, budget, certified, products, attempts, identities, 'authorized continuation')
    delay_index = 0
    for name, (size, expected) in products.items():
        if name in finished:
            continue
        while True:
            budget.remaining()
            offset = certified[name]
            try:
                if offset < size:
                    key = name, offset
                    attempts[key] += 1
                    wire.save_event(stream, 'chunk_attempt', name=name, offset=offset, attempt=attempts[key])
                    proof = copy_chunk(name, offset, min(wire.CHUNK, size - offset), budget)
                    wire.save_event(stream, 'chunk_verified', name=name, attempt=attempts[key], **proof)
                    certified[name] += proof['bytes']
                else:
                    proof = certify_file(name, size, expected, budget)
                    wire.save_event(stream, 'file_verified', name=name, expected_sha256=expected, **proof)
                    break
                delay_index = 0
            except wire.TransferError as error:
                retryable = connection_error(error)
                wire.save_event(stream, 'chunk_error' if offset < size else 'whole_readback_error', name=name,
                                offset=offset, retryable=retryable, reason=str(error))
                if not retryable:
                    raise
                delay = BACKOFF_S[min(delay_index, len(BACKOFF_S) - 1)]
                delay_index += 1
                wire.save_event(stream, 'connection_wait', name=name, offset=offset, delay_seconds=delay)
                budget.pause(delay)
                recover(stream, budget, certified, products, attempts, identities, str(error))
    wire.save_event(stream, 'transfer_verified', token=TOKEN)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--bound', type=Path, required=True)
    parser.add_argument('--bound-sha256', required=True)
    args = parser.parse_args()
    wire.verify_binding(args.bound, args.bound_sha256)
    bound = json.loads(args.bound.read_text(encoding='utf-8'))
    for name in ('relay_transfer_r4.py', 'relay_transfer_r3.py', 'relay_io.py', 'relay_readback_142.sh',
                 'check_relay_r4.py', 'ACCEPTANCE_PLAN_RELAY_r4.md', 'RELAY_R4_REASON.md'):
        wire.verify_binding(HERE / name, bound[name])
    wire.verify_binding(RULING, RULING_SHA256)
    with wire.LOCK.open('a+b') as lock:
        wire.exclusive_lock(lock)
        with wire.LEDGER.open('r+b') as ledger:
            try:
                transfer(ledger, args.bound_sha256)
            except (OSError, ValueError, KeyError, wire.TransferError, subprocess.TimeoutExpired) as error:
                wire.save_event(ledger, 'stop', reason=str(error))
                raise


if __name__ == '__main__':
    main()
