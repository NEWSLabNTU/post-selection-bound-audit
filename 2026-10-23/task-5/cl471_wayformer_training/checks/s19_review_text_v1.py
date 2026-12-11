"""Print, raw, the full claim, failure scenario and refuter's verdict of named findings of records/s18_review_2/result.json.  Judges nothing.
usage: python -B checks/s19_review_text_v1.py ID..."""
import json
import pathlib
import sys

H = pathlib.Path(__file__).resolve().parent.parent
res = json.loads((H / 'records/s18_review_2/result.json').read_text(encoding='utf-8'))
findings, verdicts = {}, {}
for r in res:
    v = r.get('result') or {}
    for f in v.get('findings') or []:
        findings[f['id']] = f
    for x in v.get('verdicts') or []:
        verdicts[x['id']] = x
for i in sys.argv[1:]:
    f, x = findings.get(i, {}), verdicts.get(i, {})
    print('=== %s %s %s:%s verdict=%s' % (i, f.get('severity'), f.get('file'), f.get('line'), x.get('verdict')))
    print('CLAIM: ' + str(f.get('claim')))
    print('SCENARIO: ' + str(f.get('failure_scenario')))
    print('REFUTER: ' + str(x.get('reasoning'))[:700])
