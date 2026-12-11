"""CL580 section 6: scope record of review workflow wf_6f80f788-94d (two agents; otherwise checks/s18_workflow_scope_v1.py).  Was: scope record of review workflow wf_9d33bcb6-d73 (built from checks/s17_agent_scope_v2.py; also allows Grep with one listed file path, as its prompts allowed).
Every tool call of every agent, from the agents' own transcripts (this session's record files, named directory, not recursive).
Allowed, fixed here: StructuredOutput; Read of a path listed under "Files:" in that agent's own prompt.  Anything else is listed as OUTSIDE.
usage: python -B checks/s17_agent_scope_v1.py WORKFLOW_TRANSCRIPT_DIR"""
import collections
import json
import pathlib
import re
import sys

D = pathlib.Path(sys.argv[1])
RULE = '13. **检索只在点名的范围内做。**'
norm = lambda p: str(p).replace('/', '\\').rstrip('\\').lower()
outside = agents = calls = 0
missing_rule = 0
for path in sorted(D.glob('agent-*.jsonl')):
    agents += 1
    rows = [json.loads(l) for l in path.read_text(encoding='utf-8').splitlines() if l.strip()]
    prompt = ''
    for r in rows:
        if r.get('type') == 'user' and not r.get('isMeta'):
            c = (r.get('message') or {}).get('content')
            t = c if isinstance(c, str) else ''.join(x.get('text', '') for x in c or [] if x.get('type') == 'text')
            t = re.sub(r'(?m)^  ', '', t)  # v2: the harness stores the prompt indented by two spaces
            if '\nFiles:\n' in t:
                prompt = t
                break
    allowed = set()
    if prompt:
        for line in prompt.split('\nFiles:\n', 1)[1].split('\n'):
            if not re.match(r'^[A-Za-z]:\\', line):
                break
            allowed.add(norm(line.strip()))
    if RULE not in prompt:
        missing_rule += 1
    tools, read = collections.Counter(), set()
    for r in rows:
        c = (r.get('message') or {}).get('content')
        if r.get('type') != 'assistant' or not isinstance(c, list):
            continue
        for x in c:
            if x.get('type') != 'tool_use':
                continue
            calls += 1
            tools[x['name']] += 1
            inp = x.get('input') or {}
            if x['name'] == 'StructuredOutput':
                continue
            if x['name'] == 'Grep' and norm(inp.get('path', '')) in allowed:
                read.add(norm(inp['path']))
                continue
            if x['name'] == 'Read' and norm(inp.get('file_path', '')) in allowed:
                read.add(norm(inp['file_path']))
                continue
            outside += 1
            print('OUTSIDE %s %s %s' % (path.stem, x['name'], json.dumps(inp, ensure_ascii=False)[:500]))
    print('AGENT %s listed=%d distinct_read=%d rule13=%s tools=%s' % (path.stem, len(allowed), len(read), RULE in prompt, dict(tools)))
print('AGENT_SCOPE agents=%d calls=%d outside=%d prompts_without_rule13=%d' % (agents, calls, outside, missing_rule))
sys.exit(1 if outside or missing_rule or agents != 2 else 0)
