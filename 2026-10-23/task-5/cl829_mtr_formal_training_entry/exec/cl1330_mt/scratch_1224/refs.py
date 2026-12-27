"""Every file that the drafted delivery, the watch text, the interface, the plan and the four earlier deliveries name in backticks or in a claim: is it on D:?"""
import re
from pathlib import Path
M = Path(__file__).resolve().parent.parent; T5 = Path('D:/Codex/2026-10-23/task-5')
docs = [M/'first_read_final'/x for x in ('DRAFT_DELIVERY_20261224.md','WATCH_MTR_WOMD_FIRST_READ_20261224.md','INTERFACE_r2.md','ACCEPTANCE_PLAN_r2.md')] + sorted((M/'first_read_parent').glob('*.md')) + sorted((M/'first_read_fields').glob('*.md'))
for p in docs:
    t = p.read_text('utf-8'); miss = []
    names = set(re.findall(r'`([^`\n]{3,200})`', t)) | set(re.findall(r'^C\d+ \| \w+ \| ([^|]+?) \|', t, re.M))
    for n in names:
        n = n.strip().replace('\\', '/')
        if ' ' in n or '<' in n or '/' not in n and not re.search(r'\.(py|md|txt|json|sh|tsv|js|diff)$', n) or n.startswith(('/home', '/mnt', '--')): continue
        q = n[3:] if n.startswith('T5/') else n
        if not any(x.exists() for x in (T5/q, Path(q), p.parent/q, p.parent/'code'/q, p.parent/'records'/q, p.parent/'code/fit29'/q, p.parent/'watch'/q, p.parent/'rehearsal'/q, p.parent/'dress'/q, M/q)): miss.append(n)
    print(p.parent.name, p.name, 'named', len(names), 'not found by this look', sorted(miss)[:30])
