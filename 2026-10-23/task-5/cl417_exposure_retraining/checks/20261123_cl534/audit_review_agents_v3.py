"""Rule 13 and rule 9: every tool call of a workflow's agents, against that agent's own prompt.  For runs in which agents may write.

Version 3, a new file beside v2, written before the run it audits.  v2's rule for Read and Grep is unchanged.  Added: Write is in scope only for
a path listed under the prompt's WRITE line, and only if the result says the file was created (an existing file overwritten is out of scope).

usage: python -I -B audit_review_agents_v3.py TRANSCRIPT_DIR"""
import collections, hashlib, json, os, re, sys

folder = sys.argv[1]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
MARK = 'For you the named scope is EXACTLY'
WRITE = 'You may create EXACTLY these new files'
END = '- Tools allowed'
norm = lambda p: os.path.normpath(str(p)).replace('\\', '/').lower()
HAND_BACK = ('StructuredOutput', 'SubagentHandback')
total = collections.Counter()
outside = agents = unparsed = created = 0
for name in sorted(os.listdir(folder)):
    if not re.fullmatch(r'agent-[0-9a-z-]+\.jsonl', name):
        continue
    agents += 1
    with open(os.path.join(folder, name), 'rb') as f:
        raw = f.read()
    records = [json.loads(ln) for ln in raw.decode('utf-8', 'replace').split('\n') if ln.strip()]
    prompts, results = [], {}
    for r in records:
        if r.get('type') != 'user':
            continue
        c = (r.get('message') or {}).get('content')
        parts = [{'type': 'text', 'text': c}] if isinstance(c, str) else [x for x in c or [] if isinstance(x, dict)]
        for x in parts:
            if x.get('type') == 'text' and MARK in x['text'] and x['text'].startswith('[Workflow harness'):
                prompts.append(x['text'])
            elif x.get('type') == 'tool_result':
                body = x.get('content')
                results[x.get('tool_use_id')] = body if isinstance(body, str) else json.dumps(body, ensure_ascii=False)
    if len(prompts) != 1:
        unparsed += 1
        print('UNPARSED %s task messages=%d' % (name, len(prompts)))
        continue
    t = prompts[0]
    start = t.index(MARK)
    stop = t.index(END, start)
    cut = t.find(WRITE, start, stop)
    listed = lambda s: {norm(m.group(1)) for m in re.finditer(r'^[ \t]*- (D:/\S+)', s, re.M)}
    readable = listed(t[start:stop if cut < 0 else cut])
    writable = listed(t[cut:stop]) if cut >= 0 else set()
    readable |= writable  # what it created, it may read back
    calls, done = collections.Counter(), set()
    for r in records:
        content = (r.get('message') or {}).get('content') if r.get('type') == 'assistant' else None
        for c in content if isinstance(content, list) else ():
            if not isinstance(c, dict) or c.get('type') != 'tool_use' or c['id'] in done:
                continue
            done.add(c['id'])
            tool, inp = c['name'], c.get('input') or {}
            calls[tool] += 1
            res = results.get(c['id'], '')
            ok = (tool in HAND_BACK or (tool == 'Read' and norm(inp.get('file_path')) in readable)
                  or (tool == 'Grep' and inp.get('path') and norm(inp['path']) in readable and not inp.get('glob'))
                  or (tool == 'Write' and norm(inp.get('file_path')) in writable and 'created successfully' in res))
            if tool == 'Write' and ok:
                created += 1
                print('CREATED %s %s' % (name, inp.get('file_path')))
            if not ok:
                outside += 1
                print('OUT_OF_SCOPE %s %s %s result=%s' % (name, tool, json.dumps(inp, ensure_ascii=False)[:1500], res[:200]))
    total += calls
    print('AGENT %s bytes=%d sha256=%s readable=%d writable=%d calls=%s' % (name, len(raw), hashlib.sha256(raw).hexdigest(), len(readable), len(writable), dict(sorted(calls.items()))))
print('SCOPE compared: every recorded tool call (tool, path, created or not). Not compared: line ranges inside a named file; what an agent did without a tool call.')
good = bool(agents) and not outside and not unparsed
print('RESULT %s agents=%d calls=%d out_of_scope=%d unparsed=%d created=%d by_tool=%s' % ('PASS' if good else 'FAIL', agents, sum(total.values()), outside, unparsed, created, dict(sorted(total.items()))))
sys.exit(0 if good else 10)
