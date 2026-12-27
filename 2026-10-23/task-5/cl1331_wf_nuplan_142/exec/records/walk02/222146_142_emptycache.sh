nvidia-smi -L >/dev/null
R=/tmp3/thsxw_wf/wf1206_walk_02
/usr/bin/python3 -I -B - <<'P'
import json,re,os
r=json.load(open('/tmp3/thsxw_wf/wf1206_walk_02/service/ex/s20261006.opens.json'))
py=sorted({p for p in r['paths'] if p.endswith('.py') and os.path.isfile(p)})
own=[p for p in py if '/site-packages/' not in p and '/lib/python3' not in p]
lib=[p for p in py if p not in own]
print('own files',len(own),'library files',len(lib))
word=re.compile(r'empty_cache|set_per_process_memory_fraction|PYTORCH_(CUDA_)?ALLOC|max_split_size')
for p in own:
    for i,l in enumerate(open(p,errors='replace'),1):
        if word.search(l): print('OWN',p,i,l.strip()[:120])
print('own dirs',sorted({os.path.dirname(p) for p in own}))
for p in lib:
    n=sum(bool(word.search(l)) for l in open(p,errors='replace'))
    if n: print('LIB',p.split('site-packages/')[-1],n)
P
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader