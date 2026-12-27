"""My own session record only: what the owner's own messages of 12-25 05:25 to 12-26 03:10 UTC say about Wayformer or from the coordinator."""
import json

p = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1.jsonl'
for line in open(p, encoding='utf-8'):
    try:
        r = json.loads(line)
    except ValueError:
        continue
    if r.get('type') != 'user' or r.get('isSidechain') or not '2026-12-25T05:25' <= r.get('timestamp', '') <= '2026-12-26T03:10':
        continue
    c = (r.get('message') or {}).get('content')
    t = c if isinstance(c, str) else '\n'.join(b.get('text', '') for b in c or [] if b.get('type') == 'text')
    if t.strip() and not t.startswith(('<task-notification', 'This session is being continued')) and ('Wayformer' in t or '统筹' in t):
        print('==', r['timestamp'][:16], t[:900], '\n')
