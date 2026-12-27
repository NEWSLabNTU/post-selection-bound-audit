"""Results of the second look. Usage: review_out2.py <order in the journal> [...]"""
import json, sys
J = 'C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1/subagents/workflows/wf_9fc9fcbd-fe0/journal.jsonl'
rows = [x for x in map(json.loads, open(J, encoding='utf-8')) if x.get('type') == 'result']
for k in map(int, sys.argv[1:]):
    r = rows[k - 1]['result']
    print('####', k)
    for f in r['findings']:
        print('\n---', f['severity'], '|', f['title'])
        for n in ('where', 'sequence', 'loss', 'reproduction', 'repair'):
            print(n.upper(), f[n])
    print('\nEARLIER')
    for f in r['earlier_findings']:
        print(' *', f['state'], '|', f['finding'][:160], '|', f['why'][:400])
    print('\nRIGHT')
    for x in r['checked_right']: print(' +', x[:500])
    print('NOT')
    for x in r['not_checked']: print(' -', x[:400])
