import base64
import csv
import gzip
import hashlib
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path


def receive(raw, name, compressed=False):
    token = re.escape(name)
    expected = re.search(rf'^([a-f0-9]{{64}})  {token}$', raw, re.M).group(1)
    label = token + ('_GZIP_BASE64' if compressed else '_BASE64')
    payload = re.search(rf'^{label}_BEGIN\n([A-Za-z0-9+/=]+)\n{label}_END$', raw, re.M).group(1)
    data = base64.b64decode(payload, validate=True)
    if compressed:
        data = gzip.decompress(data)
    observed = hashlib.sha256(data).hexdigest()
    if observed != expected:
        raise ValueError(f'{name} SHA: observed {observed}, expected {expected}')
    print(f'{name} observed SHA={observed}; expected SHA={expected}; bytes={len(data)}')
    return data


def require(observed, expected, check):
    print(f'{check}: observed={observed!r}; expected={expected!r}')
    if observed != expected:
        raise ValueError(check)


def main(receipt, out):
    raw = receipt.read_text(encoding='utf-8')
    require(re.search(r'^rc=(\d+)$', raw, re.M).group(1), '0', 'run rc')
    result = receive(raw, 'RESULTS_CL891.json')
    window = receive(raw, 'WINDOWS_CL891.csv', compressed=True)
    systems = json.loads(result)['systems']
    table = csv.DictReader(io.StringIO(window.decode('utf-8'), newline=''))
    require(table.fieldnames, ['system', 'strategy', 'window_id', 'cell', 'd_m_mm', 'd_0_mm', 'd_B_mm'], 'window schema')
    observed = Counter()
    identifiers = set()
    for r in table:
        observed[r['system'], r['strategy'], r['cell']] += 1
        identifiers.add((r['system'], r['strategy'], r['window_id']))
    expected = Counter({(s, p, c): cell['n'] for s, policies in systems.items() for p, stats in policies.items()
                        for c, cell in stats['cells'].items()})
    require(observed, expected, 'window counts by system, policy, cell')
    require(len(identifiers), sum(expected.values()), 'distinct window rows')
    for name, data in (('RESULTS_CL891.json', result), ('WINDOWS_CL891.csv', window)):
        with (out / name).open('xb') as f:
            f.write(data)


if __name__ == '__main__':
    main(Path(sys.argv[1]), Path(sys.argv[2]))
