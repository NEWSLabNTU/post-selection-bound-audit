"""Decode the retained complete traces and check their H5 and actual-write inventory."""

import base64
import hashlib
import json
import re
import zlib
from pathlib import Path


HERE = Path(__file__).resolve().parent
TASK = '/home/thsxw/mtr_formal_118/smoke_v1'
REPLICA = '/home/thsxw/labdrive_home/mtr_formal/'
DATA = '/home/thsxw/labdrive_home/cl820_sample1024/0.h5'
PROTECTED = ('/heldout/', '/holdout/', '/confirmation/', '/validation/', '/womd_eval/')
WRITE = re.compile(r'\b(?:open|openat|openat2)\(.*(?:O_WRONLY|O_RDWR|O_CREAT)|\b(?:creat|mkdir|mkdirat|rename|renameat|renameat2|unlink|unlinkat|rmdir|symlink|symlinkat|link|linkat|truncate)\(')


def main():
    root = HERE / 'records/reference_smoke_access_r2'
    decoded = root / 'decoded_scope_retry'
    decoded.mkdir()
    rows = [json.loads(row) for row in (root / 'wire.jsonl').read_text(encoding='utf-8').splitlines()]
    if [row['file'] for row in rows] != ['reference_smoke_a_trace.txt', 'reference_smoke_a_r2_trace.txt', 'reference_smoke_b_r2_trace.txt', 'reference_smoke_c_r2_trace.txt', 'reference_smoke_c_r3_trace.txt']:
        raise ValueError('The complete three-trace inventory differs')
    for artifact in rows:
        compressed = base64.b64decode(artifact['zlib_base64'], validate=True)
        raw = zlib.decompress(compressed)
        if (hashlib.sha256(compressed).hexdigest() != artifact['zlib_sha256']
                or hashlib.sha256(raw).hexdigest() != artifact['sha256'] or len(raw) != artifact['bytes']):
            raise ValueError('Received trace bytes differ from server hashes')
        with (decoded / artifact['file']).open('xb') as handle:
            handle.write(raw)
        lines = raw.decode().splitlines()
        h5, outside, failed, relative, protected, pids = set(), [], [], [], [], set()
        for number, line in enumerate(lines, 1):
            pid = re.match(r'^(\d+)\s', line)
            if pid:
                pids.add(pid[1])
            values = re.findall(r'"((?:[^"\\]|\\.)*)"', line)
            paths = [value for value in values if value.startswith('/')]
            protected.extend({'line': number, 'path': path} for path in paths
                             if any(token in path.lower() for token in PROTECTED))
            if re.search(r'\bopen(?:at|at2)?\(', line):
                h5.update(value for value in values if value.endswith('.h5'))
            if not WRITE.search(line):
                continue
            for path in paths:
                if path == TASK or path.startswith((TASK + '/', REPLICA, '/dev/', '/proc/', '/sys/')):
                    continue
                item = {'line': number, 'path': path, 'call': line}
                if re.search(r'= -1 \w+ ', line):
                    failed.append(item)
                elif re.search(r'= \d+\s*$', line):
                    outside.append(item)
                else:
                    raise ValueError('An outside write call has an unresolved outcome')
            if not paths:
                if re.search(r'unlinkat\(3, "probe-(?:source|link)"', line):
                    context = lines[max(0, number - 10):number]
                    parent = next((path for row in reversed(context)
                                   for path in re.findall(r'openat\(AT_FDCWD, "([^"]+)", O_RDONLY\|O_CLOEXEC\) = 3', row)), None)
                    if parent is None or not parent.startswith(TASK + '/tmp/'):
                        raise ValueError('Relative cleanup has no task-owned directory descriptor')
                    relative.append({'line': number, 'resolved_parent': parent})
                elif re.search(r'unlink\(""\)\s*=\s*-1 ENOENT', line):
                    relative.append({'line': number, 'failed_empty_unlink': True})
                else:
                    raise ValueError('Unresolved relative write call: ' + line)
        expected_h5 = set() if artifact['file'] == 'reference_smoke_a_trace.txt' else {DATA}
        if h5 != expected_h5 or outside or protected:
            raise ValueError('Reference smoke data or write scope differs')
        report = {'trace': artifact['file'], 'bytes': len(raw), 'sha256': artifact['sha256'],
                  'traced_pids': sorted(pids), 'training_h5_paths': sorted(h5),
                  'outside_successful_writes': outside, 'outside_failed_calls': failed,
                  'relative_write_dispositions': relative, 'protected_path_calls': protected, 'result': 'PASS'}
        print('REFERENCE_TRACE_SCOPE', json.dumps(report, sort_keys=True))


if __name__ == '__main__':
    main()
