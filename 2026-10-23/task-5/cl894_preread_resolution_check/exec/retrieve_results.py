import base64
import hashlib
import json
import re
import sys
from pathlib import Path


def receive(path):
    raw = path.read_text(encoding='utf-8')
    if not re.search(r'^rc=0$', raw, re.M):
        raise ValueError('expected rc=0 in the remote receipt')
    expected = re.search(r'^([a-f0-9]{64})  results\.json$', raw, re.M).group(1)
    payload = re.search(r'^RESULT_BASE64_BEGIN\n([A-Za-z0-9+/=]+)\nRESULT_BASE64_END$', raw, re.M).group(1)
    data = base64.b64decode(payload, validate=True)
    observed = hashlib.sha256(data).hexdigest()
    if observed != expected:
        raise ValueError(f'result digest observed {observed}; expected {expected}')
    results = json.loads(data)
    samples = results['samples']
    print(f'JSON readback: remote={expected} local={observed}; bytes={len(data)}')
    q2 = results['Q2']
    if any(v[k]['error_mm'] > v[k]['tolerance_mm'] for v in q2.values() for k in ('value', 'low', 'high')):
        raise ValueError('Q2 reported numerical mismatch')
    if any(v['bootstrap_index_sha256']['observed'] != v['bootstrap_index_sha256']['expected'] for v in q2.values()):
        raise ValueError('Q2 reported bootstrap mismatch')
    for method in ('random', 'magnitude'):
        for f in ('0.20', '0.12', '0.02'):
            rep = results['Q5'][method][f]
            if samples[method][f]['draws'] != 200 or rep['members_and_halfwidth_equal'] != 5:
                raise ValueError(f'incomplete scenario {method}/{f}')
            if rep['original_sha256'] != rep['replayed_sha256']:
                raise ValueError(f'Q5 digest differs for {method}/{f}')
    print('Q2: 4 paired comparisons matched; Q5: 6 scenarios × 5 replays matched')
    return data


if __name__ == '__main__':
    data = receive(Path(sys.argv[1]))
    with Path(sys.argv[2]).open('xb') as output:
        output.write(data)
