import json,re,sys
from pathlib import Path
t=Path(sys.argv[1]).read_text('utf-8'); d=json.loads(t[t.index('{'):]) if not t.lstrip().startswith('{"') else json.loads(t)
d=d.get('result',d); v={x['title']:x for x in d['verdicts']}
for i,f in enumerate(d['findings'],1):
    w=v.get(f['title'],{}); print('#%d [%s|%s] real=%s %s\n  WHERE %s\n  EVID %s\n  SUGGEST %s\n  WHY %s\n  FIX %s\n'%(i,f['by'],f['severity'],w.get('real'),f['title'],f['where'][:260],f['evidence'][:520],f['suggest'][:500],w.get('why','')[:420],w.get('better_fix','')[:900]))
print(len(d['findings']),len(d['verdicts'])); print([c['covered'][-1800:] for c in d['covered'] if c['by']=='text'][0])
