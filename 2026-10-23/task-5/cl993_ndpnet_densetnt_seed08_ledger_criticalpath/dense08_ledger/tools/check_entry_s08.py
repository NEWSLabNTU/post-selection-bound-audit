"""Static checks of the seed-08 entry copy: the python copy parses, its expected_order literal has exactly the three seeds
with the census / 118 order digests, the shell copy passes bash -n, and its seed case admits 20261008.

Usage: python -B check_entry_s08.py <entry_s08 dir> <118 order record>
"""
import ast
import re
import subprocess
import sys
from pathlib import Path

d, rec = Path(sys.argv[1]), Path(sys.argv[2])
src = (d / 'predict_ledger_133.py').read_text(encoding='utf-8')
tree = ast.parse(src)
orders = None
for node in ast.walk(tree):
    if isinstance(node, ast.keyword) and node.arg == 'expected_order':
        orders = ast.literal_eval(node.value)
    if isinstance(node, ast.Assign) and any(getattr(t, 'id', None) == 'expected_order' for t in node.targets):
        orders = ast.literal_eval(node.value)
r118 = rec.read_text(encoding='utf-8')
m = re.search(r'^\d*:?([0-9a-f]{64})  /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final/order_20261008\.jsonl$', r118, re.M)
on118 = m.group(1)
run = d / 'run_ledger_133.sh'
b = subprocess.run(['bash', '-n', run.as_posix()], capture_output=True, text=True)
case = re.search(r'^case "\$SEED" in (.*?)\) ;;', run.read_text(encoding='utf-8'), re.M).group(1)
checks = [('ast parse', True, True), ('expected_order seeds', sorted(orders), [20261006, 20261007, 20261008]),
          ('order 08 equals the 118 file digest', orders[20261008], on118), ('bash -n rc', b.returncode, 0),
          ('seed case', case, '20261006|20261007|20261008')]
ok = True
for name, obs, exp in checks:
    ok = ok and obs == exp
    print(name, 'OK' if obs == exp else 'FAIL', obs)
print('RESULT', 'PASS' if ok else 'FAIL')
