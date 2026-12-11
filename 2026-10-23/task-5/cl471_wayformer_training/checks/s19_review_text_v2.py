"""Print, raw, the full claim, failure scenario and refuter's reasoning of named findings of a review result file.  Judges nothing.
usage: python -B checks/s19_review_text_v2.py RESULT_JSON ID..."""
import json
import pathlib
import sys

res = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
findings, verdicts = {}, {}
for r in res:
    v = r.get('result') or {}
    for f in v.get('findings') or []:
        findings[f['id']] = f
    for x in v.get('verdicts') or []:
        verdicts[x['id']] = x
for i in sys.argv[2:]:
    f, x = findings.get(i, {}), verdicts.get(i, {})
    print('=== %s %s %s:%s verdict=%s' % (i, f.get('severity'), f.get('file'), f.get('line'), x.get('verdict')))
    print('CLAIM: ' + str(f.get('claim')))
    print('SCENARIO: ' + str(f.get('failure_scenario'))[:900])
    print('REFUTER: ' + str(x.get('reasoning'))[:600])
