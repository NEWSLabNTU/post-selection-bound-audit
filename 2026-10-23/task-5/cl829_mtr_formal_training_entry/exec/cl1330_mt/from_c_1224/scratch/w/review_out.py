import json, sys
J = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1/subagents/workflows/wf_e8b425a8-030/journal.jsonl'
seen = set(sys.argv[1:])
k = 0
for x in open(J, encoding='utf-8'):
    x = json.loads(x)
    if x.get('type') != 'result':
        continue
    k += 1
    if seen and str(k) not in seen:
        continue
    r = x['result']
    if isinstance(r, str):
        r = json.loads(r)
    print('#### RESULT', k, x.get('label') or x.get('key', '')[:12])
    for f in r['findings']:
        print('\n---', f['severity'], '|', f['title'], '\nWHERE', f['where'], '\nSEQ', f['sequence'], '\nLOSS', f['loss'], '\nREPRO', f['reproduction'][:1500], '\nREPAIR', f['repair'])
    print('\nRIGHT'); [print(' +', c[:400]) for c in r['checked_right']]
    print('NOT'); [print(' -', c[:400]) for c in r['not_checked']]
