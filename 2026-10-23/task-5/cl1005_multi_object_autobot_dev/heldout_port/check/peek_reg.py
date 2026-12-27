import json,sys,glob,os
R='D:/Codex/2026-10-23/task-5/cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/'
for p in sorted(glob.glob(R+'**/*',recursive=True)):
    if os.path.isfile(p): print(os.path.getsize(p),p[len(R):])
def r(x,k=0,m=4):
    if isinstance(x,dict): return {a:r(b,k+1,m) for a,b in list(x.items())[:30]} if k<m else '{%d}'%len(x)
    if isinstance(x,list): return [r(x[0],k+1,m),'..%d'%len(x)] if x else []
    return x if not isinstance(x,str) else x[:40]
d=json.load(open(R+'registered/contrasts_theta.json.indexed',encoding='utf-8'))
print(list(d), list(d['tables'])); t=d['tables']['N6-C-med']; print(list(t)); print(json.dumps(t['average'],ensure_ascii=False)[:1800]); print(r(d['bundles'][0]) if isinstance(d['bundles'],list) else r(d['bundles']))
