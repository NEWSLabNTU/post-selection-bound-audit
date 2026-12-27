"""My own session record only: messages that came in while I was working (queued ones), 12-25 05:25 to 12-26 05:15 UTC."""
import json

p = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1.jsonl'
for line in open(p, encoding='utf-8'):
    try:
        r = json.loads(line)
    except ValueError:
        continue
    if r.get('type') in ('user', 'assistant') or not '2026-12-25T05:25' <= r.get('timestamp', '') <= '2026-12-26T05:15':
        continue
    a = r.get('attachment') or {}
    t = r.get('content') if isinstance(r.get('content'), str) else a.get('prompt')
    t = t if isinstance(t, str) else json.dumps(t, ensure_ascii=False) if t else ''
    if ('Wayformer' in t or '统筹' in t) and '<task-notification' not in t[:40]:
        print('==', r['timestamp'][:16], r.get('type'), t[:1200], '\n')
