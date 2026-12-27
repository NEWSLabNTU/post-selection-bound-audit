"""CL1167 section 2: the S0 rows of item A on 118 (read only) to this PC, for the 118 against 243 comparison. New files only; digest on 118 equals digest here. Usage: python -B fetch118_s0.py"""
import datetime, hashlib, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(H.parents[1] / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402
log = (H / 'records/fetch118_s0_01.txt').open('x', encoding='utf-8', buffering=1)
def say(*a):
    for f in (sys.stdout, log): print(datetime.datetime.now().astimezone().isoformat(timespec='seconds'), *a, file=f)
for s in (20261006, 20261007, 20261008):
    for q in (1, 2):
        src = f'/home/thsxw/cl1147_118_abd/runs/a_{s}_p{q}'; d = H / f'data/s0_118/a_{s}_p{q}'; d.mkdir(parents=True)
        for name in ('S0_0.sqlite', 'timing.jsonl'):
            want = subprocess.run(ssh('118', ['sha256sum', f'{src}/{name}']), capture_output=True, timeout=120).stdout.decode().split()[0]
            with (d / name).open('xb') as f: r = subprocess.run(ssh('118', ['cat', f'{src}/{name}']), stdout=f, timeout=1200)
            got = hashlib.sha256((d / name).read_bytes()).hexdigest(); say(d.name, name, (d / name).stat().st_size, got, 'rc', r.returncode); assert r.returncode == 0 and got == want
say('FETCH_DONE 12 files')
