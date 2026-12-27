# -*- coding: utf-8 -*-
"""PC, research 11. Read-only looks at a job of mine on 243 through ssh_log.py until a word shows up in the last line of the reader; then returns.
usage: python -B wait5_01.py <T5> <reader script, relative to T5> <word> <first wait min> <step min> <looks>"""
import subprocess, sys, time
T, script, word, first, step, looks = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
time.sleep(first * 60)
for i in range(looks):
    r = subprocess.run([sys.executable, '-B', 'cl131_post_seed2_tools/phase_b/ssh_log.py', '10.4.42.243', '--script', script, '--timeout', '60'], cwd=T, capture_output=True, text=True, encoding='utf-8', errors='replace')
    last = (r.stdout + r.stderr).strip().splitlines(); print(time.strftime('%H:%M:%S'), ' ; '.join(last[-3:])[:900], flush=True)
    if any(word in x for x in last): print('ENDED', flush=True); sys.exit(0)
    time.sleep(step * 60)
print('STILL_RUNNING', flush=True)
