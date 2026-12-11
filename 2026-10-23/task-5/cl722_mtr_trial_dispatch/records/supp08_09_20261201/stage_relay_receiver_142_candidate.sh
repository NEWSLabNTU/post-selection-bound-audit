nvidia-smi -L
set -euo pipefail
date -Ins
test "$(id -u)" = 1000090
cd /tmp3/thsxw_cl722_supp06_20261129
test ! -e relay_receipt_142_candidate.py
umask 077
set -C
cat > relay_receipt_142_candidate.py <<'SUPP08_RECEIVER_SOURCE'
"""Candidate continuation receiver. Separate objects preserve the old partial transfer."""

import hashlib
import json
import os
import re
import shutil
import statistics
import sys
import time
from pathlib import Path


OLD = Path('/tmp3/thsxw_cl722_supp06_20261129')
ROOT = OLD / 'relay_supp08_v1'
TRAIN = Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json')
TIMING = Path('/tmp3/thsxw_wf/train/formal-s20261008-v1/runs/38af0583069d4375a18e7f356c61f25f/timing_rank0.jsonl')
RID = 'formal-s20261008-v1'
PID = 1040823
UID = 1000090
TIMING_ID = (2080, 147861876)
CONFIG_SHA = 'c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b'
FILES = ('0.h5', 'file_list.pkl', 'record_digests.jsonl')
CHUNK = 128 * 2**20
BLOCK = 2**20
CAP = 12 * 2**20
FLOOR = 2**20


def out(facts):
    print('SUPP08_RELAY_142', json.dumps(facts, sort_keys=True), flush=True)


def owned_process(pid):
    try:
        return Path(f'/proc/{pid}').stat().st_uid == UID
    except FileNotFoundError:
        return False


def guard_mode(record, owned):
    if record.get('config_sha256') != CONFIG_SHA or record.get('card') != 'gpu1':
        raise ValueError('The bound third-seed configuration or card changed')
    if record.get('pid') != PID:
        raise ValueError('The bound third-seed PID changed')
    if record.get('state') == 'running' and owned:
        return 'active'
    result = record.get('result') or {}
    if (record.get('state') == 'finished' and not owned and result.get('status') == 'finished'
            and result.get('exit_code') == 0 and record.get('ended')):
        return 'normal_completion'
    raise ValueError('The third seed lacks an active or normally completed binding')


def guard():
    record = json.loads(TRAIN.read_bytes())['runs'][RID]
    return guard_mode(record, owned_process(PID))


def timing(first=None):
    with TIMING.open('rb') as stream:
        info = os.fstat(stream.fileno())
        if (info.st_dev, info.st_ino) != TIMING_ID:
            raise ValueError('Bound Wayformer timing file identity changed')
        start = max(0, info.st_size - 256 * 1024) if first is None else first
        stream.seek(start)
        data = stream.read(info.st_size - start)
    end = data.rfind(b'\n') + 1
    valid = data[:end].splitlines()
    if first is None:
        valid = valid[1:][-96:]
        if len(valid) != 96:
            raise ValueError('Insufficient completed Wayformer baseline steps')
    values = [json.loads(line)['batch_s'] for line in valid]
    return {'offset': start + end, 'steps': len(values), 'median_s': statistics.median(values) if values else None}


def mark():
    return {'mode': guard(), **timing()}


def compare(before, baseline):
    mode = guard()
    current = timing(before['offset']) if before['mode'] == 'active' else {'steps': 0, 'median_s': None}
    change = current['median_s'] / baseline['median_s'] - 1 if current['steps'] else None
    return {'guard_mode': mode, 'change': change, 'during': current, 'baseline': baseline}


def read_json(path):
    if path.resolve(strict=True) != path:
        raise ValueError('A task receipt escapes the approved root')
    return json.loads(path.read_bytes())


def put(path, facts):
    with path.open('x', encoding='utf-8') as stream:
        json.dump(facts, stream, sort_keys=True)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())


def receipt(folder, name, offset):
    return folder / 'receipts' / f'{name}.{offset}.json'


def files_ok(files):
    return set(files) == set(FILES) and all(type(info['bytes']) is int and info['bytes'] > 0 and
               re.fullmatch(r'[0-9a-f]{64}', info['sha256']) for info in files.values())


