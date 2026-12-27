"""The rule D1-D4 accepts a clean case and refuses each single violation."""
import copy
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import b10_float64 as B  # noqa: E402

row = lambda o, g: dict(window='w', q=0, order=o, gap32_m=g, gap64_m=1e-13, base_32_64_m=4e-5, moved_32_64_m=5e-5, changed32=int(g > 1e-3), changed64=0, top1_same32=True, top1_same64=True, kept_same64=True, layers=6)
rows = [row(0, .14), row(1, 2e-5), row(2, 3e-5)]
old = dict(rows=[dict(window='w', q=0, order=r['order'], informative=True, max_xy_m=r['gap32_m'], top1_same=True) for r in rows])
ctl = [[1.2, 1.3]]
bad = 0


def case(name, want, **edit):
    global bad
    r, c, o = copy.deepcopy(rows), copy.deepcopy(ctl), copy.deepcopy(old)
    for k, v in edit.items():
        if k == 'controls':
            c = v
        elif k == 'drop':
            r = r[1:]
        else:
            r[1][k] = v
    d = B.judge(r, c, o)
    good = (d['status'] == 'pass') if want is None else (d['status'] == 'fail' and not d['rules'][want])
    bad += not good
    print('PASS' if good else 'FAIL', name, d['rules'])


case('clean', None)
case('other single-precision value', 'D1', gap32_m=2.1e-5)
case('order missing', 'D1', drop=1)
case('double gap over the line', 'D2', gap64_m=1.1e-6)
case('double Top-1 changed', 'D2', top1_same64=False)
case('double kept set changed', 'D2', kept_same64=False)
case('control not visible', 'D2', controls=[[1e-5, 1e-6]])
case('double selection changed', 'D3', changed64=1)
for r in rows:
    r['base_32_64_m'] = 2e-4
case('another function in double precision', 'D4')
print('B10_JUDGE_TEST', 'PASS' if not bad else 'FAIL %d' % bad)
sys.exit(bool(bad))
