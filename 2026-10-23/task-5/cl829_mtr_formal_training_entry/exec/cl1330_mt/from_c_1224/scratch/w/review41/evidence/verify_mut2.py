"""Every change applies once and the changed file is still a program."""
import ast
from pathlib import Path
from mutations2 import M
W = Path(__file__).resolve().parent
for k, (what, edits) in M.items():
    text = {}
    for f, a, b in edits:
        t = text.get(f) or (W / 'snap2/first_read_parent' / f).read_text('utf-8')
        n = t.count(a)
        if n != 1: print('BAD', k, f, n)
        text[f] = t.replace(a, b)
    for f, t in text.items():
        try: ast.parse(t)
        except SyntaxError as e: print('SYNTAX', k, f, e)
print(len(M), 'looked at')
