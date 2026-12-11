"""CL548 section 3: the workflow's raw result, saved and tabulated.  It judges nothing; every conclusion used is re-derived elsewhere.
usage: python -B checks/s17_workflow_summary_v1.py RESULT_JSON OUT_DIR_NAME_UNDER_records
Scope: the one result file of this session's own workflow run wf_82323a06-db4."""
import json
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
raw = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
doc = json.loads(raw)
if isinstance(doc.get('result'), str):
    doc = json.loads(doc['result'])
elif isinstance(doc.get('result'), dict):
    doc = doc['result']
D = H / 'records' / sys.argv[2]
D.mkdir()


def save(name, text):
    with open(D / name, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)


def short(path):
    return re.sub(r'^.*cl471_wayformer_training[\\/]', '', str(path)).replace('\\', '/')


save('result.json', json.dumps(doc, ensure_ascii=False, indent=1))
index = []
for r in doc['results']:
    if not r:
        index.append('LENS lost')
        continue
    f, c = r['found'], r['check']
    verdict = {v['id']: v for v in c['verdicts']}
    out = ['LENS %s findings=%d sites=%d verdicts=%d' % (r['lens'], len(f['findings']), len(f['sites']), len(c['verdicts']))]
    for x in f['findings']:
        v = verdict.get(x['id'], {})
        index.append('%s|%s|%s->%s|%s|142=%s|%s:%s|%s' % (r['lens'], x['id'], x['severity'], v.get('severity'), v.get('verdict'),
                                                         x['sent_to_142'], short(x['file']), x['line'], x['claim'].replace('\n', ' ')[:250]))
        out += ['', '### %s severity=%s sent_to_142=%s %s:%s' % (x['id'], x['severity'], x['sent_to_142'], short(x['file']), x['line'])]
        out += ['CLAIM ' + x['claim'], 'SCENARIO ' + x['scenario'], 'EVIDENCE ' + x['evidence'], 'KNOWN ' + x['already_ruled_or_known'],
                'HANDLING ' + x['suggested_handling'], 'VERDICT %s %s: %s' % (v.get('verdict'), v.get('severity'), v.get('reasoning')),
                'REDERIVE %s' % v.get('how_to_rederive')]
    for x in c['missed']:
        out += ['', '### MISSED ' + x]
        index.append('%s|MISSED|%s' % (r['lens'], x.replace('\n', ' ')[:350]))
    out += [''] + ['SITE_ERROR ' + x for x in c['site_errors']] + [''] + ['NOT_COVERED ' + x for x in f['not_covered']]
    save(r['lens'] + '.findings.txt', '\n'.join(out) + '\n')
    save(r['lens'] + '.sites.txt', '\n'.join('%s:%s %s' % (short(s['file']), s['line'], s['what'].replace('\n', ' ')) for s in f['sites']) + '\n')
save('index.txt', '\n'.join(index) + '\n')
print('\n'.join(index))
print('WORKFLOW_SUMMARY lenses=%d findings=%d confirmed=%d refuted=%d uncertain=%d' % (
    len(doc['results']), sum(len(r['found']['findings']) for r in doc['results'] if r),
    *[sum(1 for r in doc['results'] if r for v in r['check']['verdicts'] if v['verdict'] == k) for k in ('confirmed', 'refuted', 'uncertain')]))
