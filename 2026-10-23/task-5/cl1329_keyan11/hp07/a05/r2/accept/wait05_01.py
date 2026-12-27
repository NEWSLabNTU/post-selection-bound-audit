"""Research 11, PC side, read-only: look at HP07-a05 on 241 at given times and return as soon as it has ended, shows a stop, or cannot be read.
Issues nothing. Usage (cwd T5): python -B wait05_01.py <first HH:MM> <slow minutes> <fast from 'YYYY-MM-DD HH:MM'> <fast minutes> <give up 'YYYY-MM-DD HH:MM'>
Ends with WAIT_RESULT ENDED_OR_ODD | UNREADABLE | TIME."""
import datetime, subprocess, sys, time

T = datetime.datetime
first, slow, fast_from, fast, last = sys.argv[1], int(sys.argv[2]), T.fromisoformat(sys.argv[3]), int(sys.argv[4]), T.fromisoformat(sys.argv[5])
now = T.now()
at = now.replace(hour=int(first[:2]), minute=int(first[3:]), second=0, microsecond=0)
if at < now: at = now
bad = 0
while True:
    while T.now() < at: time.sleep(min(30, max(1, (at - T.now()).total_seconds())))
    if T.now() > last: print('WAIT_RESULT TIME', flush=True); sys.exit(0)
    r = subprocess.run([sys.executable, '-B', r'cl131_post_seed2_tools\phase_b\ssh_log.py', '10.4.42.241', '--script', r'cl1329_keyan11\hp07\a05\r2\accept\alive05_01.sh', '--timeout', '60'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    text = r.stdout + r.stderr
    state = [l for l in text.splitlines() if l.startswith('A05 ')]
    print('LOOK', T.now().isoformat(timespec='seconds'), '|', ' ; '.join(l for l in text.splitlines() if l.strip())[:900], flush=True)
    if not state:
        bad += 1
        if bad == 3: print('WAIT_RESULT UNREADABLE', flush=True); sys.exit(0)
        at = T.now() + datetime.timedelta(minutes=3); continue
    bad = 0
    if 'ENDED_OR_ODD' in state[-1]: print('WAIT_RESULT ENDED_OR_ODD', flush=True); sys.exit(0)
    at = T.now() + datetime.timedelta(minutes=fast if T.now() >= fast_from else slow)
    if T.now() < fast_from < at: at = fast_from
