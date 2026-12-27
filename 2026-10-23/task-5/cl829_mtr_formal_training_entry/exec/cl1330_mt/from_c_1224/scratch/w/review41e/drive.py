"""drive.py <new|old> <parts.json> <name> <faults json: {"faults":[],"mine":[],"extra":[]}> <answer> [spare]
Runs prelabel and seed 06 through the parent; prints the live hand-over."""
import json, sys
from lib import *
if __name__ == '__main__':
    which, parts, name, f, answer = sys.argv[1:6]
    x = Case(which, parts, name, json.loads(f), 'spare' in sys.argv[6:])
    rc, asked, said = x.entry('prelabel', None)
    rc, asked, said = x.entry('20261006', None if answer == '-' else answer)
    print(name, 'live exit', rc, 'asked', asked, 'last', said[-1])
    print('root', x.root, 'HANDED', x.handed.exists(), 'states', [p.name for p in x.states()])
