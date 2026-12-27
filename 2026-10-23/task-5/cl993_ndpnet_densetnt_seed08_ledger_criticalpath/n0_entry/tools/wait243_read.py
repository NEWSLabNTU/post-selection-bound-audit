"""Read-only watcher for 243: runs one saved read script through ssh_log.py every <seconds>, ends when <regex> is in its output (or the count given is reached), after <hours>, or after four failed reads in a row. Prints the last output's end.
Usage: wait243_read.py <script under T5> <regex> <seconds> <hours> [count]"""
import re, subprocess, sys, time
from pathlib import Path
T5 = Path(__file__).resolve().parents[3]; s, rx, sec, hours = Path(sys.argv[1]).resolve(), re.compile(sys.argv[2], re.M), int(sys.argv[3]), float(sys.argv[4]); n = int(sys.argv[5]) if len(sys.argv) > 5 else 1; t0, bad, r = time.time(), 0, ''
while time.time() - t0 < hours * 3600:
    p = subprocess.run([sys.executable, '-B', 'cl131_post_seed2_tools/phase_b/ssh_log.py', '10.4.42.243', '--script', str(s.relative_to(T5)).replace('\\', '/'), '--timeout', '90'], cwd=T5, capture_output=True, text=True, encoding='utf-8', errors='replace')
    r = p.stdout; bad = bad + 1 if p.returncode else 0
    if len(rx.findall(r)) >= n: print(time.strftime('%H:%M:%S'), 'SEEN\n' + r[-3500:]); sys.exit(0)
    if bad >= 4: print('four reads failed in a row', p.stderr[-400:]); sys.exit(3)
    time.sleep(sec)
print('TIME OVER\n' + r[-3000:]); sys.exit(4)
