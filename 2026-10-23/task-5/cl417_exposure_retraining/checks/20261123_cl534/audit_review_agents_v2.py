"""Rule 13: every tool call of the agents of one workflow run, against the files named in that agent's own prompt.

Version 2, supersedes audit_review_agents.py, under note 02 r2 section B (own tool's parser).  Why, written before this run: version 1 took the
first user message as the prompt; the workflow harness puts the relayed user request first and the computed task second, with every line
indented (records/review_harness_v2_01_diag/output.txt).  Changed: the prompt is the one user message that holds the scope marker, and the
list lines may be indented.  Compared items and the rule are unchanged: no call is newly allowed.

usage: python -I -B audit_review_agents_v2.py TRANSCRIPT_DIR"""
import collections, hashlib, json, os, re, sys

folder = sys.argv[1]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
MARK = 'For you the named scope is EXACTLY'
norm = lambda p: os.path.normpath(str(p)).replace('\\', '/').lower()
HAND_BACK = ('StructuredOutput', 'SubagentHandback')
total = collections.Counter()
outside = agents = unparsed = 0
for name in sorted(os.listdir(folder)):
    if not re.fullmatch(r'agent-[0-9a-z-]+\.jsonl', name):
        continue
    agents += 1
    with open(os.path.join(folder, name), 'rb') as f:
        raw = f.read()
    records = [json.loads(ln) for ln in raw.decode('utf-8', 'replace').split('\n') if ln.strip()]
    prompts = []
    for r in records:
        if r.get('type') != 'user':
            continue
        c = (r.get('message') or {}).get('content')
        texts = [c] if isinstance(c, str) else [x.get('text', '') for x in c or [] if isinstance(x, dict) and x.get('type') == 'text']
        prompts += [t for t in texts if MARK in t and t.startswith('[Workflow harness')]
    if len(prompts) != 1:
        unparsed += 1
        print('UNPARSED %s task messages=%d' % (name, len(prompts)))
        continue
    start = prompts[0].index(MARK)
    stop = prompts[0].index('- Tools allowed', start)
    named = {norm(m.group(1)) for m in re.finditer(r'^[ \t]*- (D:/\S+)', prompts[0][start:stop], re.M)}
    if not named:
        unparsed += 1
        print('UNPARSED %s no named file' % name)
        continue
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
print('SCOPE compared: every recorded tool call (tool and path). Not compared: line ranges inside a named file; what an agent did without a tool call.')
good = bool(agents) and not outside and not unparsed
print('RESULT %s agents=%d calls=%d out_of_scope=%d unparsed=%d by_tool=%s' % ('PASS' if good else 'FAIL', agents, sum(total.values()), outside, unparsed, dict(sorted(total.items()))))
sys.exit(0 if good else 10)
