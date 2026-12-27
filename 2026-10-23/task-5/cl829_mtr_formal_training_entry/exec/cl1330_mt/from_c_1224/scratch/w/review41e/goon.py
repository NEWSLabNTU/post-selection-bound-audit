"""goon.py <new|old> <run folder> : the line 'all' for the rest; what the joint step says."""
import sys
from lib import *
x = Case(sys.argv[1], at=sys.argv[2])
rc, _, said = x.entry('all')
print('all: exit', rc, [(s['step'], s['state'], s.get('rc')) for s in said][-3:])
for p in sorted(x.admin.glob('JOINT_step_*.json')):
    j = J(p)
    print('joint', j['acceptance'], 'status', j['status'], sorted(q.name for q in Path(j['folder']).iterdir()))
    print(j['out'])
for p in sorted(x.admin.glob('joint_*.out')):
    print(p.name, p.read_text()[-600:])
