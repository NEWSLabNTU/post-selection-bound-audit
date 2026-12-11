"""CL436: the r3 review's returned answers as readable records. Judges nothing.

usage: s40_review_record.py TASK_OUTPUT
"""
import collections
import hashlib
import json
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parents[1]
raw = pathlib.Path(sys.argv[1]).read_bytes()
doc = json.loads(raw.decode('utf-8'))
res = doc['result'] if 'result' in doc else doc
if isinstance(res, str):
    res = json.loads(res)
print('source', hashlib.sha256(raw).hexdigest(), len(raw), '| incomplete', res.get('incomplete'))
for one in res['results']:
    r, parts = one['r'], []
    for i, f in enumerate(r['findings'], 1):
        parts.append('### %s%02d | %s | %s\n[problem] %s\n[correct] %s\n' % (
            one['key'], i, f['severity'], f['where'], f['problem'], f['correct_statement'])
            + ''.join('  - %s\n' % e.split('cl436_womd_reader_implementation\\')[-1].replace('s12\\stage\\dev33\\', '')
                      for e in f['evidence']))
    parts.append('[problems] %r\n' % (r['scope_or_tool_problems'],))
    data = '\n'.join(parts).encode('utf-8')
    out = S / 'records' / ('A03_review_%s.txt' % one['key'])
    with open(str(out), 'xb') as f:
        f.write(data)
    print(out.name, hashlib.sha256(data).hexdigest(), len(data),
          dict(collections.Counter(f['severity'] for f in r['findings'])))
