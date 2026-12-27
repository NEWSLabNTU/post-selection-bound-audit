import json
from pathlib import Path
from collections import Counter
B=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
for b in ('from_c_1224','from_c_1224_b'):
    for f in sorted((B/b).rglob('journal.jsonl')):
        out=[]
        labels={}
        for l in f.read_text('utf-8').splitlines():
            x=json.loads(l)
            if x.get('type')=='started': labels[x.get('key')]=x.get('label')
            r=x.get('result')
            if isinstance(r,dict):
                for k,v in r.items():
                    if isinstance(v,list) and v and isinstance(v[0],dict):
                        z=[q for q in v[0] if q in('real','holds','stands','refuted')]
                        out.append('%s %s %d %s'%(labels.get(x.get('key')),k,len(v),[dict(Counter(str(q.get(y)) for q in v)) for y in z] or ''))
        print(b,f.parent.name,f.stat().st_size,out)
