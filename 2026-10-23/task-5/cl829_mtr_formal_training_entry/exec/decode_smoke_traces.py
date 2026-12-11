"""Decode saved trace bytes and report the actual write outcomes."""

import base64
import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
READBACK = HERE / 'records/supplement05_access_evidence/remote.txt'
TASK = '/home/thsxw/mtr_formal_118/smoke_v1'
REPLICA = '/home/thsxw/labdrive_home/mtr_formal/'


def main():
    records = HERE / 'records/supplement05_decoded_traces'
    records.mkdir()
    observations = {}
    for line in READBACK.read_text(encoding='utf-8').splitlines():
        if line.startswith('TRACE_SCAN '):
            row = json.loads(line[len('TRACE_SCAN '):])
            observations[row['file']] = row
        if not line.startswith('TRACE_BYTES '):
            continue
        encoded = json.loads(line[len('TRACE_BYTES '):])
        name = encoded['file']
        if name not in ('trace_a_supp05.txt', 'trace_b_supp05.txt'):
            raise ValueError('Unexpected trace artifact')
        raw = base64.b64decode(encoded['base64'], validate=True)
        if hashlib.sha256(raw).hexdigest() != observations[name]['sha256']:
            raise ValueError('Trace received bytes differ from remote digest')
        with (records / name).open('xb') as stream:
            stream.write(raw)
        failed, outside, relative, successes = [], [], [], []
        write_calls = re.compile(r'\b(?:open|openat|openat2)\(.*(?:O_WRONLY|O_RDWR|O_CREAT)|\b(?:creat|mkdir|mkdirat|rename|renameat|renameat2|unlink|unlinkat|rmdir|symlink|symlinkat|link|linkat|truncate)\(')
        for number, row in enumerate(raw.decode().splitlines(), 1):
            if not write_calls.search(row):
                continue
            fields = re.findall(r'"((?:[^"\\]|\\.)*)"', row)
            paths = [path for path in fields if path.startswith('/')]
            for path in paths:
                if path.startswith((TASK + '/', REPLICA, '/dev/', '/proc/', '/sys/')) or path == TASK:
                    continue
                item = {'line': number, 'path': path, 'call': row}
                if re.search(r'= -1 \w+ ', row):
                    failed.append(item)
                elif re.search(r'= \d+\s*$', row):
                    outside.append(item)
            if not paths:
                relative.append({'line': number, 'call': row})
            if paths and re.search(r'= \d+\s*$', row):
                successes.append(number)
        report = {'file': name, 'sha256': hashlib.sha256(raw).hexdigest(),
                  'outside_successful_writes': outside, 'outside_failed_calls': failed,
                  'relative_write_calls': relative, 'successful_file_or_device_write_calls': len(successes),
                  'protected_data_path_calls': observations[name]['protected_data_path_calls']}
        print('WRITE_OUTCOMES', json.dumps(report, sort_keys=True))


if __name__ == '__main__':
    main()
