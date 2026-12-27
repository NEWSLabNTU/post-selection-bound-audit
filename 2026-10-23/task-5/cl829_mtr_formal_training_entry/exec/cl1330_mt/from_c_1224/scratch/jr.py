import json,sys
p=sys.argv[1]+'/journal.jsonl'
for l in open(p,encoding='utf-8'):
    z=json.loads(l)
    r=z.get('result')
    if isinstance(r,str):
        try:r=json.loads(r)
        except Exception:pass
    if isinstance(r,dict) and 'findings' in r:
        print('=====',z.get('agentId') or z.get('key'),'|',r['summary'][:1500])
        for f in r['findings']:print('--',f['severity'],f['file'].split('\\')[-2:],f['line'],'|',f['claim'],'\n     SCENARIO',f['scenario'][:900],'\n     FIX',f['fix'][:400])
    elif isinstance(r,dict):print('=====',json.dumps(r,ensure_ascii=False)[:6000])
