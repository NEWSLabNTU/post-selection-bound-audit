"""Candidate continuation receiver. Separate objects preserve the old partial transfer."""

import hashlib
import math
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




def mark():
    return {'mode': guard(), **timing()}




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
        require_normal_completion()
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







"""Durable window evidence. The original baseline and +10% criterion persist."""


def timing(first=None):
    with TIMING.open('rb') as stream:
        info = os.fstat(stream.fileno())
        if (info.st_dev, info.st_ino) != TIMING_ID or info.st_uid != UID:
            raise ValueError('Bound timing file identity changed')
        start = max(0, info.st_size - 256 * 1024) if first is None else first
        if start < 0 or start > info.st_size:
            raise ValueError('Timing append offset is invalid')
        stream.seek(start)
        data = stream.read(info.st_size - start)
    end = data.rfind(b'\n') + 1
    lines = data[:end].splitlines(keepends=True)
    if first is None:
        lines = lines[1:][-96:]
        if len(lines) != 96:
            raise ValueError('Insufficient completed Wayformer steps')
        start = info.st_size - len(data) + end - sum(map(len, lines))
    values = [json.loads(line)['batch_s'] for line in lines]
    if any(type(value) not in (int, float) or not math.isfinite(value) or value <= 0 for value in values):
        raise ValueError('Invalid Wayformer step duration')
    return {'start_offset': start, 'offset': info.st_size - len(data) + end, 'steps': len(values),
            'median_s': statistics.median(values) if values else None,
            'timing_path': str(TIMING), 'timing_identity': list(TIMING_ID)}


def guard_decision(observation, cap):
    if observation['guard_mode'] == 'normal_completion':
        return 'normal_completion', cap
    if observation['during']['steps'] == 0:
        return 'stop_no_new_steps', cap
    if observation['change'] > 0.10:
        if cap == FLOOR:
            return 'stop_floor_exceeded', cap
        return 'lower_cap', max(FLOOR, int(cap * 0.75))
    return 'continue', cap


def compare(before, baseline):
    mode = guard()
    current = timing(before['offset'])
    change = current['median_s'] / baseline['median_s'] - 1 if current['steps'] else None
    return {'guard_mode': mode, 'change': change, 'during': current, 'baseline': baseline}


class GuardWindow:
    def __init__(self, folder, baseline, cap, phase):
        self.folder = folder
        self.baseline = baseline
        self.cap = cap
        self.phase = phase
        self.previous = mark()
        self.started = time.monotonic()
        self.rows = []

    def assess(self, filename, start, end):
        row = {'at': time.time(), 'request_pid': os.getpid(), 'phase': self.phase,
               'file': filename, 'file_start_offset': start, 'file_end_offset': end,
               'baseline_source': (recovery()['original_baseline_source'] if self.folder.name.startswith('train-s02-batch-0012-')
                                   else {'kind': 'normal_completion_mark', 'batch': self.folder.name}),
               'baseline': self.baseline,
               'timing_path': str(TIMING), 'timing_identity': list(TIMING_ID),
               'before': self.previous, 'current_cap_bytes_per_second': self.cap,
               'elapsed_s': time.monotonic() - self.started}
        error = None
        try:
            row['observation'] = compare(self.previous, self.baseline)
            decision, next_cap = guard_decision(row['observation'], self.cap)
            row.update(decision=decision, next_cap_bytes_per_second=next_cap)
        except (ValueError, OSError, KeyError) as exc:
            error = exc
            row.update(decision='stop_observation_refused', error=str(exc), next_cap_bytes_per_second=self.cap)
        with (self.folder / 'guard_windows_r3.jsonl').open('ab') as stream:
            stream.write((json.dumps(row, sort_keys=True) + '\n').encode())
            stream.flush()
            os.fsync(stream.fileno())
        self.rows.append(row)
        if error is not None:
            raise error
        if row['decision'].startswith('stop_'):
            raise ValueError(row['decision'])
        self.cap = row['next_cap_bytes_per_second']
        self.previous = {'mode': row['observation']['guard_mode'], **row['observation']['during']}
        self.started = time.monotonic()
        return self.cap

RECOVERY_SHA = '6244b8e0a7f16cb384c9bae20f332db1171a7cf1b0f616371819ee081c1b9dd0'
"""Resume only after the bound seed's recorded normal completion."""

