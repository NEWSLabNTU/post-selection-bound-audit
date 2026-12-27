import json, sys
J = "C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1/subagents/workflows/%s/journal.jsonl" % (sys.argv[2] if len(sys.argv) > 2 else 'wf_eb7526b8-a78')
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
        print('\n[%s] %s\n%s\nEVIDENCE %s\nFIX %s' % (f['level'], f['where'], f['what'], f['evidence'][:1500], f['fix']))
    print('\nCHECKED'); print('\n'.join('- ' + c[:420] for c in r['checked']))
    print('\nNOT CHECKED'); print('\n'.join('- ' + c[:320] for c in r['not_checked']))
