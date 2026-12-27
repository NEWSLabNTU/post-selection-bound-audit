"""Review 2. One function of the joint step is at fault while the members are written and again while check_extra39 repeats it.
Usage: extra2.py <seeds folder> <new folder>"""
import csv
import sys

from extra1 import W, d, dual, joint, out, state, write, N, X
import check_extra39
import check_statistics31
import endpoint39
import fields31
import mtr_parent29
import mtr_sink39 as sink
import paper24
import paper29
import profile39
import projection39
import staged_r9 as staged
from fit29 import executed29, fitted24, gain20, joint as J, tables21

stop = lambda *a, **k: (_ for _ in ()).throw(ValueError('made-up fault'))
three = [state(s, 'C') for s in d.SEEDS]


def second(f):
    """Raises for the second passing seed only."""
    n = []

    def inner(*a, **k):
        n.append(1)
        return stop() if len(n) == 2 else f(*a, **k)
    return inner


def supplement(root):
    p = root / N['supplement']
    if not p.exists():
        return 'no file'
    rows = list(csv.DictReader(p.read_text('utf-8').splitlines(), delimiter='\t'))
    return {r['member']: (sum(v == '' for v in r.values()), r['D_A_status']) for r in rows}


cases = [('none', None, None, None),
         ('main table raises', mtr_parent29, 'main_table', stop), ('supplement raises', mtr_parent29, 'supplement', stop),
         ('paper29.derive raises ValueError', paper29, 'derive', stop), ('executed29.close raises ValueError', executed29, 'close', stop),
         ('executed29.close raises for one seed', executed29, 'close', 'second'), ('executed29.attach_layout raises', executed29, 'layout', stop),
         ('executed29.described raises', executed29, 'described', stop),
         ('statistics raise', fields31, 'record', stop), ('mean of ratios raises', fields31, 'mean', stop), ('certificate_state raises', sink, 'certificate_state', stop),
         ('compare raises', staged, 'compare', stop), ('compare raises for the second seed', staged, 'compare', 'second'),
         ('compare raises for the joint row only', staged, 'compare', 'joint'),
         ('projection together raises', projection39, 'together', stop), ('projection read raises', projection39, 'read', stop), ('projection load refuses', projection39, 'load', lambda *a: (None, 'projection_identity')),
         ('profile together raises', profile39, 'together', stop), ('endpoint together raises', endpoint39, 'together', stop), ('endpoint pooled raises', endpoint39, 'pooled', stop),
         ('item 12a: stored ratios not put back', staged, 'stored_ratios', lambda *a: None)]
for i, (what, module, name, fault) in enumerate(cases):
    if module:
        right = getattr(module, name)
        make = lambda: fault if callable(fault) else second(right) if fault == 'second' else (lambda f, c, M, dd: right(f, c, M, dd) if dd is None else stop())
        setattr(module, name, make())
    try:
        r, p = joint(three)
        root = write(str(i), r, p, d.SEEDS)
        if module:
            setattr(module, name, make())
        code, bad, held = X.verdict(root, three)
    except Exception as e:
        root, code, bad, held = None, 'the joint step itself stops: %s %s' % (type(e).__name__, e), [], []
    if module:
        setattr(module, name, right)
    print('%-42s code %s | %s | held, not 12b: %s | supplement: blank cells and status %s | check_statistics31 %s' % (what, code, bad[:3], [x for x in held if '12b' not in x],
          root and supplement(root), root and check_statistics31.verdict(root / N['statistics'])[0]))
