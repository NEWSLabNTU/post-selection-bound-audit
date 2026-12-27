"""PC-side wait for the S7 job on 118 (12-11). Sleeps until START_AT, then every INTERVAL seconds runs the read-only
s7_status118.sh through remote118.py (new record per poll: <prefix>_NNN.txt in seed08_prep/records) and exits when
a marker appears. Phase 'start': exits 0 on MARK_RUN_START. Phase 'done': exits 0 on MARK_DONE.
Both phases exit 3 on MARK_NOT_RUN, 4 at CAP, 5 after three polls in a row whose SSH failed (network: reconnect).
Runs on the PC only while the app is open.

Usage: python -B poll_s7.py <phase> <start_at ISO> <interval s> <cap ISO> <record prefix>
"""
import datetime as dt
import subprocess
import sys
import time
from pathlib import Path

phase, start_at, interval, cap, prefix = sys.argv[1], dt.datetime.fromisoformat(sys.argv[2]), int(sys.argv[3]), dt.datetime.fromisoformat(sys.argv[4]), sys.argv[5]
assert phase in ('start', 'done')
CP = Path(__file__).resolve().parents[2]
tools = CP / 'seed08_prep' / 'tools'
records = CP / 'seed08_prep' / 'records'
status = CP / 'ndp_hours118' / 'scripts' / 's7_status118.sh'
now = lambda: dt.datetime.now().astimezone()
while now() < start_at:
    time.sleep(min(300, max(1, (start_at - now()).total_seconds())))
n, fails = 0, 0
while now() < cap:
    n += 1
    rec = f'{prefix}_{n:03d}.txt'
    try:
        p = subprocess.run([sys.executable, '-B', 'remote118.py', str(status), rec, '120'], cwd=tools, capture_output=True, text=True, timeout=200)
        rc = p.returncode
    except subprocess.TimeoutExpired:
        rc = -1
    text = (records / rec).read_text(encoding='utf-8', errors='replace') if (records / rec).exists() else ''
    ok = rc == 0 and 'SSH_EXIT 0' in text
    print(f'{now().isoformat(timespec="seconds")} poll {n} rc {rc} ssh_ok {ok}', flush=True)
    fails = 0 if ok else fails + 1
    if fails >= 3:
        print('THREE_SSH_FAILURES', flush=True)
        sys.exit(5)
    if ok:
        for line in text.splitlines():
            if line.startswith(('MARK_', 'RUN_WINDOWS_DONE')):
                print(line, flush=True)
        if 'MARK_NOT_RUN' in text:
            sys.exit(3)
        if phase == 'start' and 'MARK_RUN_START' in text:
            sys.exit(0)
        if phase == 'done' and 'MARK_DONE' in text:
            sys.exit(0)
    time.sleep(interval)
print('CAP_REACHED', flush=True)
sys.exit(4)
