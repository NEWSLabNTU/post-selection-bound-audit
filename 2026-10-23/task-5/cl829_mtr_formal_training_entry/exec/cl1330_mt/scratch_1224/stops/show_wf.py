import json, sys
t = open(sys.argv[1], encoding='utf-8').read()
d = json.loads(t[t.index('{'):]) if not t.lstrip().startswith('{') else json.loads(t)
d = d.get('result', d)
if isinstance(d, str): d = json.loads(d)
part = sys.argv[2]
if part == 'read':
    for r in d['read'][int(sys.argv[3]):int(sys.argv[4])]:
        print('#####', r['file'][-6:], r['entries'], r['rows_covered'])
        for x in r['must_know']: print('-', x)
else:
    v = d['verified'][int(part)]
    print('checked', v['checked'], 'wrong', len(v['wrong']), 'missing', len(v['missing']), 'risks', len(v['top_risks']))
    a, b = int(sys.argv[3]), int(sys.argv[4])
    k = sys.argv[5]
    for x in v[k][a:b]:
        print('-', x if isinstance(x, str) else '%(id)s [%(field)s] WAS %(was)s || SHOULD BE %(should_be)s || WHY %(why)s' % x)
