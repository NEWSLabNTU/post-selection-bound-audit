import json,sys
from pathlib import Path
t=Path(sys.argv[1]).read_text('utf-8'); i=t.index('"result": [')+10; d,_=json.JSONDecoder().raw_decode(t[i:])
for k,x in enumerate(d):
    for n,c in enumerate(x['result'].get('proposed_code',[]) or []) if isinstance(x['result'].get('proposed_code'),list) else [(0,x['result'].get('proposed_code'))]:
        c=c if isinstance(c,str) else json.dumps(c,ensure_ascii=False,indent=1); print(k,n,len(c),c[:120].replace('\n',' | '))
    print(k,[q for q in x['result']]); 
    if x['result'].get('contradictions'): print(json.dumps(x['result']['contradictions'],ensure_ascii=False,indent=1)[:6000])
