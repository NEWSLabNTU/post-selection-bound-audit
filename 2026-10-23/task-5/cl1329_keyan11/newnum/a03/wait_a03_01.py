# -*- coding: utf-8 -*-
"""PC, research 11. Read-only looks at the K6 number a03 on 241 through ssh_log.py with status241_a03_01.sh.
Returns when the state line says one of the wanted words (DECIDED, FAULT, ENDED by default) or after two unreadable looks in a row.
usage: python -B wait_a03_01.py <T5> <first wait min> <step min> <looks> [words, comma separated]"""
import re, subprocess, sys, time
T, first, step, looks = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
words = (sys.argv[5] if len(sys.argv) > 5 else 'DECIDED,FAULT,ENDED').split(',')
bad = 0
time.sleep(first * 60)
for i in range(looks):
    r = subprocess.run([sys.executable, '-B', 'cl131_post_seed2_tools/phase_b/ssh_log.py', '10.4.42.241', '--script',
                        'cl1329_keyan11/newnum/a03/status241_a03_01.sh', '--timeout', '60'], cwd=T, capture_output=True, text=True, encoding='utf-8', errors='replace')
    text = r.stdout + r.stderr
    keep = [x for x in text.splitlines() if x.startswith(('MARK cache', 'MARK decision', 'MARK fault', 'GROUP', 'PROCESS', 'MEM', 'WATCH', 'A03_STATE', '[ssh_log]'))]
    print(time.strftime('LOOK %Y-%m-%dT%H:%M:%S'), '|', ' ; '.join(x[:420] for x in keep), flush=True)
    m = re.search(r'^A03_STATE (\w+)', text, re.M)
    if m is None:
        bad += 1
        if bad == 2:
            print('WAIT_RESULT UNREADABLE', text[-300:], flush=True)
            sys.exit(0)
    else:
        bad = 0
        if m.group(1) in words:
            print('WAIT_RESULT', m.group(1), flush=True)
            sys.exit(0)
    time.sleep(step * 60)
print('WAIT_RESULT STILL_RUNNING', flush=True)
