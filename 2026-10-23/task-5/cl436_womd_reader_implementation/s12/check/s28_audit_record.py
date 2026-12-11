"""CL436: copy the workflow's returned answers into readable records, one file per lens and role. Judges nothing.

usage: s28_audit_record.py TASK_OUTPUT        the workflow's own output file (named by the task notification)
"""
import hashlib
import json
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parents[1]
raw = pathlib.Path(sys.argv[1]).read_bytes()
text = raw.decode('utf-8')
try:
    doc = json.loads(text)
except ValueError:
    doc, _ = json.JSONDecoder().raw_decode(text[text.index('{'):])
res = doc['result'] if 'result' in doc else doc
if isinstance(res, str):
    res = json.loads(res)
print('source', hashlib.sha256(raw).hexdigest(), len(raw), '| incomplete', res.get('incomplete'))
for r in res['results']:
    parts = {'found': [], 'check': []}
    for it in r['found']['items']:
        parts['found'].append('### %s | %s\n%s\n[inference] %s\n' % (it['id'], it['verdict'], it['answer'], it['inference']) + ''.join(
            '  - %s:%s | %s\n' % (e['file'].split('cl436_womd_reader_implementation')[-1], e['lines'], e['quote'][:200].replace('\n', ' / '))
            for e in it['evidence']))
    parts['found'].append('[problems] %r\n' % (r['found']['scope_or_tool_problems'],))
    for j in r['check']['judgements']:
        parts['check'].append('### %s | %s\n%s\n' % (j['id'], j['judgement'], j['correction']) + ''.join(
            '  - %s\n' % e[:280].replace('\n', ' / ') for e in j['evidence']))
    for it in r['check']['missed']:
        parts['check'].append('### MISSED %s | %s\n%s\n[inference] %s\n' % (it['id'], it['verdict'], it['answer'], it['inference']) + ''.join(
            '  - %s:%s | %s\n' % (e['file'].split('cl436_womd_reader_implementation')[-1], e['lines'], e['quote'][:200].replace('\n', ' / '))
            for e in it['evidence']))
    parts['check'].append('[problems] %r\n' % (r['check']['scope_or_tool_problems'],))
    for role, body in parts.items():
        out = S / 'records' / ('A01_audit_%s_%s.txt' % (r['key'], role))
        data = '\n'.join(body).encode('utf-8')
        with open(str(out), 'xb') as f:
            f.write(data)
        print(out.name, hashlib.sha256(data).hexdigest(), len(data),
              [x.get('judgement') for x in r['check']['judgements']] if role == 'check' else '')
