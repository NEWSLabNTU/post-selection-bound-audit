"""PC only. Research 11, HP07-a05. Derive the read-only precheck ready05.sh from research 10's a04/ready.sh.
Same live checks as parent29.fresh(); the a04 prior-state block is the one bound into parent29.py.
One addition: the measured memory figure is printed before it is compared, so a hold names its number.

usage: python -I -B derive_ready_01.py <T5>
"""
import ast, hashlib, sys
from pathlib import Path

T = Path(sys.argv[1])
D = Path(__file__).resolve().parent
H = lambda b: hashlib.sha256(b).hexdigest()
s = (T / 'cl1329_keyan10/a04/ready.sh').read_bytes().decode()


def edit(s, a, b):
    assert s.count(a) == 1, (s.count(a), a)
    return s.replace(a, b)


for a, b in [('HP07-a04', 'HP07-a05'), ('pair1303_a04', 'pair1303_a05'), ('KEYAN10_HP07_A04_ORDER29', 'KEYAN11_HP07_A05_ORDER29')]:
    assert a in s
    s = s.replace(a, b)
inc = '    ' + (D / 'previous05.inc').read_text().strip() + '\n'
i = s.index("    uid=o[")
s = s[:i] + inc + s[i:]
s = edit(s, "    need(mem>=112*G)\n", "    print('mem',mem,112*G,flush=True)\n    need(mem>=112*G)\n")
body = s.split("<<'PY'\n")[1].split('\nPY\n')[0]
ast.parse(body, feature_version=(3, 10))
parent = (D / 'parent29.py').read_text()
f = lambda t: t[t.index('def fresh(o):'):t.index("    return dict(ts=time.time_ns()")]
assert f(body).replace("    print('mem',mem,112*G,flush=True)\n", '') == f(parent), 'precheck and parent differ in the live checks'
assert 'KEYAN10' not in s and 'HP07-a04.code' not in s
with (D / 'ready05.sh').open('x', newline='', encoding='utf-8') as w:
    w.write(s)
print('ready05.sh', H(s.encode()), len(s.encode()))
