"""Write SHA256SUMS_CL1005.txt for every file under the task folder (except the list itself and __pycache__)."""
import hashlib
import os

ROOT = r'D:\Codex\2026-10-23\task-5\cl1005_multi_object_autobot_dev'
OUT = 'SHA256SUMS_CL1005.txt'
rows = []
for dp, dn, fn in os.walk(ROOT):
    dn[:] = sorted(d for d in dn if d != '__pycache__')
    for f in sorted(fn):
        rel = os.path.relpath(os.path.join(dp, f), ROOT).replace('\\', '/')
        if rel == OUT:
            continue
        rows.append('%s  %s' % (hashlib.sha256(open(os.path.join(dp, f), 'rb').read()).hexdigest(), rel))
with open(os.path.join(ROOT, OUT), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(rows) + '\n')
print(len(rows), 'files')