RESERVE = 400_000_000_000
RECOVERY = OLD / 'resume_binding_r3.json'


def recovery():
    raw = RECOVERY.read_bytes()
    if RECOVERY.resolve(strict=True) != RECOVERY or hashlib.sha256(raw).hexdigest() != RECOVERY_SHA:
        raise ValueError('Recovery manifest identity changed')
    return json.loads(raw)


def require_normal_completion():
    if guard() != 'normal_completion':
        raise ValueError('Supplement 11 keeps relay paused while the bound seed is active')


def batch_folder(batch, attempt):
    if not re.fullmatch(r'train-s02-batch-00(?:1[2-9]|20)', batch) or attempt not in ('1', '2'):
        raise ValueError('Resume scope starts at batch 0012')
    folder = ROOT / f'{batch}-a{attempt}'
    if folder.exists() and folder.resolve(strict=True) != folder:
        raise ValueError('Resume folder escapes the task root')
    return folder


def completed(batch):
    plan = recovery()
    expected = plan['files'][batch]
    if batch in plan['verified']:
        item = plan['verified'][batch]
        path = Path(item['receipt'])
        raw = path.read_bytes()
        if path.resolve(strict=True) != path or hashlib.sha256(raw).hexdigest() != item['receipt_sha256']:
            raise ValueError('Previously completed batch receipt changed')
        doc = json.loads(raw)
        paths = item['paths']
    else:
        candidates = [batch_folder(batch, str(a)) / 'complete.json' for a in (1, 2)]
        matches = [path for path in candidates if path.is_file()]
        if not matches:
            return None
        if len(matches) != 1:
            raise ValueError('Batch completion is ambiguous')
        doc = read_json(matches[0])
        paths = doc['paths']
    if doc['files'] != expected or set(paths) != set(FILES):
        raise ValueError('Completed batch differs from the source manifest')
    for name, value in paths.items():
        path = Path(value)
        if path.resolve(strict=True) != path or path.stat().st_size != expected[name]['bytes']:
            raise ValueError('Completed output path or size changed')
    return {**doc, 'paths': paths}


def space_check():
    plan = recovery()
    pending = [batch for batch in plan['files'] if batch not in plan['verified'] and completed(batch) is None]
    assembly = sum(info['bytes'] for batch in pending for info in plan['files'][batch].values())
    missing = 0
    retained_bytes = 0
    residual_bytes = 0
    for batch in pending:
        folder = batch_folder(batch, '1')
        for name, fact in plan['files'][batch].items():
            for offset in range(0, fact['bytes'], CHUNK):
                size = min(CHUNK, fact['bytes'] - offset)
                if receipt(folder, name, offset).is_file():
                    rec, _ = retained(folder, name, offset)
                    if rec['bytes'] != size:
                        raise ValueError('Retained range length changed')
                else:
                    missing += size
        for attempt in ('1', '2'):
            current = batch_folder(batch, attempt)
            if not current.exists():
                continue
            for stream in (current / 'streams').iterdir():
                if stream.resolve(strict=True) != stream or not stream.is_file():
                    raise ValueError('Unexpected range object identity')
                retained_bytes += stream.stat().st_size
            for path in current.iterdir():
                if re.fullmatch(r'(?:copy-[0-9]+-)?(?:0\.h5|file_list\.pkl|record_digests\.jsonl)', path.name):
                    if path.resolve(strict=True) != path:
                        raise ValueError('Residual output escapes the task root')
                    residual_bytes += path.stat().st_size
    free = shutil.disk_usage(OLD).free
    # Existing bytes consume current disk space. New demand includes missing
    # ranges and two fresh assembly copies for the single whole-file retry.
    required_free = RESERVE + missing + 2 * assembly
    result = {'free_bytes': free, 'retained_range_bytes': retained_bytes, 'residual_assembly_bytes': residual_bytes,
              'missing_range_bytes': missing, 'remaining_output_bytes': assembly,
              'required_free_bytes': required_free,
              'required_total_capacity': retained_bytes + residual_bytes + required_free,
              'available_total_capacity': retained_bytes + residual_bytes + free}
    if free < required_free:
        raise ValueError('142 lacks space for retained objects, residuals and fresh outputs plus reserve')
    return result


