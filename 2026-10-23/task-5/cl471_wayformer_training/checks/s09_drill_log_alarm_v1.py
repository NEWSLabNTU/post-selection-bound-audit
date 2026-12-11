"""CL522 item C drill: runs the alarm in its real follow mode on stand-in logs, one new directory per run; the real log is only read.
Compares per case: exit code, the exact set of events, the pid file, that the alarm was armed before the round was appended.
Not covered: a watcher that skips rounds, the session's wake-up on a background exit (that is the app's), real ENOSPC."""
import json
import pathlib
import re
import subprocess
import sys
import time

H = pathlib.Path(__file__).resolve().parent.parent
cases = json.loads((H / 'checks/s09_log_alarm_cases_v1.json').read_text(encoding='utf-8'))['cases']
out = H / 'records' / sys.argv[1]
out.mkdir()
real = H / 'raw/watch_launch_v4_1.log'
base = [l for l in real.read_text(encoding='utf-8', errors='replace').splitlines() if ' home_avail=' in l and ' | lines home=' in l][-1]
print('BASE', base)
bad = 0
for i, c in enumerate(cases):
    log, pid, so = out / ('%d.log' % i), out / ('%d.pid' % i), out / ('%d.out' % i)
    with open(log, 'x', encoding='utf-8', newline='\n') as f:
        f.write(base + '\n')
    with open(so, 'x', encoding='utf-8') as o:
        p = subprocess.Popen([sys.executable, '-B', '-u', str(H / 'checks/s09_log_alarm_v1.py'), '--log', str(log), '--pid-file', str(pid),
                              '--poll', '0.2', '--max-seconds', '4'], stdout=o, stderr=subprocess.STDOUT)
        armed = False
        for _ in range(100):
            if 'ARMED' in so.read_text(encoding='utf-8'):
                armed = True
                break
            time.sleep(0.1)
        early = p.poll()
        line = re.sub(r'home_avail=\d+', lambda m: 'home_avail=%d' % c['home'], base, count=1)
        line = re.sub(r' ok=\d+', lambda m: ' ok=%d' % c['ok'], line, count=1)
        if c['last'] is not None:
            line = re.sub(r'last=.*? \| lines', lambda m: 'last=%s | lines' % c['last'], line, count=1)
        with open(log, 'a', encoding='utf-8', newline='\n') as f:
            f.write(line + '\n')
        rc = p.wait(timeout=20)
    text = so.read_text(encoding='utf-8')
    m = re.search(r' EVENT (\S+) \|', text)
    events = sorted(m.group(1).split(',')) if m else []
    ok = armed and early is None and rc == c['expect_rc'] and events == sorted(c['expect_events']) and 'WINPID %d' % p.pid in pid.read_text(encoding='utf-8')
    bad += not ok
    print('%s %s armed_first=%s rc=%d/%d events=%s/%s' % ('OK  ' if ok else 'DIFF', c['name'], armed and early is None, rc, c['expect_rc'], events, c['expect_events']))
print('DRILL cases=%d differences=%d %s' % (len(cases), bad, 'PASS' if not bad else 'FAIL'))
raise SystemExit(1 if bad else 0)
