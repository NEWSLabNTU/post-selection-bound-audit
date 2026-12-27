"""Scale my measured development runs to the held-out counts.  Reads saved records only.  usage: estimate.py"""
import json, re
from pathlib import Path
T5 = Path(__file__).resolve().parents[3]
R = T5 / 'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'
runs = {}
name = None
for line in (R / 'heldout_s08_01.txt').read_text(encoding='utf-8').splitlines():
    m = re.match(r'== (formal|certificate)_(s0\d)', line)
    if m:
        name = m.group(1) + '_' + m.group(2)
    if name and line.startswith("{'actions'"):
        runs[name] = json.loads(line.replace("'", '"'))
disk = (R / 'heldout_disk_01.txt').read_text(encoding='utf-8')
size = {k: int(v) for k, v in re.findall(r'prod_(\w+_s0\d) 2915 (\d+)', disk)}
lab = int(re.search(r'/home/thsxw/labdrive_home +\d+ +\d+ +(\d+)', disk).group(1))
local = int(re.search(r'^/ +\d+ +\d+ +(\d+)', disk, re.M).group(1))
W, A = 4817, 4975485
ra, rw = A / 2563170, W / 2915
print('ratio actions %.3f windows %.3f' % (ra, rw))
tot = {}
for k in sorted(runs):
    h = runs[k]['since_go_s'] / 3600
    tot[k] = h * ra
    print('%s dev %.1f h -> held-out %.1f h, dev %.1f GB -> held-out %.1f GB' % (k, h, h * ra, size[k] / 1e9, size[k] * ra / 1e9))
f = (3 * tot['formal_s06'], 3 * tot['formal_s07'])
c = (3 * tot['certificate_s06'], 3 * tot['certificate_s07'])
print('three formal %.1f to %.1f h; three certificate %.1f to %.1f h; all six %.1f to %.1f h' % (f + c + (f[0] + c[0], f[1] + c[1])))
g = size['formal_s06'] * ra / 1e9
print('one ledger %.1f GB, three %.0f GB, six %.0f GB; lab drive free %.0f GB; 118 local free %.0f GB; left with one ledger %.0f GB, with two %.0f GB' % (g, 3 * g, 6 * g, lab / 1e9, local / 1e9, local / 1e9 - g, local / 1e9 - 2 * g))
print('inputs dev 5.9 GB -> held-out %.1f to %.1f GB; build dev 428 s -> %.0f to %.0f min' % (5894250831 * rw / 1e9, 5894250831 * ra / 1e9, 428.3 * rw / 60, 428.3 * ra / 60))
print('listed actions over 1 mm at the development rate: %.0f to %.0f per seed' % (2127 * ra, 2475 * ra))
