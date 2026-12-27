"""compare.py <new|old> <run folder> : take HANDED and every STATE of a finished live seed away, close, compare field by field."""
import sys
from lib import *
x = Case(sys.argv[1], at=sys.argv[2])
live = J(x.handed)
to = x.aside(x.handed, *x.states())
rc, _, said = x.entry(S)
print('close exit', rc, {k: v for k, v in x.last().items() if k in ('state', 'category', 'rc', 'open', 'unlogged')})
if rc:
    print([json.loads(l) for l in sorted(x.admin.glob(S + '_*.out'))[-1].read_bytes().splitlines()][0])
    x.order()
    rc, _, said = x.entry(S)
    print('close with an order: exit', rc, x.last())
if x.handed.exists():
    for d in differ(live, J(x.handed)):
        print('  live / closed', d)
print('states', len(x.states()))
