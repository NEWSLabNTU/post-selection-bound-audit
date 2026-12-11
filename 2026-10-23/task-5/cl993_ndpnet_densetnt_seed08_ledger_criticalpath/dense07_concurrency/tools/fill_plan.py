"""Fill {{SHA:<relative path>}} tokens of the acceptance plan draft with the files' SHA-256 and write the plan.

Usage: python -B fill_plan.py <dense07_concurrency folder> <draft> <plan>   (refuses to overwrite the plan)
"""
import hashlib
import re
import sys
from pathlib import Path

root, draft, plan = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
text = draft.read_text(encoding='utf-8')


def sub(m):
    p = root / m.group(1)
    d = hashlib.sha256(p.read_bytes()).hexdigest()
    print(f'{m.group(1)} {d}')
    return d


filled = re.sub(r'\{\{SHA:([^}]+)\}\}', sub, text)
assert '{{' not in filled
with plan.open('xb') as f:
    f.write(filled.encode('utf-8'))
print('plan', plan, 'sha256', hashlib.sha256(filled.encode('utf-8')).hexdigest())
