import ast, difflib
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
for p in sorted(F.glob('*36.py')) + [F / 'staged_r7.py']:
    ast.parse(p.read_text('utf-8'))
a, b, c = [(F / x).read_text('utf-8').splitlines() for x in ('orig/staged.py', 'staged_r7.py', 'staged_r6.py')]
for x in (b, c):
    lost = [l[2:] for l in difflib.ndiff(a, x) if l.startswith('- ')]
    print(len(lost)); print('\n'.join('   ' + l for l in lost))
