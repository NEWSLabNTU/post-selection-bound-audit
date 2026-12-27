"""PC, read only: waits until a line of one log on 118 matches a pattern, then prints the last lines. Usage: wait118_log.py <remote log> <regex> <seconds between readings> <hours> <lines>"""
import re, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402
log, pat, step, hours, n = sys.argv[1], re.compile(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]); t0, bad = time.time(), 0
while time.time() - t0 < hours * 3600:
    p = subprocess.run(ssh('118', ['tail', '-n', '400', log]), capture_output=True, timeout=120); L = p.stdout.decode('utf-8', 'replace').splitlines()
    if any(pat.search(x) for x in L): print(time.strftime('PC %FT%T seen')); print('\n'.join(x[:300] for x in L[-n:])); sys.exit(0)
    bad = bad + 1 if p.returncode else 0
    if bad >= 4: print('four readings failed', p.stderr.decode('utf-8', 'replace')[-300:]); sys.exit(3)
    time.sleep(step)
print('time over'); sys.exit(4)
