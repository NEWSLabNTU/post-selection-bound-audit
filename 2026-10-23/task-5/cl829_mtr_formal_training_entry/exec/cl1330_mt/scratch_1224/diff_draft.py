import json,sys
from pathlib import Path
a,b=(json.loads(Path(p).read_text('utf-8')) for p in sys.argv[1:3])
def walk(x,y,at=''):
    if isinstance(x,dict) and isinstance(y,dict):
        for k in sorted(set(x)|set(y)): walk(x.get(k,'(none)'),y.get(k,'(none)'),at+'/'+k)
    elif x!=y: print(at,'|',json.dumps(x,ensure_ascii=False)[:110],'->',json.dumps(y,ensure_ascii=False)[:150])
walk(a,b)
