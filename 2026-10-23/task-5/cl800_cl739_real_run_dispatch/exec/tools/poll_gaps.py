"""CL800 check: start-to-start gaps of the poll calls, from the SSH wrapper's own records.  A poll is an ssh_log
directory whose meta.json request_sha256 equals the poll script's SHA-256; its start time is the directory's creation
time (sub-second; meta.json 'start' is whole seconds and is printed alongside).  Prints every gap and flags gaps over
LIMIT seconds (ruling b1577e1e: 60 s in the identity phase).
usage: python -I -B poll_gaps.py T5_ROOT FIRST_N LAST_N [LIMIT]"""
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
T5, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
LIMIT = float(sys.argv[4]) if len(sys.argv) > 4 else 60.0
L = os.path.join(T5, 'cl131_post_seed2_tools', 'phase_b', 'ssh_log')
POLL = hashlib.sha256(open(os.path.join(T5, 'cl800_cl739_real_run_dispatch', 'exec', 'remote', 's800_poll.sh'), 'rb').read()).hexdigest()
rows = []
for n in range(a, b + 1):
    d = os.path.join(L, '%04d_10.4.42.241' % n)
    mp = os.path.join(d, 'meta.json')
    if not os.path.isfile(mp):
        continue
    m = json.load(open(mp, encoding='utf-8'))
    if m.get('request_sha256') != POLL:
        continue
    rows.append((n, os.stat(d).st_ctime, m.get('start'), m.get('rc')))
over = 0
for (n0, t0, _, _), (n1, t1, s1, rc1) in zip(rows, rows[1:]):
    g = t1 - t0
    flag = 'OVER' if g > LIMIT else 'ok'
    over += flag == 'OVER'
    print('GAP #%d->#%d %.3f s %s (start %s rc %s)' % (n0, n1, g, flag, s1, rc1))
print('POLLS %d GAPS %d OVER_%g %d' % (len(rows), max(0, len(rows) - 1), LIMIT, over))
