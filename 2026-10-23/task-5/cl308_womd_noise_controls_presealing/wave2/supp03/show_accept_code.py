"""Read-only: the code around every case-insensitive 'accept', the wjson writer, and the reader's file checks.

Wider than find_accept_code.py (which matched upper case only and is kept with its output): added because the reader may
take the receipt's path from a config, so that the name ACCEPT does not appear in its code.
"""
import hashlib
import pathlib
import re

W = pathlib.Path(__file__).resolve().parent.parent
D = W.parent
R = D.parent / 'cl436_womd_reader_implementation' / 'code' / 'womdr'


def show(p, title, wanted):
    b = p.read_bytes()
    t = b.decode('utf-8', 'replace').splitlines()
    print('##', title, p.relative_to(D.parent).as_posix(), hashlib.sha256(b).hexdigest())
    last = 0
    for i in sorted(wanted(t)):
        if i > last + 1:
            print('   ...')
        print('%4d %s' % (i, t[i - 1][:250]))
        last = i


def around(pattern, before, after):
    def f(t):
        out = set()
        for i, x in enumerate(t, 1):
            if re.search(pattern, x):
                out |= set(range(max(1, i - before), min(len(t), i + after) + 1))
        return out
    return f


show(D / 'wave1/code/cl308_gpu.py', 'writer of the receipt', around(r"'ACCEPT_%s|def cmd_accept|def accept|def wjson|import .*wjson|wjson =", 3, 5))
show(D / 'wave1/code/cl308_common.py', 'wjson', around(r'def wjson|def atomic|os\.replace\(|os\.link\(', 1, 8))
show(R / 'receipts.py', 'reader receipts', lambda t: set(range(1, min(len(t), 170) + 1)))
for p in sorted(R.rglob('*')):
    if p.is_file() and p.suffix in ('.py', '.json') and p.name != 'receipts.py':
        if re.search(r'(?i)accept', p.read_text(encoding='utf-8', errors='replace')):
            show(p, 'reader file naming accept', around(r'(?i)accept', 2, 3))
