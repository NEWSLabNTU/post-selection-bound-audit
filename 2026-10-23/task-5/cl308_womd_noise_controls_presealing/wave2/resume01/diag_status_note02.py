"""Diagnosis for note 02 r2 B.2 of make_status_note02.py's failure ('substring not found').  Raw values only.

usage: diag_status_note02.py WORKFLOW_RESULT
"""
import hashlib
import json
import pathlib
import re
import sys

data = pathlib.Path(sys.argv[1]).read_bytes()
text = data.decode('utf-8', 'replace')
print('bytes', len(data), 'sha256', hashlib.sha256(data).hexdigest())
print('first 300 characters', repr(text[:300]))
for m in list(re.finditer(r'"done"', text))[:3]:
    print('"done" at', m.start(), repr(text[max(0, m.start() - 120):m.start() + 40]))
try:
    obj = json.loads(text)
    print('json.loads type', type(obj).__name__, 'keys', sorted(obj))
    r = obj.get('result')
    print('result type', type(r).__name__, 'keys', sorted(r) if isinstance(r, dict) else repr(str(r)[:120]))
except ValueError as e:
    print('json.loads raised', repr(e))
