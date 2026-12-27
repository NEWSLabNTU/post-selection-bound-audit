import json,sys
from pathlib import Path
t=Path(sys.argv[1]).read_text('utf-8')
i=t.index('[{"label"') if '[{"label"' in t else 0
d,_=json.JSONDecoder().raw_decode(t[i:]) if i or t.startswith('[') else (json.loads(t),0)
if isinstance(d,dict): d=d.get('result',d)
for k,x in enumerate(d):
    p=Path(sys.argv[2])/('map_%d.md'%k); a=x['result']; a=a['answer'] if isinstance(a,dict) and 'answer' in a else json.dumps(a,ensure_ascii=False,indent=1)
    p.write_text(a,'utf-8',newline='\n'); print(p.name,x['label'],len(a))
