"""Index the captured CL799 receipts and seal the local delivery directory."""

import argparse
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[2]
RECORDS = ROOT / 'records'
SSH_LOG = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log'
PREMISES = {
    3412: 'P6 A0 before',
    3421: 'P1 qualification launch',
    3442: 'P3 and P7 synthetic cache guards',
    3500: 'P1 qualification terminal and negative control',
    3501: 'P1 original window lists',
    3502: 'P2 frozen membership and negative control',
    3503: 'P3 train cache launch',
    3513: 'P3 train cache terminal',
    3515: 'P4 and P5 pair launch',
    3519: 'P3 archive ingest and shard validation',
    4731: 'P4 and P5 pair terminal and exit',
    4732: 'P6 A0 after',
    4733: 'P1 and P3 original artifact export',
    4734: 'P2, P4 and P5 original artifact export',
}


def sha256(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def index_receipts():
    entries = []
    scope = RECORDS / 'scope_scan.stdout.txt'
    for line in scope.read_text(encoding='utf-8').splitlines():
        if not line.startswith('SSH_SCOPE '):
            continue
        row = json.loads(line.split(' ', 1)[1])
        number = row['receipt']
        raw = SSH_LOG / f"{number:04d}_{row['host']}"
        meta = json.loads((raw / 'meta.json').read_bytes())
        if (meta['rc'], meta['request_sha256']) != (row['rc'], row['request_sha256']):
            raise ValueError(f'receipt drift: {number}')
        row['class'] = '前提' if number in PREMISES else '背景'
        row['supports'] = PREMISES.get(number, 'scoped capacity, progress or transport checks')
        row['taipei'] = {'start': meta['start'], 'end': meta['end']}
        row['meta'] = (raw / 'meta.json').as_posix()
        for stream in ('stdout', 'stderr'):
            path = raw / f'{stream}.txt'
            digest = sha256(path)
            if digest != meta[f'{stream}_sha256']:
                raise ValueError(f'receipt stream drift: {number} {stream}')
            lines = len(path.read_bytes().splitlines())
            row[stream] = {'path': path.as_posix(), 'lines': [1, lines] if lines else [], 'sha256': digest}
        entries.append(row)
    numbers = {row['receipt'] for row in entries}
    if len(entries) != len(numbers) or not PREMISES.keys() <= numbers:
        raise ValueError(f'missing or repeated receipts: expected {sorted(PREMISES)}, found {sorted(numbers)}')
    output = RECORDS / 'evidence_inventory.json'
    with output.open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(entries, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    print(f'EVIDENCE_INVENTORY_PASS receipts={len(entries)} prerequisites={len(PREMISES)} sha256={sha256(output)}')


def seal_delivery():
    manifest = ROOT / 'SHA256SUMS.txt'
    files = []
    for path in ROOT.rglob('*'):
        if path.is_symlink() or not path.resolve(strict=True).is_relative_to(ROOT):
            raise ValueError(f'out-of-scope manifest path: {path}')
        if path.is_file() and path != manifest:
            files.append(path)
    files.sort(key=lambda path: path.relative_to(ROOT).as_posix())
    with manifest.open('x', encoding='utf-8', newline='\n') as stream:
        for path in files:
            stream.write(f'{sha256(path)}  {path.relative_to(ROOT).as_posix()}\n')
    lines = manifest.read_text(encoding='utf-8').splitlines()
    if len(lines) != len(files):
        raise ValueError(f'expected {len(files)} manifest entries, got {len(lines)}')
    for line, path in zip(lines, files):
        if line != f'{sha256(path)}  {path.relative_to(ROOT).as_posix()}':
            raise ValueError(f'manifest verification failed: {path}')
    print(f'DELIVERY_MANIFEST_PASS files={len(files)} sha256={sha256(manifest)}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('step', choices=('index', 'seal'))
    if parser.parse_args().step == 'index':
        index_receipts()
    else:
        seal_delivery()
