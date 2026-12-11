"""Read-only scan of this session's transcript: deletion commands since the CL477 message, and d4d6a83d mentions."""
import json
import re

P = r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\b7db7e46-e205-48cc-800c-56f818617dcc.jsonl'
DEL = re.compile(r'(?<![\w-])(rm|rmdir|del|Remove-Item|git clean)\s|rmtree\(|os\.(remove|unlink|rmdir)\(|\.unlink\(')
start = None
calls = n_calls = 0
results, hits, mentions = {}, [], []
for line in open(P, encoding='utf-8'):
    try:
        r = json.loads(line)
    except ValueError:
        continue
    m = r.get('message') or {}
    c = m.get('content')
    c = [{'type': 'text', 'text': c}] if isinstance(c, str) else (c if isinstance(c, list) else [])
    for x in c:
        if not isinstance(x, dict):
            continue
        kind = x.get('type')
        if start is None:
            if r.get('type') == 'user' and kind == 'text' and 'PROMPT_CL477_cl308_wave2_run.md' in x.get('text', ''):
                start = r.get('timestamp')
            continue
        if kind == 'tool_use':
            i = x.get('input', {})
            body = i.get('command') or i.get('content') or i.get('new_string') or ''
            n_calls += 1
            if DEL.search(body):
                hits.append((r.get('timestamp'), x['name'], x['id'], [l.strip()[:220] for l in body.splitlines() if DEL.search(l)]))
        elif kind == 'tool_result':
            results[x.get('tool_use_id')] = str(x.get('content'))[:260]
        elif kind == 'text' and r.get('type') == 'assistant' and 'd4d6a83d' in x.get('text', ''):
            t = x['text']
            i = t.index('d4d6a83d')
            mentions.append((r.get('timestamp'), t[max(0, i - 300):i + 400]))
print('scan starts after CL477 message at', start)
print('tool calls scanned', n_calls)
for ts, name, i, lines in hits:
    print('HIT', ts, name, lines, 'RESULT', results.get(i))
for ts, t in mentions:
    print('MENTION', ts, t)
