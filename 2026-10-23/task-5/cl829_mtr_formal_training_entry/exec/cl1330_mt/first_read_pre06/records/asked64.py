"""My own session record only: the last text of each turn since 12-25 00:00 UTC, the lines that name the coordinator or ask something."""
import json

p = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1.jsonl'
last, out = None, []
for line in open(p, encoding='utf-8'):
    try:
        r = json.loads(line)
    except ValueError:
        continue
    if r.get('timestamp', '') < '2026-12-25' or r.get('isSidechain'):
        continue
    c = (r.get('message') or {}).get('content')
    if r.get('type') == 'assistant':
        for b in c if isinstance(c, list) else []:
            if b.get('type') == 'text' and b['text'].strip():
                last = (r['timestamp'][:16], b['text'])
    elif r.get('type') == 'user':
        human = isinstance(c, str) or any(b.get('type') == 'text' for b in c or [])
        if human and last:
            out.append(last)
            last = None
if last:
    out.append(last)
for at, t in out:
    if len(t) < 150:
        continue
    hit = [x.strip() for x in t.split('\n') if '统筹' in x or '？' in x or '请' in x]
    print('==', at, 'UTC, chars', len(t))
    for x in hit:
        print('   ', x[:260])
