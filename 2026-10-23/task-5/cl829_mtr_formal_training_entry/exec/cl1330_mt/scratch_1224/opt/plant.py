"""Scratch only: the one place that could be kept from the main table, tried in copies. Nothing under first_read_s_donor is touched."""
import sys
from pathlib import Path
root = Path(sys.argv[1])
def one(p, a, b):
    t = p.read_bytes().decode('utf-8')
    assert t.count(a) == 1, (p, t.count(a))
    p.write_bytes(t.replace(a, b).encode('utf-8'))
old = "    report['gain24']=fitted24.after_joint(products,report,ids)\n    report['gain24']=three.attach_executed(report,products,executed)\n"
new = "    try:                       # a fault of the supplement leaves the main table alone: mtr_parent29.close then says supplement absent\n        report['gain24']=three.attach_executed(dict(report,gain24=fitted24.after_joint(products,report,ids)),products,executed)\n    except Exception as e:\n        report['gain24']=None\n        report['gain24_failure']=type(e).__name__\n"
for t in ('opt', 'opt_bad'):
    one(root / t / 'code/staged_r11.py', old, new)
for t in ('now_bad', 'opt_bad'):
    p = root / t / 'code/fit29/fitted24.py'
    s = p.read_bytes().decode('utf-8')
    i = s.index('def after_joint('); j = s.index(':\n', i) + 2
    p.write_bytes((s[:j] + "    raise ValueError('planted')\n" + s[j:]).encode('utf-8'))
print('done')
