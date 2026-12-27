from base26 import *
from hashlib import sha256
import difflib
K=Y/'dense'
k='k6r3/'
patches=[]
q=json.loads(t(R25/'dense/NUMERIC_OVERLAY.json'))
assert len(q)==65 and all(h(g(18) if n==k+'capture19.py' else U/n)==v for n,v in q.items())
def replace(s,a,b):
 assert s.count(a)==1,a
 return s.replace(a,b)
def changed(n,p,s):
 ast.parse(s,feature_version=(3,10))
 patches.extend(difflib.unified_diff(t(p).splitlines(True),s.splitlines(True),fromfile='prior/'+n,tofile='candidate/'+n))
 path=K/n
 put(path,s)
 if n in q:q[n]=h(path)
 return h(path)
cf=g(18)
s=replace(t(cf),'provider,short):','provider,short,stamp=None):')
s=replace(s,'    extra=retained_controls','    if stamp is not None:stamp("score_both")\n    extra=retained_controls')
s=replace(s,'    ids=[x["id"]','    if stamp is not None:stamp("controls")\n    ids=[x["id"]')
capture=changed(k+'capture19.py',cf,s)
sf=U/k/'series19.py'
s=replace(t(sf),'pin,base,oracle):','pin,base,oracle,stamp=None):')
s=replace(s,'        target,moves[s]=','        if stamp is not None:stamp("seed_start")\n        target,moves[s]=')
s=replace(s,'ordered,db,meta,target,False)','ordered,db,meta,target,False,stamp)')
s=replace(s,'        check(oracle.seed','        if stamp is not None:stamp("cross")\n        check(oracle.seed')
s=replace(s,'        # Reuse identical','        if stamp is not None:stamp("independent")\n        # Reuse identical')
s=replace(s,"    summary=main.joint","    if stamp is not None:stamp('joint_start')\n    summary=main.joint")
s=replace(s,'    return dict(cells=cells','    if stamp is not None:stamp("joint_checked")\n    return dict(cells=cells')
s=replace(s,'        runtime.cache_ready(ready-start)','''        times=[]
        def stamp(stage):
            times.append((stage,monotonic_ns()-ready))
        runtime.cache_ready(ready-start)''')
s=replace(s,'inputs,pin,base,oracle)','inputs,pin,base,oracle,stamp if index==0 else None)')
s=replace(s,"                check(choice in ('stop','full107'))",'''                check(choice in ('stop','full107'))
                # Closed first-group clock only, never an input to the decision.
                times.append(('receipt_checked',end-ready))
                cuts=[0]+[ns for label,ns in times]
                check(cuts==sorted(cuts) and len(times)==18)
                check(len(runtime.original.write('first-stages',dict(pid=runtime.pid,
                    decision=runtime.record,i_ns=ready-start,g_ns=end-ready,
                    spans_ns=[(label,ns-cuts[j]) for j,(label,ns) in enumerate(times)])))==64)
                runtime.checked()''')
series=changed(k+'series19.py',sf,s)
bf=U/'budget21_r2.py'
budget=changed(bf.name,bf,replace(t(bf),h(sf),series))
for name in ('runtime24.py','authority24.py'):
 f=U/name
 s=replace(t(f),h(bf),budget)
 if name=='authority24.py':
  s=replace(s,'def grant_ok(g,pin):',"def grant_ok(g,pin):\n    raise RuntimeError('inactive: new attempt and owner disposition required')")
 changed(name,f,s)
o=R25/'dense/oracle/coverage24.py'
oracle=changed('oracle/coverage24.py',o,replace(replace(t(o),h(sf),series),h(cf),capture))
put(K/'oracle/FILES.json',json.dumps({'coverage24.py':oracle},sort_keys=True))
put(K/'OVERLAY.json',json.dumps(q,sort_keys=True))
put(K/'delta.diff',''.join(patches))
for n,v in q.items():
 f=K/n
 assert v==h(f if f.exists() else U/n)
print('INACTIVE',h(K/'OVERLAY.json'),h(K/'delta.diff'),h(K/'oracle/FILES.json'))
print('I distinct. G covers 3*(startup/score/controls/cross/independent), joint prep, joint incl independent, cleanup + receipt. Clock I/O after decision. No application import, authorization or execution.')
