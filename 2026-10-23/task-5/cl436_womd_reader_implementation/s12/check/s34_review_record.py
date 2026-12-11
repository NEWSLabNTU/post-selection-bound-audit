"""CL436: the gap-table review's returned answers as readable records. Judges nothing.

usage: s34_review_record.py TASK_OUTPUT
"""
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
    for f in r['findings']:
        parts.append('### %s | %s\n[problem] %s\n[correct] %s\n' % (f['row'], f['judgement'], f['problem'], f['correct_statement'])
                     + ''.join('  - %s\n' % e for e in f['evidence']))
    parts.append('[problems] %r\n' % (r['scope_or_tool_problems'],))
    data = '\n'.join(parts).encode('utf-8')
    out = S / 'records' / ('A02_review_%s.txt' % one['key'])
    with open(str(out), 'xb') as f:
        f.write(data)
    print(out.name, hashlib.sha256(data).hexdigest(), len(data), '| findings', len(r['findings']))
