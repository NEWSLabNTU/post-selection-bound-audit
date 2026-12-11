set -euo pipefail
nvidia-smi -L
date -Ins
umask 077
test ! -e /tmp3/thsxw_cl722_supp06_20261129
mkdir -m 700 /tmp3/thsxw_cl722_supp06_20261129
cd /tmp3/thsxw_cl722_supp06_20261129
set -C
cat > supp06_relay_142.py <<'SUPP06_RELAY_RECEIVER'
"""Bound 142 receiving endpoint and read-only Wayformer timing observations."""

import hashlib
import json
import os
import re
import shutil
import sys
import time
from pathlib import Path


ROOT = Path('/tmp3/thsxw_cl722_supp06_20261129')
TRIAL = Path('/tmp3/thsxw_cl722_mtr_trial_20261128')
PLAN_SHA = 'b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc'
FILES = ('0.h5', 'file_list.pkl', 'record_digests.jsonl')
CHUNK = 128 * 2**20
MIN_BASELINE_STEPS = 96
BLOCK = 2**20


def out(value):
    print('SUPP06_RELAY_142', json.dumps(value, sort_keys=True), flush=True)


def put(path, value):
    with path.open('x', encoding='utf-8') as f:
        json.dump(value, f, sort_keys=True)
        f.write('\n')
        f.flush()
        os.fsync(f.fileno())


def wf():
    sys.path.insert(0, str(TRIAL))
    from timing_windows import snapshot
    from trial_guard import active_wayformer, read_bound
    w = Path(read_bound(TRIAL / 'trial_input_plan.json', PLAN_SHA)['wayformer_timing_path'])
    return active_wayformer(), w, snapshot(w)


def preceding(path, mark, floor):
    from phase_c_windows import bounded_previous
    from timing_windows import statistics_by_field
    with path.open('rb') as stream:
        records, _ = bounded_previous(stream, floor, mark['offset'], MIN_BASELINE_STEPS)
    if len(records) != MIN_BASELINE_STEPS:
        raise ValueError('Insufficient clean Wayformer baseline rows before transfer')
    return statistics_by_field(records, True)


def ranged(path, first, last):
    from timing_windows import statistics_by_field
    if any(first[k] != last[k] for k in ('device', 'inode')) or first['offset'] > last['offset']:
        raise ValueError('Wayformer timing file identity or offset changed')
    with path.open('rb') as stream:
        live = os.fstat(stream.fileno())
        if (live.st_dev, live.st_ino) != (first['device'], first['inode']):
            raise ValueError('Unexpected formal timing file')
        stream.seek(first['offset'])
        raw = stream.read(last['offset'] - first['offset'])
    return statistics_by_field(raw.splitlines(), True)


def open_batch(folder, files):
    if tuple(sorted(files)) != tuple(sorted(FILES)):
        raise ValueError('Wrong relay file set')
    for name in FILES:
        if (type(files[name]['bytes']) is not int or files[name]['bytes'] <= 0
                or not re.fullmatch(r'[0-9a-f]{64}', files[name]['sha256'])):
            raise ValueError('Malformed file identity for relay')
    identity, path, mark = wf()
    if not folder.exists():
        if shutil.disk_usage(ROOT).free < sum(r['bytes'] for r in files.values()) + 400_000_000_000:
            raise ValueError('142 lacks the transfer reserve')
        floors = []
        for done in ROOT.glob('train-s02-batch-*/complete.json'):
            previous = json.loads(done.read_bytes())['after']
            if any(previous[k] != mark[k] for k in ('device', 'inode')):
                raise ValueError('Formal timing file changed since previous relay')
            floors.append(previous['offset'])
        baseline = preceding(path, mark, max(floors, default=0))
        folder.mkdir(mode=0o700)
        (folder / 'chunks').mkdir(mode=0o700)
        bindings = {'files': files, 'formal': identity, 'baseline': baseline, 'before': mark}
        for name in FILES:
            with (folder / name).open('xb') as data:
                data.truncate(files[name]['bytes'])
        put(folder / 'binding.json', bindings)
    bindings = json.loads((folder / 'binding.json').read_bytes())
    if bindings['files'] != files or bindings['formal'] != identity or folder.resolve(strict=True) != folder:
        raise ValueError('Previous receiver binding differs or the formal run changed')
    out({**bindings, 'current': mark, 'present_chunks': sorted(r.name for r in (folder / 'chunks').glob('*.json')),
         'already_complete': (folder / 'complete.json').is_file()})


def bound_state(folder):
    binding = json.loads((folder / 'binding.json').read_bytes())
    identity, path, mark = wf()
    if binding['formal'] != identity:
        raise ValueError('Formal Wayformer identity changed during relay')
    return binding, path, mark