def open_batch(folder, config):
    require_normal_completion()
    plan = recovery()
    batch = folder.name.rsplit('-a', 1)[0]
    if config['files'] != plan['files'][batch] or config['prefix']:
        raise ValueError('Resume input differs from the bound source manifest')
    capacity = space_check()
    if not folder.exists():
        ROOT.mkdir(exist_ok=True, mode=0o700)
        folder.mkdir(mode=0o700)
        (folder / 'receipts').mkdir(mode=0o700)
        (folder / 'streams').mkdir(mode=0o700)
        put(folder / 'binding.json', config)
    if read_json(folder / 'binding.json') != config:
        raise ValueError('Existing source binding differs')
    baseline = plan['original_baseline'] if batch.endswith('0012') else mark()
    return {'baseline': baseline, 'received': sorted(path.name for path in (folder / 'receipts').glob('*.json')),
            'complete': completed(batch) is not None, 'space': capacity}


def verify(folder, cap, baseline):
    require_normal_completion()
    space_check()
    config = read_json(folder / 'binding.json')
    batch = folder.name.rsplit('-a', 1)[0]
    if batch.endswith('0012') and baseline != recovery()['original_baseline']:
        raise ValueError('The original batch 0012 baseline changed')
    if (folder / 'complete.json').is_file():
        return read_json(folder / 'complete.json')
    if not FLOOR <= cap <= CAP:
        raise ValueError('Verification rate is outside its authorized envelope')
    paths = {}
    readings = []
    for name, fact in config['files'].items():
        physical = folder / name
        if physical.exists():
            physical = folder / f'copy-{time.time_ns()}-{name}'
        window = GuardWindow(folder, baseline, cap, 'assembly')
        with physical.open('xb') as output:
            for offset in range(0, fact['bytes'], CHUNK):
                require_normal_completion()
                size = min(CHUNK, fact['bytes'] - offset)
                rec, path = retained(folder, name, offset)
                if rec['bytes'] != size:
                    raise ValueError('Retained chunk length differs from the source manifest')
                with path.open('rb') as source:
                    actual = read_slice(source, size, output, cap)
                if actual != rec['sha256']:
                    raise ValueError('Retained chunk SHA-256 differs during assembly')
                cap = window.assess(name, offset, offset + size)
            output.flush()
            os.fsync(output.fileno())
        readings.extend(window.rows)
        window = GuardWindow(folder, baseline, cap, 'readback')
        digest = hashlib.sha256()
        with physical.open('rb') as stream:
            for offset in range(0, fact['bytes'], CHUNK):
                size = min(CHUNK, fact['bytes'] - offset)
                require_normal_completion()
                start = time.monotonic()
                for position in range(0, size, BLOCK):
                    require_normal_completion()
                    data = stream.read(min(BLOCK, size - position))
                    if len(data) != min(BLOCK, size - position):
                        raise ValueError('Assembled file is truncated')
                    digest.update(data)
                    time.sleep(max(0, (position + len(data)) / cap - (time.monotonic() - start)))
                cap = window.assess(name, offset, offset + size)
            if stream.read(1):
                raise ValueError('Assembled file has extra bytes')
        readings.extend(window.rows)
        if digest.hexdigest() != fact['sha256']:
            raise ValueError('Whole-file SHA-256 mismatch: ' + name)
        paths[name] = str(physical)
    result = {'files': config['files'], 'paths': paths, 'guard': readings, 'after': mark()}
    put(folder / 'complete.json', result)
    return result


def main():
    import fcntl

    command, batch, attempt, raw = sys.argv[1:]
    if os.getuid() != UID or OLD.resolve(strict=True) != OLD:
        raise ValueError('Receiver host/account scope differs')
    facts = json.loads(raw)
    if command == 'identity':
        out({'receiver_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             'recovery_sha256': RECOVERY_SHA, 'mode': guard()})
        return
    if command == 'completed':
        if batch not in recovery()['files']:
            raise ValueError('Unknown batch')
        out(completed(batch))
        return
    folder = batch_folder(batch, attempt)
    if command == 'mark':
        out(mark())
        return
    require_normal_completion()
    with (OLD / 'relay_operation_r3.lock').open('ab') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        space_check()
        if command == 'open':
            result = open_batch(folder, facts)
        elif command == 'chunk':
            result = receive(folder, facts)
        elif command == 'verify':
            result = verify(folder, facts['cap'], facts['baseline'])
        else:
            raise ValueError('Unsupported resume command')
        out(result)

if __name__ == '__main__':
    main()
