import json, sys
t = open(sys.argv[1], encoding='utf-8').read()
i = t.index('[{') if '"result"' not in t[:200] else 0
try:
    d = json.loads(t)
    r = d['result'] if isinstance(d, dict) else d
    if isinstance(r, str): r = json.loads(r)
except Exception:
    r = json.JSONDecoder().raw_decode(t[i:])[0]
for j in r:
    print('=====', j['job'], '|', j['result']['verdict'])
    for k, f in enumerate(j['result']['findings'], 1):
        print('--- %d [%s] %s\nWHAT %s\nEVID %s\nFIX %s' % (k, f['severity'], f['where'], f['what'], f['evidence'], f['fix']))
