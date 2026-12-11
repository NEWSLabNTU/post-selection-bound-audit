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
    print(f'JSON readback: remote={expected} local={observed}; bytes={len(data)}')
    print(f'Q2 comparisons: {sum(len(p) for p in results["Q2"].values())}; '
          f'Q3 comparisons: {sum(len(groups) for p in results["Q3"].values() for groups in p.values())}')
    return data


if __name__ == '__main__':
    data = receive(Path(sys.argv[1]))
    with Path(sys.argv[2]).open('xb') as output:
        output.write(data)
