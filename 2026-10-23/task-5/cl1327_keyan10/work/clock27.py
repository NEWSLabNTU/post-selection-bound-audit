from base27 import *
k=N/'dense'
orig=Y/'dense'
m=json.loads(t(orig/'OVERLAY.json'))
def source(n):return orig/n if (orig/n).exists() else U/n
assert len(m)==65 and all(h(source(n))==v for n,v in m.items())
patch=[]
def store_file(n,v):
 ast.parse(v,feature_version=(3,10))
 p=source(n)
 patch.append(diff(t(p),v,n))
 put(k/n,v)
 if n in m:m[n]=h(k/n)
 return h(k/n)
fix=d.parent/'cl1327_dense/k6r3/fixed19.py'
assert h(fix)=='b177bca95ed7159073c696d2b664f1cb39f0b886d7409c34603ec9fd760fbff7'
store_file('k6r3/fixed19.py',t(fix))
s=t(j(17))
s=change(s,'import numpy as np','from time import monotonic_ns\nimport numpy as np')
for name,line in [('fit','result=fit(r,D,scenes,actions,targets,speeds,observed,train)'),('refit','refit(r,design,scenes,actions,speeds,targets,D,result)'),('tap','tap(key,D,result,scenes,actions,targets)')]:
 s=change(s,'        '+line,'        if stamp is not None:t0=monotonic_ns()\n        '+line+'\n        if stamp is not None:stamp("'+name+'",t0,monotonic_ns())')
cap=store_file('k6r3/capture19.py',s)
s=change(t(j(16)),'''        def stamp(stage):
            times.append((stage,monotonic_ns()-ready))''','''        nested=[]
        def stamp(stage,start_ns=None,end_ns=None):
            if start_ns is None:
                times.append((stage,monotonic_ns()-ready))
            else:
                nested.append((stage,start_ns-ready,end_ns-ready))''')
s=change(s,"                check(len(runtime.original.write('first-stages',dict(pid=runtime.pid,",'''                check([k for k,_ in times]==["seed_start","score_both","controls","cross","independent"]*3+
                      ["joint_start","joint_checked","receipt_checked"])
                check([v[0] for v in nested]==["fit","refit","tap"]*6)
                # Children of score_both, not additional G intervals.
                for si in range(3):
                    lo=times[5*si][1]
                    hi=times[5*si+1][1]
                    for label,a,b in nested[6*si:6*si+6]:
                        check(lo<=a<=b<=hi)
                        lo=b
                check(len(runtime.original.write('first-stages',dict(pid=runtime.pid,
                    inside_score_ns=[(label,b-a) for label,a,b in nested],''')
series=store_file('k6r3/series19.py',s)
budget=store_file('budget21_r2.py',change(t(orig/'budget21_r2.py'),h(j(16)),series))
for n in ['runtime24.py','authority24.py']:
 store_file(n,change(t(orig/n),h(orig/'budget21_r2.py'),budget))
n='oracle/coverage24.py'
oracle=store_file(n,change(change(t(orig/n),h(j(16)),series),h(j(17)),cap))
put(k/'oracle/FILES.json',json.dumps({'coverage24.py':oracle},sort_keys=True))
put(k/'OVERLAY.json',json.dumps(m,sort_keys=True))
put(k/'delta.diff',''.join(patch))
assert all(h(k/n if (k/n).exists() else source(n))==v for n,v in m.items())
print(h(k/'OVERLAY.json'),h(k/'delta.diff'),h(k/'oracle/FILES.json'))
