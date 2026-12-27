"""Prints the shell commands of this session on 12-12 between 21:10 and 21:45 that search recursively (grep -r, rg, find), verbatim, with the time and the size of their output."""
import json
import re
import sys
from pathlib import Path
src = Path.home() / '.claude/projects/D--Codex-NewsLab-RTX5090----/d3fc2c9a-8178-465a-a8fd-9d309c424866.jsonl'
calls, n = {}, 0
for line in src.open(encoding='utf-8'):
    try:
        d = json.loads(line)
    except ValueError:
        continue
    t = d.get('timestamp', '')
    if not '2026-12-12T13:10' <= t <= '2026-12-12T13:45':
        continue
    body = d.get('message', {}).get('content')
    for x in body if isinstance(body, list) else []:
        if x.get('type') == 'tool_use' and x.get('name') in ('Bash', 'PowerShell', 'Grep', 'Glob'):
            s = json.dumps(x['input'], ensure_ascii=False)
            if x['name'] in ('Grep', 'Glob') or re.search(r'grep -\w*r|\brg |find |Select-String|-Recurse', s):
                calls[x['id']] = 1
                n += 1
                print('=== %d CALL %s %s\n%s' % (n, t, x['name'], x['input'].get('command') or s))
        elif x.get('type') == 'tool_result' and x.get('tool_use_id') in calls:
            c = x.get('content')
            c = c if isinstance(c, str) else '\n'.join(y.get('text', '') for y in c if isinstance(y, dict))
            print('--- RESULT %s error=%s %d characters\n%s' % (t, x.get('is_error'), len(c), c[:1500]))
