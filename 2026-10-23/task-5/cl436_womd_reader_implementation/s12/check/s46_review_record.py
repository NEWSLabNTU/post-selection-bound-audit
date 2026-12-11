"""CL436: the CL559-drafts review's returned answers (workflow wf_961812c4-951) as readable records. Judges nothing.
Derived from s40; changed: a verifier's verdict is printed under each finding; records are named A04_review_<key>.txt.

usage: s46_review_record.py JOURNAL_OR_TASK_OUTPUT
The input is either the workflow's task output (JSON with 'result') or its journal.jsonl (the last line holding a
'results' list is used).
"""
import collections
import hashlib
import json
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parents[1]


def load(p):
    raw = p.read_bytes()
    try:
        doc = json.loads(raw.decode('utf-8'))
        res = doc.get('result', doc) if isinstance(doc, dict) else doc
        if isinstance(res, str):
            res = json.loads(res)
        return raw, res
    except ValueError:
        pass
    found = None
    for line in raw.decode('utf-8').splitlines():
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        stack = [rec]
        while stack:
            x = stack.pop()
            if isinstance(x, dict):
                if isinstance(x.get('results'), list) and x['results'] and 'key' in x['results'][0]:
                    found = x
                stack.extend(x.values())
            elif isinstance(x, list):
                stack.extend(x)
    return raw, found


raw, res = load(pathlib.Path(sys.argv[1]))
print('source', hashlib.sha256(raw).hexdigest(), len(raw))
for one in res['results']:
    key, rv, vf = one['key'], one.get('review'), one.get('verify')
    parts = []
    if rv is None:
        parts.append('[review] none returned\n')
    else:
        verdict = {v['index']: v for v in (vf or {}).get('verdicts', [])}
        for i, f in enumerate(rv['findings']):
            v = verdict.get(i)
            parts.append('### %s%02d | %s | %s\n[claim] %s\n[problem] %s\n[correct] %s\n' % (
                key, i, f['severity'], f['where'], f['claim'], f['problem'], f['correct_statement'])
                + ''.join('  - %s:%s | %s\n' % (e['file'].replace('\\', '/').split('cl436_womd_reader_implementation/')[-1]
                                                 .replace('s12/stage/dev33/', ''), e['line'], e['text'])
                          for e in f['evidence'])
                + ('[verdict] %s | %s\n[verdict corrected] %s\n' % (v['verdict'], v['reason'], v['corrected_statement'])
                   + ''.join('  = %s:%s | %s\n' % (e['file'].replace('\\', '/').split('cl436_womd_reader_implementation/')[-1]
                                                    .replace('s12/stage/dev33/', ''), e['line'], e['text'])
                             for e in v['evidence']) if v else '[verdict] none\n'))
        parts.append('[checked correct]\n' + ''.join('  * %s\n' % c for c in rv['checked_correct']))
        parts.append('[problems] review %r | verify %r\n' % (rv['scope_or_tool_problems'],
                                                            (vf or {}).get('scope_or_tool_problems')))
    data = '\n'.join(parts).encode('utf-8')
    out = S / 'records' / ('A04_review_%s.txt' % key)
    with open(str(out), 'xb') as f:
        f.write(data)
    sev = collections.Counter(f['severity'] for f in (rv or {}).get('findings', []))
    ver = collections.Counter(v['verdict'] for v in (vf or {}).get('verdicts', []))
    print(out.name, hashlib.sha256(data).hexdigest(), len(data), dict(sev), dict(ver))
