"""Where the lines of the delivered version stand now. Usage: shift.py <old code> <new code>"""
import difflib
import sys
from pathlib import Path
a, b = map(Path, sys.argv[1:])
for f in ('staged_r11.py', 'seed41.py', 'check_records42.py', 'joint41.py', 'store41.py'):
    x, y = [(d / f).read_text('utf-8').splitlines() for d in (a, b)]
    print(f, len(x), len(y))
    for i, j, n in difflib.SequenceMatcher(None, x, y, autojunk=False).get_matching_blocks():
        if n:
            print('   %4d-%4d  +%d' % (i + 1, i + n, j - i))
