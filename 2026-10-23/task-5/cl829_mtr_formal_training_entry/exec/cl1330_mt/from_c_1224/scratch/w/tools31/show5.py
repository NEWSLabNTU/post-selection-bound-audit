import json, sys
J = "C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1/subagents/workflows/wf_690f6e11-627/journal.jsonl"
seen = 0
for l in open(J, encoding='utf-8'):
    x = json.loads(l)
    if x['type'] != 'result':
        continue
    seen += 1
    if int(sys.argv[1]) != seen:
        continue
    r = x['result']
    print('=====', seen, x['agentId'])
    for f in r['findings']:
        print('\n[%s] %s\n%s\nEVIDENCE %s\nFIX %s' % (f['severity'], f['where'], f['claim'], f['evidence'][:1600], f['smallest_fix']))
    print('\nCONFIRMED'); print('\n'.join('- ' + c[:400] for c in r['confirmed']))
    print('\nOUTSIDE'); print('\n'.join('- ' + c[:400] for c in r['outside_scope']))
