"""nospare.py <run folder> : F_endpoint_5 is sealed on the spare disk, no STATE names it (state 3 and 4 away), the spare disk is not there."""
import sys
from lib import *
x = Case('new', at=sys.argv[1])
x.aside(*x.states()[2:])
print('states left', [(p.name, J(p)['open']) for p in x.states()], 'on the lost disk', [str(p.relative_to(x.here)) for p in (x.here / 'spare_gone').rglob('F_*')], 'spare now', [str(p.relative_to(x.here)) for p in (x.here / 'spare').rglob('*')])
rc, _, said = x.entry(S)
print('close exit', rc); print(sorted(x.admin.glob(S + '_*.out'))[-1].read_text())
c = sorted(x.admin.glob('CHECK_%s_*.json' % S))[-1]
print(J(c)['out'][-400:])
