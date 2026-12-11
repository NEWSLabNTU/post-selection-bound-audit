"""CL739 supplement 09 diagnostic (not a check; prints raw values only): run cl162/s07_watchdog.py N times through
its normal protocol (template line, then 'done', then close) and print every non-empty stderr it produced, with
its exit code.  usage: python -I -B tools/diag_watchdog_stderr.py WATCHDOG_PY N"""
import json
import os
import subprocess
import sys
import tempfile
import time
from collections import Counter

wd_path, n = sys.argv[1], int(sys.argv[2])
final = os.path.join(tempfile.mkdtemp(prefix='cl739wd_'), 'never.json')
seen = Counter()
rcs = Counter()
for i in range(n):
    p = subprocess.Popen([sys.executable, '-I', '-B', wd_path, str(os.getpid()), final, '60.0'],
                         stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    p.stdin.write((json.dumps({'status': 'failed', '_t0': time.time()}) + '\n').encode())
    p.stdin.flush()
    p.stdin.write(b'done\n')
    p.stdin.flush()
    p.stdin.close()
    err = p.stderr.read().decode(errors='backslashreplace')
    p.wait()
    rcs[p.returncode] += 1
    if err.strip():
        seen[err.strip().splitlines()[0][:200]] += 1
print('runs', n, 'exit codes', dict(rcs), 'final written', os.path.exists(final))
for k, v in seen.most_common():
    print('STDERR first line x%d: %r' % (v, k))
