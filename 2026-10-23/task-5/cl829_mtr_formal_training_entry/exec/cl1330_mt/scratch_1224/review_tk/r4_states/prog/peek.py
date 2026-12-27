import json, sys
x = json.loads(open(sys.argv[1], encoding='utf-8').readline())
for n in x['d']['new']:
    print({k: v for k, v in n.items() if k != 'handed'}, n['handed']['failure'], sorted(n['handed']['receipts']))
