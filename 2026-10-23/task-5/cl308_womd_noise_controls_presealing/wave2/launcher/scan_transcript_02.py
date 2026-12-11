"""Read-only follow-up to scan_transcript.py (which is unchanged): what preceded the 10:33:25 local rm of fetched/final,
and where d4d6a83d occurs in the transcript in any record type."""
import json

P = r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\b7db7e46-e205-48cc-800c-56f818617dcc.jsonl'
RM_AT = '2026-11-22T02:33:25.842Z'
LO = '2026-11-22T01:30:00'
results, uses = {}, []
for line in open(P, encoding='utf-8'):
    try:
        r = json.loads(line)
    except ValueError:
        continue
    ts = r.get('timestamp') or ''
    c = (r.get('message') or {}).get('content')
    if 'd4d6a83d' in line and ts >= '2026-11-22T06:30:00' and ts < '2026-11-22T07:40:00':
        i = line.index('d4d6a83d')
        print('MENTION', ts, r.get('type'), r.get('isCompactSummary', ''), line[max(0, i - 420):i + 420])
        print()
    if not isinstance(c, list):
        continue
    for x in c:
        if not isinstance(x, dict):
            continue
        if x.get('type') == 'tool_use' and LO <= ts < RM_AT:
            body = json.dumps(x.get('input'), ensure_ascii=False)
            if 'fetch' in body or 'final' in body:
                uses.append((ts, x['id'], body[:520]))
        elif x.get('type') == 'tool_result':
            results[x.get('tool_use_id')] = str(x.get('content'))[:900]
for ts, i, body in uses[-4:]:
    print('BEFORE-RM', ts, body)
    print('  RESULT', results.get(i))
