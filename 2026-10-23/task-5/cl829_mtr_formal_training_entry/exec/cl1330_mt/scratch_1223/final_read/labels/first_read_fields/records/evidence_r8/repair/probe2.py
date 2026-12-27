import sys
from pathlib import Path
import check_records38 as R
p = sorted(Path('runs').glob('probe_*'))[-1]
for f in sorted(p.iterdir()):
    if f.name.startswith('bad_'): print(f.name)
for bad, later in (('bad_C_with_the_S0_of_F_given_as31', 'C_with_the_S'), ('bad_F_with_one_deletion_of_one_w', 'F_with_one_d')):
    a = next(p.glob(bad[:20] + '*')); b = next(p.glob('later_*_' + later))
    v = R.verdict(a, b); print(a.name, '+', b.name, [x.name for x in b.iterdir()], '-> check_records38 exit', v[0], 'F refused for', v[1], '| C', v[2], v[3])
