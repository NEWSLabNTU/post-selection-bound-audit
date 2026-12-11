"""Diagnosis for note 02 r2 B.2 of scan_agent_calls.py's first output (332 of 332 Read calls OUTSIDE).

usage: diag_agent_scan.py WORKFLOW_DIR
Prints raw values from the stored transcripts only and passes no judgement: where the file-list marker occurs, the exact
characters after it, and the exact characters of the first Read path.
"""
import hashlib
import json
import pathlib
import sys

MARK = 'FILES YOU MAY READ:'
if len(sys.argv) != 2:
    sys.exit('usage')
for path in sorted(pathlib.Path(sys.argv[1]).glob('agent-*.jsonl')):
    data = path.read_bytes()
    print('#', path.name, hashlib.sha256(data).hexdigest())
    first_read = None
    for n, line in enumerate(data.decode('utf-8', 'replace').splitlines()):
        try:
            r = json.loads(line)
        except ValueError:
            continue
        c = (r.get('message') or {}).get('content')
        if isinstance(c, str):
            c = [{'type': 'text', 'text': c}]
        if not isinstance(c, list):
            continue
        for x in c:
            if not isinstance(x, dict):
                continue
            t = x.get('text', '') if x.get('type') == 'text' else ''
            if MARK in t:
                i = t.index(MARK)
                print('  marker line', n, 'role', (r.get('message') or {}).get('role'), 'text length', len(t), 'at', i,
                      'occurrences', t.count(MARK))
                print('    before', repr(t[max(0, i - 80):i]))
                print('    after ', repr(t[i:i + 280]))
            if x.get('type') == 'tool_use' and x.get('name') == 'Read' and first_read is None:
                first_read = x['input'].get('file_path')
                print('  first Read', n, repr(first_read))
