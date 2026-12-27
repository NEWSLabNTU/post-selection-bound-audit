import re, sys
from hashlib import sha256
from pathlib import Path
T5 = Path('D:/Codex/2026-10-23/task-5')
text = Path(sys.argv[1]).read_text('utf-8')
body, block = text.split('```claims')
rows = {}
for z in block.split('```')[0].strip().splitlines():
    c = [q.strip() for q in re.split(r'(?<!\\)\|', z)]
    rows[c[0]] = c
bad = 0
for k, c in rows.items():
    if c[1] == 'nocode':
        continue
    p = T5 / c[2][3:].replace('\\', '/')
    assert 'ACCESS_LOG' not in p.name
    if not p.exists():
        print(k, 'ABSENT', p); bad += 1; continue
    if c[1] == 'sha':
        ok = sha256(p.read_bytes()).hexdigest() == c[3]; got = ''
    else:
        L = p.read_text('utf-8', 'replace').splitlines(); got = L[int(c[3]) - 1] if int(c[3]) <= len(L) else 'NO LINE'
        ok = re.search(r'contains "(.*)"$', c[4])[1].replace('\\|', '|') in got
    if not ok: bad += 1
    print(k, 'ok' if ok else 'WRONG', c[1], p.name, c[3][:12], '|', got[:330])
used = set(re.findall(r'\[([CN]\d\d)\]', body))
print('bad', bad, 'used not in rows', sorted(used - set(rows)), 'rows not used', sorted(set(rows) - used))
print('braces', re.findall(r'\{\{.*?\}\}', text))
