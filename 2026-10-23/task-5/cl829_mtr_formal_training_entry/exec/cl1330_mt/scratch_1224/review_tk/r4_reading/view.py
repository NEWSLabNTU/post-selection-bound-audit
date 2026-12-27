"""What the look shows while HOLD_20261006_03 of counts_01 waits: a copy of the administrative files as they were then."""
import json, shutil, subprocess, sys
from pathlib import Path
here = Path(__file__).resolve().parent
old, new = here / 'counts_01/root', here / 'counts_01/as_it_waited'
for x in ('admin', 'orders'):
    (new / x).mkdir(parents=True)
for p in (old / 'admin').iterdir():
    n = p.name
    if not any(k in n for k in ('20261007_', '20261008_', 'joint', 'JOINT', 'HANDED', 'CHECK', 'ACCESS_20261007', 'ACCESS_20261008', 'STORE_20261007', 'STORE_20261008')) and n != 'EXIT_20261006_01.json' or n.startswith(('START_prelabel', 'EXIT_prelabel', 'prelabel')):
        shutil.copyfile(p, new / 'admin' / n)
for n in ('ORDER_20261006_01.json', 'ORDER_20261006_02.json'):
    shutil.copyfile(old / 'orders' / n, new / 'orders' / n)
r = subprocess.run([sys.executable, '-B', '-s', '-X', 'utf8', str(here / 'pkg/watch/look41.py'), str(new)], capture_output=True, text=True, encoding='utf-8')
print(r.returncode, r.stderr[-400:]); print(r.stdout)
