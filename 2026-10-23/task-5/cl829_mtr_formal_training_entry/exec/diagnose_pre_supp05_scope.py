"""Print raw candidates behind the retained old-trace scope refusal."""

import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
TASK = '/home/thsxw/mtr_formal_118/smoke_v1'
REPLICA = '/home/thsxw/labdrive_home/mtr_formal/'
DATA = '/home/thsxw/labdrive_home/cl820_sample1024/0.h5'
PROTECTED = ('/heldout/', '/holdout/', '/confirmation/', '/validation/', '/womd_eval/')
WRITE = re.compile(r'\b(?:open|openat|openat2)\(.*(?:O_WRONLY|O_RDWR|O_CREAT)|\b(?:creat|mkdir|mkdirat|rename|renameat|renameat2|unlink|unlinkat|rmdir|symlink|symlinkat|link|linkat|truncate)\(')
path = HERE / 'records/pre_supp05_access/decoded_scope_retry/trace_a_r2.txt'
raw = path.read_bytes()
print('DIAGNOSED_TRACE', json.dumps({'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}))
for number, line in enumerate(raw.decode().splitlines(), 1):
    values = re.findall(r'"((?:[^"\\]|\\.)*)"', line)
    paths = [value for value in values if value.startswith('/')]
    candidates = []
    if re.search(r'\bopen(?:at|at2)?\(', line):
        candidates.extend(value for value in values if value.endswith('.h5') and value != DATA)
    candidates.extend(value for value in paths if any(token in value.lower() for token in PROTECTED))
    if WRITE.search(line):
        candidates.extend(value for value in paths if value != TASK and not value.startswith((TASK + '/', REPLICA, '/dev/', '/proc/', '/sys/')))
    if candidates:
        print('RAW_SCOPE_CANDIDATE', json.dumps({'line': number, 'paths': candidates, 'call': line}, sort_keys=True))
