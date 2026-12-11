#!/usr/bin/env python3
"""CL447: diag_scan_range_v1.py counted 264 calls where the saved scan said 260, and found an empty time.  Raw values only.

Prints every transcript record with a tool_use and no timestamp after the scan's since: where it stands, the times of the
timed records around it, its type and keys, and for each such call its id, name and the size of its input (not the input).
Reads only this session's transcript.
argv: <transcript .jsonl> <since, UTC>
"""
import json
import sys

sys.dont_write_bytecode = True
TRANSCRIPT, SINCE = sys.argv[1:3]
docs = []
for line in open(TRANSCRIPT, encoding='utf-8'):
    try:
        docs.append(json.loads(line))
    except ValueError:
        pass
start = max(i for i, d in enumerate(docs) if d.get('timestamp') and d['timestamp'] <= SINCE)
timed = [i for i, d in enumerate(docs) if d.get('timestamp')]
uses = {}
for i, d in enumerate(docs):
    c = (d.get('message') or {}).get('content')
    for x in c if isinstance(c, list) else []:
        if isinstance(x, dict) and x.get('type') == 'tool_use':
            uses.setdefault(x['id'], []).append(i)
n = 0
for i in range(start + 1, len(docs)):
    d = docs[i]
    c = (d.get('message') or {}).get('content')
    calls = [x for x in (c if isinstance(c, list) else []) if isinstance(x, dict) and x.get('type') == 'tool_use']
    if not calls or d.get('timestamp'):
        continue
    n += 1
    before = [j for j in timed if j < i][-1:]
    after = [j for j in timed if j > i][:1]
    print('RECORD #%d of %d type=%r keys=%s' % (i, len(docs), d.get('type'), sorted(d)))
    print('  previous timed=%s next timed=%s' % ([docs[j]['timestamp'] for j in before], [docs[j]['timestamp'] for j in after]))
    for x in calls:
        print('  call id=%s name=%s input_bytes=%d also_in_records=%s'
              % (x['id'], x.get('name'), len(json.dumps(x.get('input'))), [j for j in uses[x['id']] if j != i]))
print('untimed_records_with_calls=%d' % n)
