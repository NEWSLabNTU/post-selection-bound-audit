"""Recover, verbatim, the commands and raw outputs of the digest audit behind the errata (they were only in the transcript)."""
import json

P = r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\b7db7e46-e205-48cc-800c-56f818617dcc.jsonl'
uses = {}
for line in open(P, encoding='utf-8'):
    try:
        r = json.loads(line)
    except ValueError:
        continue
    ts = r.get('timestamp') or ''
    c = (r.get('message') or {}).get('content')
    if not ('2026-11-22T07:20:00' <= ts < '2026-11-22T07:44:30') or not isinstance(c, list):
        continue
    for x in c:
        if not isinstance(x, dict):
            continue
        if x.get('type') == 'tool_use':
            uses[x['id']] = (ts, json.dumps(x.get('input'), ensure_ascii=False, indent=1))
        elif x.get('type') == 'tool_result':
            t = x.get('content')
            t = t if isinstance(t, str) else json.dumps(t, ensure_ascii=False)
            if 'unmatched' in t or 'nearest' in t:
                u = uses.get(x.get('tool_use_id'), ('?', '?'))
                print('##### CALL', u[0])
                print(u[1].replace('\n', '\n'))
                print('##### RESULT', ts)
                print(t)
