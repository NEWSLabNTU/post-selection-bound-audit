#!/usr/bin/env python3
"""CL447: quote, with time, what this session told the user about slowing CL471's relay, and the user's own words.
Reads the session transcript only: text of assistant messages and of the user's messages (no tool output).
argv: <transcript .jsonl>"""
import json
import re
import sys

sys.dont_write_bytecode = True
KEY = re.compile(r'30 ?%|中转读取|one lane|一路|12\.4 ?s')
for line in open(sys.argv[1], encoding='utf-8'):
    try:
        d = json.loads(line)
    except ValueError:
        continue
    if d.get('type') not in ('assistant', 'user') or d.get('isMeta') or d.get('isCompactSummary'):
        continue
    c = (d.get('message') or {}).get('content')
    texts = [c] if isinstance(c, str) else [x.get('text', '') for x in (c or []) if isinstance(x, dict) and x.get('type') == 'text']
    for t in texts:
        if t.startswith('This session is being continued') or '<system-reminder>' in t[:40]:
            continue
        for part in t.split('\n'):
            if KEY.search(part):
                sys.stdout.buffer.write(('%s %s | %s\n' % (d.get('timestamp'), d['type'], part.strip()[:600])).encode('utf-8'))
