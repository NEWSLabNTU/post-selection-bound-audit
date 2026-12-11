"""Rule 13: every tool call of the agents of one workflow run, against the files named in that agent's own prompt.

Reads only this session's agent records in the given transcript folder (names listed, not searched).  Allowed for an agent: Read of a listed
file, Grep with path equal to one listed file, and the structured-output hand-back.  Everything else is printed as OUT_OF_SCOPE, in full.

usage: python -I -B audit_review_agents.py TRANSCRIPT_DIR"""
import collections, hashlib, json, os, re, sys

folder = sys.argv[1]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
norm = lambda p: os.path.normpath(str(p)).replace('\\', '/').lower()
HAND_BACK = ('StructuredOutput', 'SubagentHandback')
total = collections.Counter()
outside = agents = 0
for name in sorted(os.listdir(folder)):
    if not re.fullmatch(r'agent-[0-9a-z-]+\.jsonl', name):
        continue
    agents += 1
    with open(os.path.join(folder, name), 'rb') as f:
        raw = f.read()
    records = []
    for ln in raw.decode('utf-8', 'replace').split('\n'):
        if ln.strip():
            records.append(json.loads(ln))
    first = next(r for r in records if r.get('type') == 'user')['message']['content']
    prompt = first if isinstance(first, str) else '\n'.join(c.get('text', '') for c in first if isinstance(c, dict))
    start = prompt.index('For you the named scope is EXACTLY')
    stop = prompt.index('- Tools allowed', start)
    named = {norm(m.group(1)) for m in re.finditer(r'^- (D:/\S+)', prompt[start:stop], re.M)}
    calls, done = collections.Counter(), set()
    for r in records:
        content = (r.get('message') or {}).get('content') if r.get('type') == 'assistant' else None
        for c in content if isinstance(content, list) else ():
            if not isinstance(c, dict) or c.get('type') != 'tool_use' or c['id'] in done:
                continue
            done.add(c['id'])
            tool, inp = c['name'], c.get('input') or {}
            calls[tool] += 1
            ok = (tool in HAND_BACK or (tool == 'Read' and norm(inp.get('file_path')) in named)
                  or (tool == 'Grep' and inp.get('path') and norm(inp['path']) in named and not inp.get('glob')))
            if not ok:
                outside += 1
                print('OUT_OF_SCOPE %s %s %s' % (name, tool, json.dumps(inp, ensure_ascii=False)))
    total += calls
    print('AGENT %s bytes=%d sha256=%s named_files=%d calls=%s' % (name, len(raw), hashlib.sha256(raw).hexdigest(), len(named), dict(sorted(calls.items()))))
print('SCOPE compared: every recorded tool call (tool and path). Not compared: what an agent did without a tool call.')
print('RESULT %s agents=%d calls=%d out_of_scope=%d by_tool=%s' % ('PASS' if agents and not outside else 'FAIL', agents, sum(total.values()), outside, dict(sorted(total.items()))))
sys.exit(0 if agents and not outside else 10)
