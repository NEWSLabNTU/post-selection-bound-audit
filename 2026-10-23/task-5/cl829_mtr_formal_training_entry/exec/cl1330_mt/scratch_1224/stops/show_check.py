import json, sys
t = open(sys.argv[1], encoding='utf-8').read()
d = json.loads(t)['result']
for r in d[int(sys.argv[2]):int(sys.argv[3])]:
    x = r['result']
    print('=====', r['job'], len(x['findings']))
    for k, f in enumerate(x['findings'], 1):
        print('%d [%s] %s\n   SAYS %s\n   SHOULD %s\n   EV %s' % (k, f['weight'], f['where'][:230], f['says'][:330], f['should_say'][:900], f['evidence'][:420]))
    if len(sys.argv) > 4:
        print('CHECKED', x['checked'][:1500])
