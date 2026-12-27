# -*- coding: utf-8 -*-
"""Research 11, CL1329. Arithmetic only: the registered budget rule ceil(I + 133.5 G) + 7200 <= 230400
with the first-group time of the revised tree E measured on 118 (synthetic rows, one process) and
the I of attempt a02 measured on 241. An extrapolation for 241, never a 241 measurement.
Usage: python -B budget_e2_01.py <wait_e2_118_01.out> <verify.txt of the mainline review> <out.txt (new)>
"""
import math, re, sys
from pathlib import Path

rec, ver, out = Path(sys.argv[1]).read_text(encoding='utf-8'), Path(sys.argv[2]).read_text(encoding='utf-8'), Path(sys.argv[3])
part = rec.split('#### full-size timing of the revised tree E')[1]
G = float(re.search(r'"G_seconds": ([0-9.]+)', part).group(1))
Gcpu = float(re.search(r'"G_cpu_seconds": ([0-9.]+)', part).group(1))
cache = float(re.search(r'"event": "cache".*?"seconds": ([0-9.]+)', part).group(1))
three = int(re.search(r'"three_bank_equivalent": (\d+)', part).group(1))
peak = int(re.search(r'"peak_anon_plus_bank": (\d+)', part).group(1))
m = re.search(r'241 a02 actual ([0-9.]+) ([0-9.]+) ', ver)
I, G_a02 = float(m.group(1)), float(m.group(2))
LIMIT, MARGIN, GROUPS = 230400, 7200, 133.5
need = math.ceil(I + GROUPS * G) + MARGIN
cap = (LIMIT - MARGIN - I) / GROUPS
O = ['G_118_revised_E_seconds %.6f' % G,
     'G_118_revised_E_cpu_seconds %.6f' % Gcpu,
     'one_seed_cache_118_seconds %.6f' % cache,
     'I_241_a02_seconds %.9f' % I,
     'G_241_a02_seconds %.6f' % G_a02,
     'need_seconds %d' % need,
     'need_hours %.2f' % (need / 3600),
     'limit_seconds %d' % LIMIT,
     'spare_seconds %d' % (LIMIT - need),
     'spare_hours %.2f' % ((LIMIT - need) / 3600),
     'G_cap_seconds %.2f' % cap,
     'G_spare_seconds %.2f' % (cap - G),
     'G_spare_percent %.1f' % (100 * (cap - G) / G),
     'run_part_hours %.2f' % ((I + GROUPS * G) / 3600),
     'peak_one_bank_bytes %d' % peak,
     'three_bank_equivalent_bytes %d' % three,
     'three_bank_equivalent_GiB %.2f' % (three / 2 ** 30)]
with out.open('x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(O) + '\n')
print('\n'.join(O))
