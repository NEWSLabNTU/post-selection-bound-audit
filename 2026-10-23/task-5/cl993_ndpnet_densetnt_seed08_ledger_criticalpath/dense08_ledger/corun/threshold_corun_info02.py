"""CL1017-12, information only (the launch threshold stays 3,732 MiB as agreed): the same derivation as
threshold_corun.py (T = 2*M + S) with the teacup1117 readings taken since THRESHOLD_CORUN_01.txt added.
Usage: <python> -B threshold_corun_info02.py <out (new)>
Added readings: the 'DRY card:' JSON of launch08_03_dry_01.txt and launch08_04_dry_01.txt, and the APP lines of
poll133_08_r2_01.txt (one reading per file: CarlaUE4 and deepsight python)."""
import json, re, sys
from pathlib import Path

D = Path(__file__).resolve().parents[1]
REC = D.parent / 'n0_entry/records'
t1 = (D / 'corun/THRESHOLD_CORUN_01.txt').read_text(encoding='utf-8')
M = int(re.search(r'^M (\d+) MiB', t1, re.M).group(1))
old = [tuple(map(int, m)) for m in re.findall(r'^READING \S+ carla (\d+) python (\d+) sum \d+$', t1, re.M)]
assert len(old) == 5, old
new = []
for name in ('launch08_03_dry_01.txt', 'launch08_04_dry_01.txt'):
    card = json.loads(next(x for x in (REC / name).read_text(encoding='utf-8').splitlines() if x.startswith('DRY card: '))[10:])
    c = [int(a['mem'].split()[0]) for a in card['cotenants'] if 'CarlaUE4' in a['name']]
    p = [int(a['mem'].split()[0]) for a in card['cotenants'] if 'deepsight' in a['name']]
    assert len(c) == len(p) == 1, (name, card['cotenants'])
    new.append((name, c[0], p[0]))
poll = (REC / 'poll133_08_r2_01.txt').read_text(encoding='utf-8')
c = [int(x) for x in re.findall(r'user=teacup1117 mem=(\d+)MiB .*CarlaUE4', poll)]
p = [int(x) for x in re.findall(r'user=teacup1117 mem=(\d+)MiB .*deepsight', poll)]
assert len(c) == len(p) == 1
new.append(('poll133_08_r2_01.txt', c[0], p[0]))
allr = old + [(a, b) for _, a, b in new]
cmax, pmax, smin = max(a for a, _ in allr), max(b for _, b in allr), min(a + b for a, b in allr)
S = cmax + pmax - smin
out = [f'NEW {n} carla {a} python {b} sum {a + b}' for n, a, b in new]
out += [f'readings {len(allr)} (5 from THRESHOLD_CORUN_01.txt + {len(new)} new)',
        f'S {S} MiB = {cmax} + {pmax} - {smin}', f'INFO_THRESHOLD_FREE_MIB {2 * M + S} = 2*{M} + {S} (not applied; launch uses 3732)']
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('\n'.join(out))
