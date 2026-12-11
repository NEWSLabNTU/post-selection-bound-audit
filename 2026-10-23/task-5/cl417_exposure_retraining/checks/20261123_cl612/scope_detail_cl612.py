"""CL612 rule 13: for the calls agent_scope_cl612_r2.py flagged OUTSIDE (record agent_scope_02), print each call's tool input in full and
the first 1,500 characters of what came back to the agent (the tool_result with the same tool_use_id), so the report can say what
appeared in the output.  Read-only on the transcripts.

usage: python -I -B scope_detail_cl612.py TRANSCRIPT.jsonl:N[,N...] [TRANSCRIPT.jsonl:N ...]   (N = the call number in agent_scope_02)"""
import json, os, sys

for arg in sys.argv[1:]:
    path, nums = arg.rsplit(':', 1)
    want = set(int(n) for n in nums.split(','))
    records = [json.loads(l) for l in open(path, encoding='utf-8') if l.strip()]
    calls, results = [], {}
    for rec in records:
        content = (rec.get('message') or {}).get('content')
        if not isinstance(content, list):
            continue
        for c in content:
            if not isinstance(c, dict):
                continue
            if rec.get('type') == 'assistant' and c.get('type') == 'tool_use':
                calls.append(c)
            elif rec.get('type') == 'user' and c.get('type') == 'tool_result':
                body = c.get('content')
                text = body if isinstance(body, str) else '\n'.join(x.get('text', '') for x in (body or []) if isinstance(x, dict))
                results[c.get('tool_use_id')] = text
    meta_path = path[:-len('.jsonl')] + '.meta.json'
    label = json.load(open(meta_path, encoding='utf-8')).get('description') if os.path.exists(meta_path) else '?'
    for i, c in enumerate(calls, 1):
        if i in want:
            out = results.get(c.get('id'), '<no result found>')
            print('CALL %s | %s | %03d %s' % (os.path.basename(path), label, i, c.get('name')))
            print('  INPUT %s' % json.dumps(c.get('input'), ensure_ascii=False)[:1500])
            print('  OUTPUT chars %d: %s' % (len(out), out[:1500].replace('\n', '\n          ')))
