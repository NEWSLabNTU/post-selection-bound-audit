import json,sys
from pathlib import Path
Q=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/records/reviews_1224')
for f in sorted(Q.rglob('*.jsonl')):
    print('==',f.relative_to(Q))
    for l in f.read_text('utf-8').splitlines():
        try: x=json.loads(l)
        except Exception as e: print('bad',e); continue
        r=x.get('result',x)
        def d(v,n=0):
            if isinstance(v,dict): return {k:(len(z) if isinstance(z,(list,str)) else z) for k,z in v.items()}
            return type(v).__name__
        s=json.dumps(d(r),ensure_ascii=False)[:300]
        extra=''
        if isinstance(r,dict):
            for k,v in r.items():
                if isinstance(v,list) and v and isinstance(v[0],dict):
                    extra+=' %s:%d'%(k,len(v))
                    ks=[z for z in v[0] if z in('verdict','real','holds','stands','refuted','severity')]
                    for z in ks:
                        from collections import Counter
                        extra+=' %s=%s'%(z,dict(Counter(str(q.get(z)) for q in v)))
        print(x.get('type'),x.get('label',x.get('key','')) if not isinstance(x.get('key'),dict) else '',s,extra)
