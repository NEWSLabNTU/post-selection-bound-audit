"""List the lines that differ between the refused r3 draft (kept as .refused01.txt) and the gated draft.

Usage: python -B diff_r3_refused.py <refused> <gated> <output>
"""
import difflib
import hashlib
import sys
from pathlib import Path

a, b, out = (Path(x) for x in sys.argv[1:4])
la = a.read_text(encoding='utf-8').split('\n')
lb = b.read_text(encoding='utf-8').split('\n')
lines = [f'refused {a.name} sha256 {hashlib.sha256(a.read_bytes()).hexdigest()} lines {len(la)}',
         f'gated {b.name} sha256 {hashlib.sha256(b.read_bytes()).hexdigest()} lines {len(lb)}']
changed = []
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, la, lb, autojunk=False).get_opcodes():
    if tag == 'equal':
        continue
    changed.append(f'{tag} refused {i1 + 1}-{i2} gated {j1 + 1}-{j2}')
    for x in la[i1:i2]:
        lines.append(f'- [{i1 + 1}] ' + x[:300])
    for x in lb[j1:j2]:
        lines.append(f'+ [{j1 + 1}] ' + x[:300])
lines.insert(2, 'changed blocks ' + str(len(changed)) + ': ' + '; '.join(changed))
with out.open('x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
print('\n'.join(lines[:3]))
