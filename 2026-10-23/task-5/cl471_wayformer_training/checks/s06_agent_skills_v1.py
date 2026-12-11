"""CL471 supplement 06: which skills did review agents load, and which of their commands was moved to the background?  Read-only."""
import json
import pathlib
import sys

root = pathlib.Path(sys.argv[1])
for p in sorted(root.rglob('agent-*.jsonl')):
    for line in p.read_text(encoding='utf-8', errors='replace').splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        msg = row.get('message') if isinstance(row.get('message'), dict) else {}
        c = msg.get('content')
        if not isinstance(c, list):
            continue
        for x in c:
            if not isinstance(x, dict):
                continue
            if x.get('type') == 'tool_use' and x.get('name') == 'Skill':
                print('SKILL', p.stem, row.get('timestamp'), (x.get('input') or {}).get('skill'))
            if x.get('type') == 'tool_result':
                body = json.dumps(x.get('content'), ensure_ascii=False)
                if 'running in background' in body.lower() or 'moved to the background' in body.lower():
                    print('BACKGROUNDED', p.stem, row.get('timestamp'), body[:300])
