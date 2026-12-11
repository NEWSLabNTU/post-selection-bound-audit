"""Summarize and export the complete strace file-access evidence for the smoke."""

import base64
import hashlib
import json
import re
from pathlib import Path


ROOT = Path('/home/thsxw/mtr_formal_118/smoke_v1')
PATTERNS = ('/dev/', '/heldout/', '/holdout/', '/confirmation/', '/validation/', '/womd_eval/')


def main():
    for name in ('trace_a_supp05.txt', 'trace_b_supp05.txt'):
        path = ROOT / 'control' / name
        if not path.is_file():
            print('TRACE_MISSING', json.dumps({'path': str(path)}), flush=True)
            continue
        raw = path.read_bytes()
        writable, protected = [], []
        pids = set()
        for number, row in enumerate(raw.decode(errors='replace').splitlines(), 1):
            prefix = re.match(r'^(\d+)\s', row)
            if prefix:
                pids.add(prefix[1])
            strings = re.findall(r'"((?:[^"\\]|\\.)*)"', row)
            paths = [value for value in strings if value.startswith('/')]
            for value in paths:
                # Library source may contain validation in its filename. Only data-root tokens count here.
                if any(token in value.lower() for token in PATTERNS[1:]):
                    protected.append({'line': number, 'path': value, 'call': row})
                if re.search(r'O_WRONLY|O_RDWR|O_CREAT|\b(?:mkdir|rename|unlink|rmdir|symlink|link|truncate)\(', row):
                    if not (value.startswith(str(ROOT) + '/') or
                            value.startswith('/home/thsxw/labdrive_home/mtr_formal/') or
                            value.startswith(('/dev/', '/proc/', '/sys/'))):
                        writable.append({'line': number, 'path': value, 'call': row})
        print('TRACE_SCAN', json.dumps({'file': name, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(),
                                       'traced_pids': sorted(pids), 'potential_external_writes': writable,
                                       'protected_data_path_calls': protected}, sort_keys=True), flush=True)
        print('TRACE_BYTES', json.dumps({'file': name, 'base64': base64.b64encode(raw).decode()}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
