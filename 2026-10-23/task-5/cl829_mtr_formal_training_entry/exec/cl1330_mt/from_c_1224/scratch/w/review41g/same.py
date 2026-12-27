"""The classes and functions of seed41 and parent41 before and after edit24: which differ."""
import ast, sys
from pathlib import Path
def parts(p):
    t = Path(p).read_text('utf-8')
    return {getattr(n, 'name', type(n).__name__ + str(i)): ast.get_source_segment(t, n) for i, n in enumerate(ast.parse(t).body)}
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
for f in ('seed41.py', 'parent41.py'):
    a, b = parts(Q / 'records/before24/code' / f), parts(Q / 'code' / f)
    names = lambda x: {k: v for k, v in x.items() if k[0].islower() or k in ('Seed', 'Truth')}
    a, b = names(a), names(b)
    print(f, 'same', sorted(k for k in a if a[k] == b.get(k)), 'differ', sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k)))
