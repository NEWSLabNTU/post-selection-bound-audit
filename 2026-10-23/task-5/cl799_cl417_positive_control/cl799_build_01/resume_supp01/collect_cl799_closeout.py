"""Verify and write the exact CL799 evidence exported from 243 and 241."""

import base64
import gzip
import hashlib
import io
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent
LOG = ROOT.parents[2] / 'cl131_post_seed2_tools/phase_b/ssh_log'
DEST = ROOT / 'terminal_products'
REQUEST = ROOT / 'read_cl799_closeout_records.sh'
SITE243 = (
    'selection/selection.pass.json', 'selection/selection.stdout.txt', 'selection/selection.stderr.txt',
    'cache_build/cache.pass.json', 'cache_build/cache.stdout.txt', 'cache_build/cache.stderr.txt',
    'cache_build/cl131_cache.stdout.txt', 'cache_build/cl131_cache.stderr.txt',
)
SITE241 = (
    'ledger/cache/HEADER.json', 'ledger/membership.pass.json', 'ledger/ledgers.pass.json',
    'ledger/ledger_pair.stdout.txt', 'ledger/ledger_pair.stderr.txt', 'ledger/train_a3_windows.txt',
) + tuple(f'ledger/{arm}/{name}' for arm in ('M_X', 'M_Y') for name in (
    'ledger/HEADER.json', 'ledger.pass.json', 'ledger.stdout.txt', 'ledger.stderr.txt', 'checks.pass.json',
    'checks.stdout.txt', 'checks.stderr.txt', 'invariants.json',
))


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_receipt(number, address, expected):
    host = f'10.4.42.{address}'
    raw_root = LOG / f'{number:04d}_{host}'
    meta = json.loads((raw_root / 'meta.json').read_bytes())
    raw = (raw_root / 'stdout.txt').read_bytes()
    require((meta['n'], meta['host'], meta['rc']) == (number, host, 0) and
            meta['request_sha256'] == sha(REQUEST.read_bytes()) and meta['stdout_sha256'] == sha(raw),
            f'closeout transport differs for {address}')
    lines = raw.decode('utf-8').splitlines()
    require(lines[-1] == 'CL799_CLOSEOUT_RECORDS_COMPLETE', f'incomplete closeout from {address}')
    start = next(i for i, line in enumerate(lines) if line.startswith('CLOSEOUT_PRODUCT '))
    stream = iter(lines[start:-1])
    products = {}
    for name in expected:
        line = next(stream, '')
        require(line.startswith('CLOSEOUT_PRODUCT '), 'closeout product framing')
        header = json.loads(line.split(' ', 1)[1])
        require(header['name'] == name and 0 <= header['bytes'] <= 32 * 1024**2 and
                0 < header['gzip_bytes'] <= 33 * 1024**2, f'closeout header differs: {name}')
        parts = []
        for part in stream:
            if part == f'CLOSEOUT_END {name}':
                break
            require(part.startswith('PRODUCT_DATA '), 'closeout data framing')
            parts.append(base64.b64decode(part.split(' ', 1)[1], validate=True))
        else:
            raise ValueError(f'missing closeout terminator for {name}')
        compressed = b''.join(parts)
        require(len(compressed) == header['gzip_bytes'] and sha(compressed) == header['gzip_sha256'],
                f'compressed closeout bytes differ: {name}')
        with gzip.GzipFile(fileobj=io.BytesIO(compressed)) as file:
            decoded = file.read(header['bytes'] + 1)
        require(len(decoded) == header['bytes'] and sha(decoded) == header['sha256'], f'closeout bytes differ: {name}')
        products[name] = decoded
    require(next(stream, None) is None, 'unexpected extra closeout product')
    return products


def main(n243, n241):
    products = {**read_receipt(n243, 243, SITE243), **read_receipt(n241, 241, SITE241)}
    selection = json.loads(products['selection/selection.pass.json'])
    cache = json.loads(products['cache_build/cache.pass.json'])
    pair = json.loads(products['ledger/ledgers.pass.json'])
    require(selection['status'] == 'P1_PASS' and cache['status'] == 'P3_PASS' and pair['status'] == 'P4_P5_PASS',
            'terminal statuses differ')
    require(cache['raw_header_sha256'] == sha(products['ledger/cache/HEADER.json']) and
            cache['cache_header_sha256'] == pair['cache_header_sha256'], 'shared cache header differs')
    require(products['selection/selection.pass.json'] == (ROOT / 'selection_exports/selection.pass.json').read_bytes(),
            'terminal selection differs from its export')
    require(products['cache_build/cache.pass.json'] == (ROOT / 'records/cache.pass.json').read_bytes(),
            'terminal cache differs from its readback')
    membership = json.loads(products['ledger/membership.pass.json'])
    require(membership['status'] == 'P2_PASS' and membership['selection_sha256'] == sha(products['selection/selection.pass.json']),
            'terminal membership differs')
    for arm in ('X', 'Y'):
        entry = pair['ledgers'][arm]
        actual = products[f'ledger/M_{arm}/ledger/HEADER.json']
        part = json.loads(products[f'ledger/M_{arm}/ledger.pass.json'])
        check = json.loads(products[f'ledger/M_{arm}/checks.pass.json'])
        require(entry == part and sha(actual) == entry['header_sha256'] and entry['actions'] == cache['actions_per_arm'] and
                entry['windows'] == cache['windows'] == cache['t1_pass'] and check == pair['numerical'][arm],
                f'terminal ledger evidence differs for {arm}')
    require(sha(products['ledger/train_a3_windows.txt']) == pair['a3_window_list_sha256'], 'self-check windows differ')
    DEST.mkdir()
    for name, raw in products.items():
        path = DEST / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as out:
            out.write(raw)
        print(f'CL799_EVIDENCE {name} sha256={sha(raw)} bytes={len(raw)}', flush=True)
    print(f'CL799_CLOSEOUT_EXPORT_PASS selection_cache_receipt={n243} ledger_receipt={n241} files={len(products)}', flush=True)


if __name__ == '__main__':
    main(*(int(number) for number in sys.argv[1:]))
