"""Disk still needed on 241 /mnt/evo by the three seeds' P7 output, from the sizes of seed 06's sealed sets (READ_BEFORE_S07_241.txt) and the segments of its release."""
import json, re
from pathlib import Path
D = Path(__file__).resolve().parents[1]
t = (D / 'records/READ_BEFORE_S07_241.txt').read_text(encoding='utf-8')
free = int(re.search(r'Avail\n(\d+)', t).group(1))
got = {m[1]: int(m[0]) for m in re.findall(r'^(\d+)\t\S+/s06_(\S+)$', t, re.M)}
segs = json.loads((D / 'records/RELEASE_P7_S06_LATER_from_241.json').read_text())['segments']
names = [s['output'].rsplit('/s06_', 1)[1] for s in segs]
kind = {k: max(v for n, v in got.items() if n.startswith(k + '_')) for k in ('N1', 'N1b', 'N2')}
size = lambda n: got['full_actions'] if n == 'full_actions' else got['zero_gates'] if 'zero' in n else kind[n.split('_')[0]]
for i, n in enumerate(names): print(i, n, '%.1f GB' % (size(n) / 1e9))
whole = sum(map(size, names)) + got['reference_xy30']
rest06 = sum(size(n) for n in names[7:]) - got.get('N1b_a1', 0)
print('one seed %.1f GB; rest of 06 %.1f; free %.1f' % (whole / 1e9, rest06 / 1e9, free / 1e9))
print('free after 06 %.1f, after 07 %.1f, after 08 %.1f GB' % tuple((free - rest06 - k * whole) / 1e9 for k in (0, 1, 2)))
