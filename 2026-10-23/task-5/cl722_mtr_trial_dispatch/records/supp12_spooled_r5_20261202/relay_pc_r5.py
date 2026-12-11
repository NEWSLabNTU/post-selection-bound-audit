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


REMOTE = '/tmp3/thsxw_cl722_supp06_20261129/relay_receipt_142_r4.py'
DOSSIER = HERE / 'relay_resume_r5_events.jsonl'
CAP = 32 * 2**20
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




def payload(content):
    row, = [l for l in content.decode('utf-8').splitlines() if l.startswith('SUPP08_RELAY_142 ')]
    return json.loads(row.partition(' ')[2])


def control(mode, batch, attempt, facts, timeout=120):
    result = subprocess.run(request(mode, batch, attempt, facts), capture_output=True, timeout=timeout)
    if result.returncode:
        raise RouteError(f'{mode} {batch} rc={result.returncode}: {result.stderr.decode(errors="replace")}')
    return payload(result.stdout)



















RECOVERY_SHA = '6244b8e0a7f16cb384c9bae20f332db1171a7cf1b0f616371819ee081c1b9dd0'
RECEIVER_SHA = 'fabce2b24b5bf2fce7158df718a9c36f897c93e4f2b2443b269a382bceae0e93'
"""The continuation keeps completed batches and the original 0012 baseline."""


"""Spool one source range locally before opening the destination SSH stream."""

def request(mode, batch, attempt, facts):
    argv = ['/usr/bin/python3', '-I', '-S', '-B', REMOTE, mode, batch, str(attempt), json.dumps(facts)]
    seconds = 420 if mode == 'chunk' else 90
    if mode == 'verify':
        plan = json.loads((HERE / 'resume_binding_r3.json').read_bytes())
        size = sum(value['bytes'] for value in plan['files'][batch].values())
        seconds = int(2 * size / FLOOR + 600)
    remote = 'timeout --signal=TERM --kill-after=5s ' + str(seconds) + 's nice -n 19 ionice -c3 ' + shlex.join(argv)
    return ssh('142', remote)


def fetch_piece(source, offset, amount):
    shell = ('timeout --signal=TERM --kill-after=5s 300s nice -n 19 ionice -c3 '
             f'dd if={shlex.quote(source)} bs=1048576 skip={offset} count={amount} '
             'iflag=skip_bytes,count_bytes,fullblock status=none')
    try:
        result = subprocess.run(ssh('243', shell), stdin=subprocess.DEVNULL, capture_output=True, timeout=340)
        data, code, error = result.stdout, result.returncode, result.stderr
    except subprocess.TimeoutExpired as exc:
        data, code, error = exc.stdout or b'', 'local_timeout', exc.stderr or b''
    if len(data) > amount:
        raise ValueError('Source range exceeded its requested byte count')
    return data, code, error


def send(batch, attempt, source, name, offset, size, cap):
    folder = HERE / 'source_cache'
    folder.mkdir(exist_ok=True)
    cache = folder / f'{batch}-{name}-{offset}.bin'
    if folder.resolve(strict=True) != folder or (cache.exists() and cache.resolve(strict=True) != cache):
        raise ValueError('Local range cache escapes this run directory')
    received = cache.stat().st_size if cache.exists() else 0
    if received > size:
        raise ValueError('Local cache exceeds the certified range length')
    failures = 0
    with cache.open('ab') as output:
        while received < size:
            amount = min(8 * 2**20, size - received)
            data, code, error = fetch_piece(source, offset + received, amount)
            if data:
                output.write(data)
                output.flush()
                os.fsync(output.fileno())
                received += len(data)
            if len(data) != amount or code != 0:
                failures += 1
                print('SUPP_R5_SOURCE_PARTIAL', json.dumps({'batch': batch, 'offset': offset,
                      'cache_bytes': received, 'expected_bytes': size, 'source_rc': code,
                      'error': error.decode(errors='replace')[-800:]}), flush=True)
                if failures >= 3:
                    raise RouteError('Source range transfer stream ended early after three partial fetches')
                time.sleep(5)
    with cache.open('rb') as stream:
        expected_digest = hashlib.sha256(stream.read()).hexdigest()
    command = {'name': name, 'offset': offset, 'bytes': size, 'cap': cap}
    began = time.monotonic()
    try:
        with cache.open('rb') as stream:
            result = subprocess.run(request('chunk', batch, attempt, command), stdin=stream,
                                    capture_output=True, timeout=450)
    except subprocess.TimeoutExpired:
        # The remote timeout ends its own process group after at most 425 s.
        time.sleep(max(0, 430 - (time.monotonic() - began)))
        raise
    if result.returncode:
        # A disconnected local SSH may return before its remote process ends.
        time.sleep(max(0, 430 - (time.monotonic() - began)))
        raise RouteError('Destination transfer stream ended early: ' + result.stderr.decode(errors='replace'))
    receipt = payload(result.stdout)
    if any(receipt[key] != value for key, value in command.items()) or receipt['sha256'] != expected_digest:
        raise ValueError('Destination range receipt differs from the local cached source bytes')
    cache.unlink()
    return receipt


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
        event(log, 'all_remaining_batches_verified', batches=[batch for batch, _ in pending])


if __name__ == '__main__':
    main()
