"""Replaces texts in the bodies, all or nothing. Usage: sub.py <file of pairs>   (a python file that defines R = {file: [(old, new), ...]})"""
import runpy, sys
from pathlib import Path
R = runpy.run_path(sys.argv[1])['R']
bad, new = 0, {}
for name, pairs in R.items():
    t = Path(name).read_text('utf-8')
    for a, b in pairs:
        n = t.count(a); bad += n != 1
        if n != 1: print('WRONG observed', n, 'expected 1 |', name, '|', a[:70])
        t = t.replace(a, b, 1)
    new[name] = t
print('pairs', sum(map(len, R.values())), 'wrong', bad)
if bad: sys.exit('nothing written')
for name, t in new.items(): Path(name).write_text(t, 'utf-8', newline='\n')
print('written')
