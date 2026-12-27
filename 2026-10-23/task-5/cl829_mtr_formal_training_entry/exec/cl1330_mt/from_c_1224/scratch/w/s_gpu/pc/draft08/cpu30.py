import os,subprocess
from pathlib import Path
def need(ok):
    if not ok:raise ValueError("cpu")
def effective_cpu():
    base=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/s_gpu/cg')
    sub,=[v[4:] for v in Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/s_gpu/proc/self/cgroup').read_text().splitlines() if v.startswith('0::/')]
    p=base/sub
    need(p.resolve(strict=True)==p and (base==p or base in p.parents))
    limit=len(os.sched_getaffinity(0))
    while True:
        if (p/'cpu.max').is_file():
            q,n=(p/'cpu.max').read_text().split()
            if q!='max':limit=min(limit,int(q)/int(n))
        if p==base:return limit
        p=p.parent

def current_cpu():
    rows=subprocess.check_output(['/usr/bin/vmstat','-n','1','4'],text=True,
        env=dict(LC_ALL='C',PATH='/usr/bin:/bin'),timeout=12).splitlines()
    cap=effective_cpu()
    keys=rows[1].split()
    data=[list(map(int,row.split())) for row in rows[3:]]
    need(len(data)==3 and all(len(r)==len(keys) for r in data))
    sums={k:sum(r[keys.index(k)] for r in data) for k in ('id','wa','si','so','bi','bo')}
    ready=cap*sums['id']>=2*100*len(data)
    ready=ready and not all(r[keys.index('si')]+r[keys.index('so')]>0 for r in data)
    return dict(ready=ready,capacity=cap,load=os.getloadavg()[0],interval_sums=sums)

