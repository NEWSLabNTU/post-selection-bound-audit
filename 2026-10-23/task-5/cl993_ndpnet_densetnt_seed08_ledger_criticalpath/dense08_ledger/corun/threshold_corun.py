"""CL1017-11: free-GPU-memory launch threshold for the DenseTNT 08 ledger on 133 GPU0 when sharing the card with other
accounts. Usage: python -B threshold_corun.py <out (new)>
  M  = largest per-process GPU memory of the 06/07 main-ledger processes on 133 (MAX lines of corun/MEM133_LEDGERS_01.txt,
       made by mem133_ledgers.py from the stored read133.sh readings).
  Co-tenant readings: every line naming a teacup1117 process with 'NNNN MiB' in the listed record files (one reading per
       file, the waiter log per poll). Per reading the two processes are summed.
  S  = (largest CarlaUE4 + largest deepsight python seen) - (smallest two-process sum seen): the most the two co-tenant
       processes could grow, from their smallest observed total to both at their largest observed sizes.
  T  = 2*M + S (MiB). At launch free >= T leaves room for our process at twice its observed size even if both
       co-tenant processes then grow by S.
"""
import re, sys
from pathlib import Path

D = Path(__file__).resolve().parents[1]
CP = D.parent
mem = (D / 'corun/MEM133_LEDGERS_01.txt').read_text(encoding='utf-8')
peaks = [int(x) for x in re.findall(r'^MAX seed 2026100[67]: (\d+) MiB', mem, re.M)]
assert len(peaks) == 2, peaks
M = max(peaks)
SOURCES = [CP / 'n0_entry/first_hour_01/job.log', CP / 'n0_entry/records/status_first_hour_01_b.txt',
           CP / 'n0_entry/records/status_first_hour_01_c.txt', D / 'records/wait08_20261211_01.log',
           CP / 'n0_entry/records/launch08_02_dry_01.txt']
pat = re.compile(r'(\d+), (/\S*teacup1117\S*), (\d+) MiB')
readings, out = [], []
for src in SOURCES:
    cur = None
    for i, line in enumerate(src.read_text(encoding='utf-8', errors='replace').splitlines(), 1):
        if line.startswith('=== POLL'):
            cur = None
        for pid, path, mib in pat.findall(line):
            if cur is None:
                cur = dict(src=f'{src.relative_to(CP)}:{i}', carla=None, py=None); readings.append(cur)
            cur['carla' if 'CarlaUE4' in path else 'py'] = int(mib)
readings = [r for r in readings if r['carla'] is not None and r['py'] is not None]
for r in readings:
    out.append(f"READING {r['src']} carla {r['carla']} python {r['py']} sum {r['carla'] + r['py']}")
cmax, pmax = max(r['carla'] for r in readings), max(r['py'] for r in readings)
smin = min(r['carla'] + r['py'] for r in readings)
S = cmax + pmax - smin
T = 2 * M + S
out += [f'M {M} MiB (06/07 ledger peaks {peaks})', f'S {S} MiB = {cmax} + {pmax} - {smin} over {len(readings)} readings',
        f'THRESHOLD_FREE_MIB {T} = 2*{M} + {S}']
body = '\n'.join(out) + '\n'
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print(body, end='')