def legacy_index(batch):
    if batch != 'train-s02-batch-0009':
        raise ValueError('Legacy prefix scope is batch 0009')
    old = OLD / batch
    binding = read_json(old / 'binding.json')
    prefix = sorted((read_json(path) for path in (old / 'chunks').glob('0.h5.*.json')), key=lambda r: r['offset'])
    if (not prefix or [r['offset'] for r in prefix] != list(range(0, len(prefix) * CHUNK, CHUNK)) or
            any(r['name'] != '0.h5' or r['bytes'] != CHUNK or not re.fullmatch(r'[0-9a-f]{64}', r['sha256']) for r in prefix)):
        raise ValueError('Legacy HDF5 receipts are not a bounded contiguous prefix')
    return {'files': binding['files'], 'parts': prefix}


def read_slice(stream, size, sink, cap):
    if not 0 < cap <= CAP:
        raise ValueError('Chunk rate exceeds the active transfer cap')
    digest = hashlib.sha256()
    start = time.monotonic()
    remaining = size
    while remaining:
        guard()
        data = stream.read(min(BLOCK, remaining))
        if not data:
            raise EOFError('The transfer stream ended early')
        if sink is not None and sink.write(data) != len(data):
            raise OSError('A chunk or assembled file had a short write')
        remaining -= len(data)
        digest.update(data)
        time.sleep(max(0, (size - remaining) / cap - (time.monotonic() - start)))
    return digest.hexdigest()


def old_range(batch, part, cap):
    index = legacy_index(batch)
    if part not in index['parts']:
        raise ValueError('An old prefix range lacks a certificate')
    path = OLD / batch / part['name']
    if path.resolve(strict=True) != path or path.stat().st_size != index['files'][part['name']]['bytes']:
        raise ValueError('The previous destination shape changed')
    with path.open('rb') as source:
        source.seek(part['offset'])
        actual = read_slice(source, part['bytes'], None, cap)
    if actual != part['sha256']:
        raise ValueError('The previous receiver prefix differs from its receipt')
    return actual


def open_batch(folder, config):
    if not files_ok(config['files']):
        raise ValueError('Invalid certified source file set')
    baseline = mark()
    if not folder.exists():
        if shutil.disk_usage(OLD).free < config['free_floor']:
            raise ValueError('142 lacks space for the remaining transfer plus reserve')
        ROOT.mkdir(exist_ok=True, mode=0o700)
        if ROOT.resolve(strict=True) != ROOT:
            raise ValueError('Continuation root escapes the approved tree')
        folder.mkdir(mode=0o700)
        (folder / 'receipts').mkdir(mode=0o700)
        (folder / 'streams').mkdir(mode=0o700)
        put(folder / 'binding.json', config)
    if read_json(folder / 'binding.json') != config:
        raise ValueError('Batch source or prefix binding changed')
    return {'baseline': baseline, 'received': sorted(x.name for x in (folder / 'receipts').glob('*.json')),
            'complete': (folder / 'complete.json').is_file()}


def retained(folder, name, offset):
    if name not in FILES or offset < 0 or offset % CHUNK != 0:
        raise ValueError('Unbound retained chunk range')
    fact = read_json(receipt(folder, name, offset))
    if (fact['name'], fact['offset']) != (name, offset) or not re.fullmatch(
            rf'streams/{re.escape(name)}\.{offset}\.[0-9]+\.bin', fact['physical']):
        raise ValueError('An existing receipt points outside its chunk')
    path = folder / fact['physical']
    if path.resolve(strict=True) != path or path.stat().st_size != fact['bytes']:
        raise ValueError('Existing chunk file identity changed')
    return fact, path


def receive(folder, arg):
    config = read_json(folder / 'binding.json')
    name, offset, size, cap = (arg[key] for key in ('name', 'offset', 'bytes', 'cap'))
    if (name not in FILES or offset < 0 or offset % CHUNK != 0 or
            not 0 < size == min(CHUNK, config['files'][name]['bytes'] - offset) or not 0 < cap <= CAP):
        raise ValueError('Chunk range exceeds its source or active cap')
    target_receipt = receipt(folder, name, offset)
    if target_receipt.exists() or (folder / 'complete.json').exists():
        raise ValueError('Previous chunk or whole batch already has a receipt')
    guard()
    physical = folder / 'streams' / f'{name}.{offset}.{time.time_ns()}.bin'
    with physical.open('xb') as target:
        content = read_slice(sys.stdin.buffer, size, target, cap)
        if sys.stdin.buffer.read(1):
            raise ValueError('Sender emitted excess bytes')
        target.flush()
        os.fsync(target.fileno())
    result = {**arg, 'sha256': content, 'physical': physical.relative_to(folder).as_posix()}
    put(target_receipt, result)
    return result


