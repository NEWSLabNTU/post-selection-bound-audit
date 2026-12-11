"""CL436 supplement 12, rule 13 for the audit agent, revision 3: every tool call in that agent's own record, with its path.

Why: s19 read the task file named by the notification, which is empty (0 calls: no evidence); s19_r2 was broken by shell
quoting and read nothing. This one reads the session's subagent record. The comparison is that of s19, and an empty
record is now printed as no evidence.

Opens one named file. Prints tool, path and pattern, no output.
"""
import collections
import json
import pathlib
import re
import sys

LOG = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\5fb93c94-6156-4b8b-95ec-a6e74bfd5adf'
                   r'\subagents\agent-a82eb101f445a0581.jsonl')
NAMED = r'd:/codex/2026-10-23/task-5/cl436_womd_reader_implementation/s12/stage/dev33'
calls, seen = [], set()
with open(str(LOG), encoding='utf-8') as f:
    for raw in f:
        try:
            r = json.loads(raw)
        except ValueError:
            continue
        c = (r.get('message') or {}).get('content')
        for x in c if isinstance(c, list) else ():
            if isinstance(x, dict) and x.get('type') == 'tool_use' and x['id'] not in seen:
                seen.add(x['id'])
                calls.append((x['name'], x.get('input', {})))
print('tool calls', len(calls), dict(collections.Counter(n for n, _ in calls)))
if not calls:
    print('no tool call parsed: no evidence about the scope')
    sys.exit(2)
inside = outside = other = 0
for name, i in calls:
    if name not in ('Read', 'Grep', 'Glob'):
        other += 1
        print('other  ', name, json.dumps(i, ensure_ascii=False)[:200])
        continue
    raw = str(i.get('file_path') or i.get('path') or '')
    p = re.sub(r'^/([a-z])/', r'\1:/', re.sub(r'/+', '/', raw.replace('\\', '/').lower()))
    pattern = str(i.get('pattern', '')) if name == 'Glob' else ''
    if (p == NAMED or p.startswith(NAMED + '/')) and '..' not in p and '..' not in pattern and ':' not in pattern:
        inside += 1
    else:
        outside += 1
        print('outside', name, raw, pattern)
print('path-taking calls inside the named directory', inside, '| outside', outside, '| calls of other tools', other)
