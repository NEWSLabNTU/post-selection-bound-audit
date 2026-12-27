"""Local, read-only: ask 118 for the state every STEP seconds until a pattern shows or LIMIT seconds pass; prints the last state.
usage: python -B wait_for.py TAG PATTERN STEP LIMIT"""
import re
import subprocess
import sys
import time
from pathlib import Path
HERE = Path(__file__).resolve().parent
E = HERE.parents[2] / 'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212'
tag, pattern, step, limit = sys.argv[1], re.compile(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
t0, n = time.time(), 0
while True:
    n += 1
    r = subprocess.run([sys.executable, '-B', 'tools/run118.py', str(HERE / 'remote/status_all.sh'), 'score_gates_wait_%s_%03d.txt' % (tag, n), '--timeout', '60'], cwd=str(E), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    text = r.stdout.decode('utf-8', 'backslashreplace')
    if pattern.search(text) or time.time() - t0 > limit:
        sys.stdout.buffer.write(text.encode('utf-8'))
        print('MATCHED' if pattern.search(text) else 'LIMIT')
        break
    time.sleep(step)
