import json, sys
x = json.load(open(sys.argv[1], encoding='utf8'))
print(len(x['site']['suppressed'])); print('\n'.join(x['site']['suppressed']))
for s, v in x['seeds'].items(): print(s, len(v.get('suppressed') or {}))
