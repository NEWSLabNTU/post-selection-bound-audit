"""Offline check of the S5 history loader and process budget. No production input or process access."""
import ast
import hashlib
import io
import json
import sys
import textwrap
import types
from pathlib import Path
import numpy as np

root = Path("cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5")
a, b = root/"code", root/"lowmem_pc/code"
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def verify(tree, digest):
    path = tree/"FILES.json"
    assert sha(path)==digest
    items=json.loads(path.read_bytes())
    assert len(items)==72 and all(sha(tree/k)==v for k,v in items.items())
    return items

A=verify(a,"773ede7b55796c45b99527fbe43e0834d2e5a2b865de9abb748dde88cb1babd2")
B=verify(b,"fd9cfbee3bdb8c2b44788b9567bac41fb861472807b5f1ee99a8786914d2d746")
assert A.keys()==B.keys()
def path(suffix):
    k,=[key for key in A if key.endswith(suffix)]
    return k
main=path("/cl1257_main/main.py")
reader=path("/reader_r2.py")
core=path("/cl298/cl298_core.py")
assert {k for k in A if A[k]!=B[k]}=={"code.json",main,"host5.py"}
assert A[core]==sha(Path("cl1324_keyan10/dense/numeric_r3")/Path(*Path(core).parts[1:]))
print("72 files, 69 identical. DenseTNT a01 and S5 core:",A[core])

def need(value,*args):
    if not value:
        raise ValueError(args)
def nodes(src, names, env):
    tree=ast.parse(src)
    sub=[x for x in tree.body if isinstance(x,(ast.ClassDef,ast.FunctionDef)) and x.name in names]
    assert len(sub)==len(names)
    exec(compile(ast.Module(body=sub,type_ignores=[]),"<production definitions>","exec"),env)

kernel=types.ModuleType("cl298_core")
scope=vars(kernel)
scope.update(np=np,open=lambda *args:io.StringIO("VmRSS: %d kB\n"%rss))
raw=(b/core).read_text("utf8")
nodes(raw,{"ResourceStop","rss_gb","rss_check","score_ext"},scope)
initial,=[ast.literal_eval(s.value) for s in ast.parse(raw).body if isinstance(s,ast.Assign) and getattr(s.targets[0],"id",None)=="RSS_LIMIT_GB"]
kernel.RSS_LIMIT_GB=initial
r=types.ModuleType("reader")
vars(r).update(np=np,require=need,cl298_core=kernel)
nodes((b/reader).read_text("utf8"),{"fit","finite"},vars(r))
host=(b/"host5.py").read_text("utf8")
fragment=textwrap.dedent(host[host.index("    kernel=main.r.fit."):host.index("    cfg=configuration(main,src,pins,token)")])
def test_limit(cap):
    global rss
    assert kernel.RSS_LIMIT_GB==cap
    for off in [-1,0,1]:
        rss=cap*1048576+off
        log={}
        try:
            kernel.rss_check("after_tables",log)
            ok=True
        except kernel.ResourceStop:
            ok=False
        assert ok==(off<=0) and log["rss_gb"]["after_tables"]==rss/1048576
    print("Synthetic VmRSS KiB at %d GiB (-1 / equal / +1): pass / pass / stop"%cap)
test_limit(12)
ns=dict(main=types.SimpleNamespace(r=r),sys=types.SimpleNamespace(modules={"cl298_core":kernel}),probe=False,grant={"ram_gib":20},need=need)
exec(fragment,ns)
test_limit(20)

def logic(tree):
    src=(tree/main).read_text("utf8")
    start=src.index("\n",src.index('        need(l.digest(p)==cfg[k],k)'))+1
    load=textwrap.dedent(src[start:src.index("    by={",start)])
    verify=textwrap.dedent(src[src.index('        h=x["history"]',src.index('    for m,(_,fold)')):src.index('        cv=profile.cv_pred')])
    return compile(load,"<history load>","exec"),verify
old,checks=logic(a)
new,checks2=logic(b)
assert checks==checks2
def sample(loader,k,bad):
    h={"slot_ids":["a","b"],"cand_ids":list(range(k))}
    for pre,count in [("s0",32),("cand",k)]:
        name=pre+"_obj_trajs"
        h[name]=(np.arange(count*21*39,dtype=float).reshape(count,21,39)/7.0).tolist()
        h[name+"_mask"]=np.ones((count,21),dtype=bool).tolist()
    if bad=="dtype": h["s0_obj_trajs_mask"][0][0]=1
    if bad=="shape": h["s0_obj_trajs"][0].pop()
    if bad=="invalid": h["s0_obj_trajs"][0][0][0]=float("inf")
    if bad=="order": h["slot_ids"].reverse()
    text=json.dumps({"history":h})+"\n"
    env=dict(np=np,need=need,r=r,features=types.SimpleNamespace(open=lambda **kw:io.StringIO(text)),json=json)
    try:
        exec(loader,env)
        m={"slots":["a","b"],"outside":list(range(k))}
        env.update(m=m,x=env["frows"][0])
        exec(checks,env)
    except ValueError:
        return None
    return [(n,v.shape,v.dtype.str,v.tobytes()) for n,v in m["history"].items() if isinstance(v,np.ndarray)]
for k in [0,1,9]:
    x,y=sample(old,k,None),sample(new,k,None)
    assert x==y and len(x)==4
for fault in ["dtype","invalid","shape","order"]:
    assert sample(old,1,fault) is None and sample(new,1,fault) is None
print("Synthetic input: identical array bytes and dtypes for 0/1/9 candidates. Mask, nonfinite, shape and order faults all rejected.")
