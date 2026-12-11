"""Candidate CL722 relay with measured guard, fresh physical names, and prefix proof."""

import concurrent.futures
import hashlib
import os
import json
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path


HERE = Path(__file__).resolve().parent
TASK = HERE.parents[1]
sys.path.insert(0, str(TASK))
from supp06_relay_pc_r2 import NUPLAN_ROOT, ORIGINAL_142, OUT, source_meta, ssh, verify_source_pin


REMOTE = '/tmp3/thsxw_cl722_supp06_20261129/relay_receipt_142_r3.py'
DOSSIER = HERE / 'relay_resume_r3_events.jsonl'
CAP = 12 * 2**20
FLOOR = 2**20
CHUNK = 128 * 2**20
RESERVE = 400_000_000_000
FILES = ('0.h5', 'file_list.pkl', 'record_digests.jsonl')


class RouteError(RuntimeError):
    pass


def transient(exc):
    return isinstance(exc, subprocess.TimeoutExpired) or isinstance(exc, RouteError) and any(token in str(exc).lower()
            for token in ('connection timed out', 'connection reset', 'broken pipe', 'not responding', 'connection closed',
                          'transfer stream ended early', 'transfer timed out'))


def event(stream, label, **value):
    row = {'event': label, 'time': time.time(), **value}
    line = json.dumps(row, sort_keys=True)
    stream.write(line + '\n')
    stream.flush()
    os.fsync(stream.fileno())
    print('SUPP08_RELAY', line, flush=True)


def request(mode, batch, attempt, facts):
    argv = ['/usr/bin/python3', '-I', '-S', '-B', REMOTE, mode, batch, str(attempt), json.dumps(facts)]
    return ssh('142', 'nice -n 19 ionice -c3 ' + shlex.join(argv))


def payload(content):
    row, = [l for l in content.decode('utf-8').splitlines() if l.startswith('SUPP08_RELAY_142 ')]
    return json.loads(row.partition(' ')[2])


def control(mode, batch, attempt, facts, timeout=120):
    result = subprocess.run(request(mode, batch, attempt, facts), capture_output=True, timeout=timeout)
    if result.returncode:
        raise RouteError(f'{mode} {batch} rc={result.returncode}: {result.stderr.decode(errors="replace")}')
    return payload(result.stdout)


def sender_range(source, offset, size, cap):
    timeout = int(size / cap) + 300
    shell = (f'timeout {timeout}s nice -n 19 ionice -c3 dd if={shlex.quote(source)} bs=1048576 '
             f'skip={offset} count={size} iflag=skip_bytes,count_bytes,fullblock status=none')
    return shell, timeout




