import json,sys
for l in open(sys.argv[1],encoding='utf-8'):
    j=json.loads(l)
    if j.get('type')!='result': continue
    r=j['result']; r=json.loads(r) if isinstance(r,str) else r
    print('=== not fixed:',[c for c in r['checked'] if not c['fixed']], 'checked',len(r['checked']))
    for i,p in enumerate(r['problems'],1):
        print('\n[%d] must=%s | %s\n WRONG: %s\n EVID: %s\n TEXT: %s'%(i,p['must_fix_before_handover'],p['where'],p['what_is_wrong'],p['evidence'],p['suggested_text']))
