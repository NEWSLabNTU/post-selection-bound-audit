import json, sys
J = "C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1/subagents/workflows/wf_a4d6810a-146/journal.jsonl"
seen = 0
for l in open(J, encoding='utf-8'):
    x = json.loads(l)
    if x['type'] != 'result':
        continue
    seen += 1
    if len(sys.argv) > 1 and int(sys.argv[1]) != seen:
        continue
    r = x['result']
    print('=====', seen, x['agentId'])
    for f in r['findings']:
        print('\n[%s] %s\n%s\nEVIDENCE %s\nFIX %s' % (f['level'], f['where'], f['what'], f['evidence'][:1800], f['fix']))
    print('\nCHECKED'); print('\n'.join('- ' + c[:500] for c in r['checked']))
    print('\nNOT CHECKED'); print('\n'.join('- ' + c[:400] for c in r['not_checked']))
