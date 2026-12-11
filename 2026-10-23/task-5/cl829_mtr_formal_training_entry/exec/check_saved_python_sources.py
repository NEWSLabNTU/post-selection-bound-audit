"""Compile saved task-owned Python source without executing its top-level statements."""

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent


def main():
    rows = []
    for path in sorted(HERE.glob('*.py')):
        raw = path.read_bytes()
        compile(raw, str(path), 'exec')
        rows.append({'file': path.name, 'sha256': hashlib.sha256(raw).hexdigest()})
    print(json.dumps({'compiled': len(rows), 'files': rows}, sort_keys=True))


if __name__ == '__main__':
    main()
