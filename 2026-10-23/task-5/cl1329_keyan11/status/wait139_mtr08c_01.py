"""PC, research 11, 2026-12-22. Read-only looks at MTR WOMD 08 phase C (certificate production) on 139 through my link139_ro_01.py
with mtr08c139_01.sh (a copy of the MTR executor's own read-only status command). Starts, stops or writes nothing on 139.
Returns when: the production process or the parent is gone, HOLD or COMMON_STOP is present, the count reaches 5,858 windows,
or two looks in a row are unreadable.
usage: python -I -B wait139_mtr08c_01.py <T5> <first wait min> <step min> <looks>"""
import re, subprocess, sys, time
from pathlib import Path

T, first, step, looks = Path(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
S = T / 'cl1329_keyan11/status'
bad = 0
time.sleep(first * 60)
for i in range(looks):
    tag = 'k11w' + time.strftime('%m%d%H%M%S')
    r = subprocess.run([sys.executable, '-I', '-B', str(S / 'link139_ro_01.py'), str(S / 'mtr08c139_01.sh'), tag],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    text = r.stdout + r.stderr
    keep = [x for x in text.splitlines() if x.startswith(('TIME', 'certificate_produce', 'COUNT', 'HOLD', 'COMMON_STOP'))]
    print(time.strftime('LOOK %Y-%m-%dT%H:%M:%S'), tag, 'rc', r.returncode, '|', ' ; '.join(keep), flush=True)
    if r.returncode != 0 or not keep:
        bad += 1
        if bad == 2:
            print('WAIT_RESULT UNREADABLE', text[-300:], flush=True)
            sys.exit(0)
        time.sleep(step * 60)
        continue
    bad = 0
    count = re.search(r'^COUNT certificate (\d+) (\d+)', text, re.M)
    if (re.search(r'^(HOLD|COMMON_STOP) PRESENT', text, re.M) or re.search(r'^TIME \d+ PARENT \d+ False', text, re.M)
            or re.search(r'^certificate_produce \d+ False', text, re.M) or count is None or int(count[1]) >= 5858):
        print('WAIT_RESULT CHANGED', flush=True)
        sys.exit(0)
    time.sleep(step * 60)
print('WAIT_RESULT LOOKS_USED', flush=True)