def send(batch, attempt, source, name, offset, size, cap):
    shell, timeout = sender_range(source, offset, size, cap)
    command = {'name': name, 'offset': offset, 'bytes': size, 'cap': cap}
    with subprocess.Popen(ssh('243', shell), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as donor:
        with subprocess.Popen(request('chunk', batch, attempt, command), stdin=donor.stdout, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE) as receiver:
            donor.stdout.close()
            try:
                output, error = receiver.communicate(timeout=timeout + 40)
                donor_rc = donor.wait(timeout=15)
            except subprocess.TimeoutExpired:
                receiver.terminate()
                donor.terminate()
                raise
            if donor_rc or receiver.returncode:
                raise RouteError(f'{batch}/{name}@{offset}: sender={donor_rc} receiver={receiver.returncode} '
                                 f'{error.decode(errors="replace")} {donor.stderr.read().decode(errors="replace")}')
    result = payload(output)
    if any(result[k] != v for k, v in command.items()):
        raise ValueError('Receiver did not certify the exact source range')
    return result













RECOVERY_SHA = '6244b8e0a7f16cb384c9bae20f332db1171a7cf1b0f616371819ee081c1b9dd0'
RECEIVER_SHA = '69bcc30f60cf838aa8cdedced6278511bd87410271fb555a56ccef329f45792f'
"""The continuation keeps completed batches and the original 0012 baseline."""


def transfer(log, batch, attempt, files, sources, remaining):
    binding = {'files': files, 'prefix': [], 'free_floor': RESERVE + 2 * remaining}
    for retry in range(4):
        try:
            before = control('open', batch, attempt, binding)
            if before['complete']:
                return
            baseline = before['baseline']
            existing = set(before['received'])
            for name in FILES:
                for offset in range(0, files[name]['bytes'], CHUNK):
                    if f'{name}.{offset}.json' in existing:
                        continue
                    size = min(CHUNK, files[name]['bytes'] - offset)
                    began = time.monotonic()
                    received = send(batch, attempt, sources[name], name, offset, size, CAP)
                    event(log, 'range_received', batch=batch, attempt=attempt, seconds=time.monotonic() - began,
                          aggregate_cap=CAP, chunk=received, guard_mode='normal_completion')
            checked = control('verify', batch, attempt, {'baseline': baseline, 'cap': CAP},
                              timeout=int(2 * sum(f['bytes'] for f in files.values()) / FLOOR + 600))
            if checked['files'] != files:
                raise ValueError('Destination certificate differs from the source manifest')
            event(log, 'batch_verified', batch=batch, attempt=attempt, certificate=checked)
            return
        except (RouteError, subprocess.TimeoutExpired) as exc:
            if retry >= 3 or not transient(exc):
                raise
            event(log, 'transport_retry', batch=batch, attempt=attempt, retry=retry + 1, cause=str(exc))
            time.sleep(45)


def main():
    if sys.platform != 'win32':
        raise ValueError('Expected the established Windows relay host')
    import msvcrt

    plan_raw = (HERE / 'resume_binding_r3.json').read_bytes()
    if hashlib.sha256(plan_raw).hexdigest() != RECOVERY_SHA:
        raise ValueError('Recovery input changed')
    plan = json.loads(plan_raw)
    verify_source_pin()
    if hashlib.sha256(ORIGINAL_142.read_bytes()).hexdigest() != 'c2899cd6df9496d780e8c91f740d4ee85efb7cb357d60ac305a2e39df9d7ad6e':
        raise ValueError('142 host-key binding changed')
    with (OUT / 'relay_runner.lock').open('ab') as lock, DOSSIER.open('a', encoding='utf-8') as log:
        lock.seek(0)
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        identity = control('identity', 'train-s02-batch-0012', 1, {})
        event(log, 'receiver_identity', **identity)
        if identity != {'receiver_sha256': RECEIVER_SHA, 'recovery_sha256': RECOVERY_SHA, 'mode': 'normal_completion'}:
            raise ValueError('Resume requires the bound receiver and normal training completion')
        pending = []
        for batch, expected in plan['files'].items():
            landed = control('completed', batch, 1, {})
            if landed is not None:
                if landed['files'] != expected:
                    raise ValueError('A completed batch differs from its bound source')
                event(log, 'existing_batch_verified', batch=batch, certificate=landed)
            else:
                if int(batch[-4:]) < 12:
                    raise ValueError('A previously accepted batch lost its completion')
                certified = source_meta(batch)
                if certified is None or certified[0] != expected:
                    raise ValueError('243 source certificate differs from the recovery manifest')
                pending.append((batch, certified))
        remaining = sum(f['bytes'] for _, (files, _) in pending for f in files.values())
        for batch, (files, sources) in pending:
            for attempt in (1, 2):
                try:
                    transfer(log, batch, attempt, files, sources, remaining)
                    break
                except RouteError as exc:
                    if 'Whole-file SHA-256 mismatch:' not in str(exc) or attempt == 2:
                        raise
                    event(log, 'whole_file_retry', batch=batch, attempt=attempt, cause=str(exc))
            remaining -= sum(f['bytes'] for f in files.values())
            time.sleep(120)
        event(log, 'all_remaining_batches_verified', batches=[batch for batch, _ in pending])


if __name__ == '__main__':
    main()
