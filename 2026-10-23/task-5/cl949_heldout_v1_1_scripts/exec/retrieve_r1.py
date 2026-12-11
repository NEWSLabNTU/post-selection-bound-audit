import base64
import hashlib
import json
import re
import sys
from pathlib import Path


def main(receipt, target):
    raw = receipt.read_text(encoding='utf-8')
    if not re.search(r'^rc=0$', raw, re.M):
        raise ValueError('R1 exit code has not passed')
    expected = re.search(r'^([a-f0-9]{64})  R1\.json$', raw, re.M).group(1)
    payload = re.search(r'^BEGIN R1\.json\n([A-Za-z0-9+/=]+)\nEND R1\.json$', raw, re.M).group(1)
    data = base64.b64decode(payload, validate=True)
    observed = hashlib.sha256(data).hexdigest()
    if observed != expected:
        raise ValueError(f'R1: observed={observed}; expected={expected}')
    result = json.loads(data)
    with target.open('xb') as f:
        f.write(data)
    print(f'R1 remote/local={observed}; comparisons={len(result["comparisons"])}')


if __name__ == '__main__':
    main(Path(sys.argv[1]), Path(sys.argv[2]))
