import json
J = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1/subagents/workflows/wf_427ba461-b87/journal.jsonl'
r, = [x['result'] for x in map(json.loads, open(J, encoding='utf-8')) if x.get('type') == 'result']
for f in r['earlier_findings']:
    print(' *', f['state'], '|', f['finding'][:120], '|', f['why'][:200])
print('RIGHT')
for x in r['checked_right']: print(' +', x[:420])
print('NOT')
for x in r['not_checked']: print(' -', x[:300])