def receive(folder, spec):
    binding, _, _ = bound_state(folder)
    name, start, nbytes, cap = (spec[k] for k in ('name', 'offset', 'bytes', 'cap'))
    if name not in FILES or start < 0 or start % CHUNK or not 0 < cap <= 16 * 2**20:
        raise ValueError('Relay chunk is outside the bound file or I/O cap')
    size = binding['files'][name]['bytes']
    if nbytes != min(CHUNK, size - start) or nbytes <= 0 or (folder / 'complete.json').exists():
        raise ValueError('Relay chunk length differs or the product is sealed complete')
    receipt = folder / 'chunks' / f'{name}.{start}.json'
    if receipt.exists():
        raise ValueError('Chunk already has a receipt')
    from trial_guard import active_wayformer
    fd = os.open(folder / name, os.O_WRONLY | os.O_NOFOLLOW)
    try:
        if os.fstat(fd).st_size != size:
            raise ValueError('Receiver file size differs')
        h = hashlib.sha256()
        elapsed_at = time.monotonic()
        count = 0
        while count < nbytes:
            if active_wayformer() != binding['formal']:
                raise ValueError('Formal identity changed during chunk write')
            data = sys.stdin.buffer.read(min(BLOCK, nbytes - count))
            if not data or os.pwrite(fd, data, start + count) != len(data):
                raise ValueError('Short transfer stream or write')
            count += len(data)
            h.update(data)
            time.sleep(max(0, count / cap - (time.monotonic() - elapsed_at)))
        if sys.stdin.buffer.read(1):
            raise ValueError('Sender exceeded bound size')
        os.fsync(fd)
    finally:
        os.close(fd)
    result = {'name': name, 'offset': start, 'bytes': nbytes, 'sha256': h.hexdigest(), 'cap': cap,
              'seconds': time.monotonic() - elapsed_at}
    put(receipt, result)
    out(result)


def verified(folder, cap):
    binding, path, first = bound_state(folder)
    if not 0 < cap <= 16 * 2**20:
        raise ValueError('Verification cap differs')
    if (folder / 'complete.json').is_file():
        out(json.loads((folder / 'complete.json').read_bytes()))
        return
    from trial_guard import active_wayformer
    for name, facts in binding['files'].items():
        records = [json.loads((folder / 'chunks' / f'{name}.{start}.json').read_bytes())
                   for start in range(0, facts['bytes'], CHUNK)]
        h = hashlib.sha256()
        with (folder / name).open('rb') as f:
            for r, start in zip(records, range(0, facts['bytes'], CHUNK), strict=True):
                expected = min(CHUNK, facts['bytes'] - start)
                if (r['name'], r['offset'], r['bytes']) != (name, start, expected):
                    raise ValueError('Missing or invalid chunk certificate')
                piece = hashlib.sha256()
                measured = time.monotonic()
                total = 0
                while total < expected:
                    if active_wayformer() != binding['formal']:
                        raise ValueError('Formal identity changed during final digest')
                    raw = f.read(min(BLOCK, expected - total))
                    if not raw:
                        raise ValueError('Truncated destination payload')
                    h.update(raw)
                    piece.update(raw)
                    total += len(raw)
                    time.sleep(max(0, total / cap - (time.monotonic() - measured)))
                if piece.hexdigest() != r['sha256']:
                    raise ValueError('Stored chunk differs from its receipt')
            if f.read(1) or h.hexdigest() != facts['sha256']:
                raise ValueError('Final 142 product differs from 243 training product')
    _, _, last = bound_state(folder)
    result = {'files': binding['files'], 'before': binding['before'], 'after': last,
              'formal': binding['formal'], 'preceding': binding['baseline'],
              'during': ranged(path, binding['before'], first), 'verification': ranged(path, first, last)}
    put(folder / 'complete.json', result)
    out(result)


def main():
    mode, batch, encoded = sys.argv[1:]
    if not re.fullmatch(r'train-s02-batch-00(?:0[1-9]|1[0-9]|20)', batch) or ROOT.resolve(strict=True) != ROOT:
        raise ValueError('Invalid bound relay destination')
    folder = ROOT / batch
    if folder.exists() and folder.resolve(strict=True) != folder:
        raise ValueError('Existing target path escapes the relay domain')
    arg = json.loads(encoded)
    if mode == 'open':
        open_batch(folder, arg)
    elif mode == 'chunk':
        receive(folder, arg)
    elif mode == 'mark':
        _bound, _path, mark = bound_state(folder)
        out(mark)
    elif mode == 'during':
        _bound, path, mark = bound_state(folder)
        out(ranged(path, arg, mark))
    elif mode == 'verify':
        verified(folder, arg['cap'])
    else:
        raise ValueError('Disallowed relay operation')


if __name__ == '__main__':
    main()
SUPP06_RELAY_RECEIVER
printf '%s  %s\n' db02ae95d5dd368cdd78f7001703c05b5547483a06ae19d5783942d1f03f3c91 supp06_relay_142.py | sha256sum -c -
date -Ins