def verify(folder, cap, baseline):
    config = read_json(folder / 'binding.json')
    final = folder / 'complete.json'
    if final.is_file():
        return read_json(final)
    cap = min(cap, CAP)
    if not FLOOR <= cap <= CAP:
        raise ValueError('Verification rate outside the authorized envelope')
    previous = mark()
    readings = []
    prefix = {p['offset']: p for p in config['prefix']}

    def assess():
        nonlocal cap, previous
        measured = compare(previous, baseline)
        previous = mark()
        if measured['change'] is not None and measured['change'] > 0.10 and previous['mode'] == 'active':
            if cap == FLOOR:
                raise ValueError('Wayformer exceeds the active guard at the minimum verification rate')
            cap = max(FLOOR, int(cap * 0.75))
        readings.append({**measured, 'next_cap': cap})

    paths = {}
    for name, fact in config['files'].items():
        physical = folder / name
        if physical.exists():
            physical = folder / f'copy-{time.time_ns()}-{name}'
        guard()
        with physical.open('xb') as output:
            for offset in range(0, fact['bytes'], CHUNK):
                size = min(CHUNK, fact['bytes'] - offset)
                if name == '0.h5' and offset in prefix:
                    rec = prefix[offset]
                    source = OLD / 'train-s02-batch-0009' / name
                    start = offset
                else:
                    rec, source = retained(folder, name, offset)
                    start = 0
                if source.resolve(strict=True) != source or (source.stat().st_size < start + size):
                    raise ValueError('A received chunk has an unexpected file identity')
                with source.open('rb') as stream:
                    stream.seek(start)
                    actual = read_slice(stream, size, output, cap)
                if actual != rec['sha256']:
                    raise ValueError('Preserved chunk SHA-256 differs during assembly')
                if size == CHUNK:
                    assess()
            output.flush()
            os.fsync(output.fileno())
        result = hashlib.sha256()
        with physical.open('rb') as target:
            for offset in range(0, fact['bytes'], CHUNK):
                start = time.monotonic()
                amount = min(CHUNK, fact['bytes'] - offset)
                for position in range(0, amount, BLOCK):
                    guard()
                    size = min(BLOCK, amount - position)
                    data = target.read(size)
                    if len(data) != size:
                        raise ValueError('Truncated assembled file during readback')
                    result.update(data)
                    time.sleep(max(0, (position + size) / cap - (time.monotonic() - start)))
                if amount == CHUNK:
                    assess()
            if target.read(1):
                raise ValueError('Oversized assembled file during readback')
        if result.hexdigest() != fact['sha256']:
            raise ValueError('Whole-file SHA-256 mismatch: ' + name)
        paths[name] = str(physical)
    result = {'files': config['files'], 'paths': paths, 'guard': readings, 'after': mark()}
    put(final, result)
    return result


def main():
    command, batch, attempt, raw = sys.argv[1:]
    if (os.getuid() != UID or OLD.resolve(strict=True) != OLD or
            not re.fullmatch(r'train-s02-batch-00(?:09|1[0-9]|20)', batch) or attempt not in ('1', '2')):
        raise ValueError('Unbound continuation route')
    config = json.loads(raw)
    folder = ROOT / f'{batch}-a{attempt}'
    if folder.exists() and folder.resolve(strict=True) != folder:
        raise ValueError('Continuation batch escapes its task root')
    if command == 'open':
        result = open_batch(folder, config)
    elif command == 'index':
        result = legacy_index(batch)
    elif command == 'prefix':
        result = {'sha256': old_range(batch, config['part'], config['cap'])}
    elif command == 'retained':
        fact, path = retained(folder, config['name'], config['offset'])
        with path.open('rb') as stream:
            actual = read_slice(stream, fact['bytes'], None, config['cap'])
        if actual != fact['sha256']:
            raise ValueError('Retained destination chunk differs from its receipt')
        result = {'sha256': actual, 'bytes': fact['bytes']}
    elif command == 'mark':
        result = mark()
    elif command == 'during':
        result = compare(config['start'], config['baseline'])
    elif command == 'chunk':
        result = receive(folder, config)
    elif command == 'verify':
        result = verify(folder, config['cap'], config['baseline'])
    else:
        raise ValueError('Unbound continuation command')
    out(result)


if __name__ == '__main__':
    main()
SUPP08_RECEIVER_SOURCE
printf '%s  %s\n' bf8d668c03e65fa0c691bc60917b7e4c87d6273eabf7e38cde2fe0030686da6d relay_receipt_142_candidate.py | sha256sum -c -
date -Ins
