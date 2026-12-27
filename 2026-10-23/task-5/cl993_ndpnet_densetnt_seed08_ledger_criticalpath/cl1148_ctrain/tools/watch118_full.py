"""PC watcher for the resumed C-train run on 118, read only; the run does not need it. Every 10 minutes the last lines of full.log after the last 'WAIT_START resume'; ends when an ALL_END stands after that line, or after 10 hours.
The ALL_END of the first start (11:14:23) does not count. Prints no table and no error value. Usage: watch118_full.py <out.txt, new>"""
import re, subprocess, sys, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(H.parents[1] / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402
out = Path(sys.argv[1]); out.open('x').close(); t0, bad = time.time(), 0
def after(log): L = log.splitlines(); k = [i for i, x in enumerate(L) if ' WAIT_START resume ' in x]; return L[k[-1]:] if k else None
assert after('a WAIT_START first pid 1\nb ALL_END x') is None and after('b ALL_END x\na WAIT_START resume pid 1\nc') == ['a WAIT_START resume pid 1', 'c']
while time.time() - t0 < 36000:
    p = subprocess.run(ssh('118', ['cat', '/home/thsxw/cl1148_ctrain/full.log']), capture_output=True, timeout=120); L = after(p.stdout.decode('utf-8', 'replace'))
    out.open('a', encoding='utf-8').write(f'--- PC {time.strftime("%H:%M:%S")} rc {p.returncode}\n' + ('no resume line yet\n' if L is None else '\n'.join(x[:260] for x in L[-6:]) + '\n'))
    if L and any(' ALL_END ' in x for x in L): print('ALL_END seen\n' + '\n'.join(x[:260] for x in L[-8:])); sys.exit(0)
    bad = bad + 1 if p.returncode or L is None else 0
    if bad >= 4: print('four readings without a log or a resume line'); sys.exit(3)
    time.sleep(600)
print('10 hours over'); sys.exit(4)
