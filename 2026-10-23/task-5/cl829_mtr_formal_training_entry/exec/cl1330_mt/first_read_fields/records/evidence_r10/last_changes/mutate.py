"""A copy of the checker without the new rules, and the test of the records on it (only the new variants)."""
import sys
from pathlib import Path
F, M = Path(sys.argv[1]), Path(sys.argv[2])
t = (F / 'check_records40.py').read_text('utf-8')
def cut(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
cut("if t and t['model_minus_CV']['n'] > 4 and h['gate'] !=", "if False and h['gate'] !=")
cut("if None not in (a[k], b[k], c[k]) and a[k] + b[k] != c[k]:", "if False:")
cut("if any(None not in (c[x], c[y]) and c[x] > c[y] for", "if False and any(None not in (c[x], c[y]) and c[x] > c[y] for")
cut("if same and k not in ('C|F0', 'S|F0'):", "if False:")
cut("or any(len(x) != self.n or not np.isfinite(x).all() for x in v.values())", "or any(len(x) != self.n for x in v.values())")
cut("or not np.array_equal(on['M1'], on['N6|F0'])", "")
(M / 'check_records40.py').write_text(t, 'utf-8')
for k in ('KEYS33.txt', 'SHAPES40.txt'): (M / k).write_bytes((F / k).read_bytes())
r = (F / 'run_records40.py').read_text('utf-8').split('\n')
# keep the helpers and definitions; of the calls of variant() only the ones added last
want = ('its own row', 'told as an act', 'missing', 'Top-1 version', 'five hits', 'one act of', 'moved by one window')
head = "\n".join(r)
head = head.replace("def variant(name, arm, change, reason='', base=None):", "def variant(name, arm, change, reason='', base=None):\n    if not any(w in name + reason for w in %r): return" % (want,), 1)
(M / 'run_records40.py').write_text(head, 'utf-8')
