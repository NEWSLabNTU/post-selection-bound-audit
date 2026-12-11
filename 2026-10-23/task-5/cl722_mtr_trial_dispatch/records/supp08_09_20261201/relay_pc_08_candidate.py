"""Candidate CL722 relay with measured guard, fresh physical names, and prefix proof."""

import concurrent.futures
import hashlib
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


REMOTE = '/tmp3/thsxw_cl722_supp06_20261129/relay_receipt_142_candidate.py'
DOSSIER = HERE / 'relay_resume_candidate_events.jsonl'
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


def source_sha(source, offset, size):
    shell, timeout = sender_range(source, offset, size, FLOOR)
    pipeline = 'set -euo pipefail; ' + shell + ' | sha256sum'
    result = subprocess.run(ssh('243', 'bash --noprofile --norc -c ' + shlex.quote(pipeline)),
                            capture_output=True, timeout=timeout + 40)
    if result.returncode:
        raise RouteError(f'243 prefix rc={result.returncode}: {result.stderr.decode(errors="replace")}')
    digest, label = result.stdout.decode().split()
    if not re.fullmatch(r'[0-9a-f]{64}', digest) or label != '-':
        raise ValueError('Source prefix returned invalid SHA-256 output')
    return digest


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


def updated_cap(log, batch, attempt, cap, before, baseline):
    obs = control('during', batch, attempt, {'start': before, 'baseline': baseline})
    if obs['guard_mode'] == 'active' and obs['during']['steps'] == 0:
        time.sleep(1)
        obs = control('during', batch, attempt, {'start': before, 'baseline': baseline})
        if obs['guard_mode'] == 'active' and obs['during']['steps'] == 0:
            raise ValueError('No new Wayformer timing rows while the guard is active')
    event(log, 'guard_window', batch=batch, attempt=attempt, cap=cap, observation=obs)
    if obs['guard_mode'] == 'active' and obs['change'] is not None and obs['change'] > 0.10:
        if cap == FLOOR:
            raise ValueError('Wayformer exceeds the 10% guard at the minimum transfer rate')
        next_cap = max(FLOOR, int(cap * 0.75))
        event(log, 'cap_lowered', batch=batch, attempt=attempt, previous=cap, new=next_cap)
        return next_cap
    return cap


def original_prefix(log, batch, attempt, names, files):
    index = control('index', batch, attempt, {})
    if index['files'] != files or len(index['parts']) != 22:
        raise ValueError('The legacy 0009 prefix differs from its approved readback')
    cap = CAP
    baseline = control('mark', batch, attempt, {})
    for part in index['parts']:
        before = control('mark', batch, attempt, {})
        observed_source = source_sha(names[part['name']], part['offset'], part['bytes'])
        observed_destination = control('prefix', batch, attempt, {'part': part, 'cap': cap}, timeout=600)['sha256']
        if observed_source != observed_destination or observed_destination != part['sha256']:
            raise ValueError('Source and certified old destination prefix differ')
        event(log, 'old_prefix_matched', batch=batch, offset=part['offset'], bytes=part['bytes'], sha256=observed_source)
        cap = updated_cap(log, batch, attempt, cap, before, baseline)
    return index['parts'], cap, baseline


def retained_prefix(log, batch, attempt, sources, names, cap, baseline):
    for key in names:
        name, _, suffix = key.rpartition('.')
        name, _, offset = name.rpartition('.')
        if suffix != 'json' or name not in FILES:
            raise ValueError('Unexpected retained recipient receipt name')
        before = control('mark', batch, attempt, {})
        copied = control('retained', batch, attempt, {'name': name, 'offset': int(offset), 'cap': cap}, timeout=600)
        if copied['sha256'] != source_sha(sources[name], int(offset), copied['bytes']):
            raise ValueError('Retained recipient range differs from the sender')
        event(log, 'new_prefix_matched', batch=batch, attempt=attempt, name=name, offset=int(offset), **copied)
        cap = updated_cap(log, batch, attempt, cap, before, baseline)
    return cap


def transfer(log, batch, attempt, files, sources, prefix, cap, free_floor, initial_baseline):
    binding = {'files': files, 'prefix': prefix, 'free_floor': free_floor}
    baseline = initial_baseline
    for retry in range(4):
        try:
            previous = control('open', batch, attempt, binding)
            if baseline is None:
                baseline = previous['baseline']
            if not previous['complete']:
                existing = set(previous['received'])
                cap = retained_prefix(log, batch, attempt, sources, existing, cap, baseline)
                existing.update(f"0.h5.{part['offset']}.json" for part in prefix)
                todo = [(name, offset, min(CHUNK, files[name]['bytes'] - offset)) for name in FILES
                        for offset in range(0, files[name]['bytes'], CHUNK) if f'{name}.{offset}.json' not in existing]
                for start in range(0, len(todo), 4):
                    wave = todo[start:start + 4]
                    before = control('mark', batch, attempt, {})
                    began = time.monotonic()
                    with concurrent.futures.ThreadPoolExecutor(max_workers=len(wave)) as pool:
                        sending = [pool.submit(send, batch, attempt, sources[n], n, off, size, cap // len(wave)) for n, off, size in wave]
                        copied = [r.result() for r in sending]
                    event(log, 'wave', batch=batch, attempt=attempt, seconds=time.monotonic() - began,
                          cap=cap, chunks=copied)
                    cap = updated_cap(log, batch, attempt, cap, before, baseline)
            size = sum(f['bytes'] for f in files.values())
            checked = control('verify', batch, attempt, {'baseline': baseline, 'cap': cap}, timeout=int(2 * size / FLOOR + 600))
            if checked['files'] != files:
                raise ValueError('Destination certificate differs from the source file manifest')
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
    verify_source_pin()
    if hashlib.sha256(ORIGINAL_142.read_bytes()).hexdigest() != 'c2899cd6df9496d780e8c91f740d4ee85efb7cb357d60ac305a2e39df9d7ad6e':
        raise ValueError('142 host key file differs')
    with (OUT / 'relay_runner.lock').open('ab') as lock, DOSSIER.open('a', encoding='utf-8') as log:
        lock.seek(0)
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        products = {}
        for n in range(9, 21):
            batch = f'train-s02-batch-{n:04d}'
            certified = source_meta(batch)
            if certified is None:
                raise ValueError('Expected all 243 batches to be certified')
            products[batch] = certified
        remaining_bytes = sum(f['bytes'] for files, _ in products.values() for f in files.values())
        event(log, 'resume_start', start_cap=CAP, source_bytes=remaining_bytes, landing_free_floor=RESERVE + remaining_bytes * 2)
        for batch, (files, sources) in products.items():
            prefix, cap, baseline = original_prefix(log, batch, 1, sources, files) if batch.endswith('0009') else ([], CAP, None)
            for attempt in (1, 2):
                try:
                    transfer(log, batch, attempt, files, sources, prefix if attempt == 1 else [], cap,
                             RESERVE + remaining_bytes * 2, baseline)
                    break
                except RouteError as exc:
                    if 'Whole-file SHA-256 mismatch:' not in str(exc) or attempt == 2:
                        raise
                    event(log, 'whole_file_retry', batch=batch, attempt=attempt, cause=str(exc))
            remaining_bytes -= sum(f['bytes'] for f in files.values())
            if not batch.endswith('0020'):
                time.sleep(120)
        event(log, 'all_remaining_batches_verified', batches=list(products))


if __name__ == '__main__':
    main()
