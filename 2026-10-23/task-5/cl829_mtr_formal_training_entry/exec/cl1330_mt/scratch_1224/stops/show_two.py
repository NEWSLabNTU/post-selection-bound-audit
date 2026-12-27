import json, sys
r = json.loads(open(sys.argv[1], encoding='utf-8').read())['result']
x = r[sys.argv[2]]
for i, f in enumerate(x['findings'], 1):
    print(i, f['weight'], f['confirmed'], '\n  SAYS', f['draft_says'][:420], '\n  CODE', f['code_says'][:900], '\n  READ', f['should_read'][:500])
print('CHECKED', *x['checked'], sep='\n - ')
