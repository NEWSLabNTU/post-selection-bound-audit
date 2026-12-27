"""Read-only poller of the 241 chain: one short ssh_log call per round, returns on a new marker line.
usage: poll_chain.py STATE_SCRIPT SEEN_COUNT [ROUNDS] [SECONDS]
A marker is a chain line holding ' rc=', 'STOP' or 'chain done'.  Unreadable rounds are reported, three in a row end it."""
import re
import subprocess
import sys
import time

SSH = r'D:\Codex\2026-10-23\task-5\cl131_post_seed2_tools\phase_b\ssh_log.py'
script, seen = sys.argv[1], int(sys.argv[2])
rounds, secs = int(sys.argv[3]) if len(sys.argv) > 3 else 100, int(sys.argv[4]) if len(sys.argv) > 4 else 300
bad = 0
for r in range(rounds):
    p = subprocess.run([sys.executable, SSH, '10.4.42.241', '--script', script], capture_output=True, text=True, encoding='utf-8', errors='replace')
    t = p.stdout
    if '=== state end' not in t:
        bad += 1
        print(time.strftime('%H:%M:%S'), 'unreadable round', bad, (p.stderr or t)[-200:], flush=True)
        if bad >= 3:
            print('EVENT unreadable')
            sys.exit(2)
        time.sleep(60)
        continue
    bad = 0
    marks = [x for x in t.splitlines() if re.match(r'\d{4}-\d\d-\d\dT', x) and (' rc=' in x or 'STOP' in x or 'chain done' in x)]
    if len(marks) > seen:
        print('EVENT', len(marks))
        print(t)
        sys.exit(0)
    time.sleep(secs)
print('EVENT window over')
print(t)
