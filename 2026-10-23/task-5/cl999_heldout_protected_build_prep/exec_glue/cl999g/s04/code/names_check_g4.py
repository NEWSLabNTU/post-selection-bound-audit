"""CL999G supplement 04: static undefined-global check (symtable, no execution) for every .py in a directory.

usage: python -I -B names_check_g4.py DIR
A name that a function or the module reads as global but that the module never binds and that is not a builtin is
reported.  exit 0 when none.
"""

import builtins
import symtable
import sys
from pathlib import Path

bad = 0
for path in sorted(Path(sys.argv[1]).glob('*.py')):
    src = path.read_text(encoding='utf-8')
    top = symtable.symtable(src, path.name, 'exec')
    bound = {s.get_name() for s in top.get_symbols() if s.is_assigned() or s.is_imported()}
    bound |= set(dir(builtins)) | {'__file__', '__name__', '__doc__'}
    missing = set()

    def walk(t):
        for s in t.get_symbols():
            if (s.is_global() or (t is top and s.is_referenced())) and s.get_name() not in bound:
                missing.add((s.get_name(), t.get_name()))
        for c in t.get_children():
            walk(c)

    walk(top)
    for name, where in sorted(missing):
        print('%-24s UNDEFINED %-28s in %s' % (path.name, name, where))
        bad += 1
    print('%-24s %s' % (path.name, 'OK' if not any(m for m in missing) else 'see above'))
print('NAMES %s' % ('PASS' if bad == 0 else 'FAIL'))
sys.exit(1 if bad else 0)
