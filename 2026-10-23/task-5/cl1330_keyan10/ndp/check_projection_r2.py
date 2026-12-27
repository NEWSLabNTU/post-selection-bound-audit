"""PC arithmetic fixture only. No reader, model, original data, fit, transfer or write."""
import ast
import hashlib
import json
import math
from pathlib import Path
import sys
from types import SimpleNamespace as NS

here = Path(__file__).resolve().parent
t5 = here.parents[1]
q = Path("cl436_womd_reader_implementation/k31_cl1027")
reader = t5/q/"cl1330_ndp"
src = reader/"tree"/q/"cl1257_main"
manifest = (reader/"code.json").read_bytes()
assert hashlib.sha256(manifest).hexdigest() == "23210de000a5dabf954384ebd25c8a03ce56a7ff052ec3a75f26770792c111c0"
for name in ("main", "gain20", "tables21", "tables29", "executed29",
             "paper1309", "paper23", "paper24", "paper29"):
    file = src/(name+".py")
    assert hashlib.sha256(file.read_bytes()).hexdigest() == json.loads(manifest)[file.relative_to(reader/"tree").as_posix()]
sys.path[:0] = [str(here),str(src)]
import k6_projection_r2 as pc
import paper23, paper24, paper29
views = (pc.VIEW, "F0-36-weight6")
# Use only the pure alignment function, without initializing any reader.
align, = [x for x in ast.parse((src/"main.py").read_bytes()).body if isinstance(x, ast.FunctionDef) and x.name=="align"]
env = dict(SEEDS=pc.SEEDS,VIEWS=views,math=math,need=lambda ok,why:pc.require(ok))
exec(compile(ast.Module(body=[align],type_ignores=[]),"<alignment>","exec"),env)
v = NS(group=("arithmetic fixture",),pin="a"*64,finished=True,runtime=NS(scope="E9"),
       main=NS(VIEWS=views,align=env["align"]),checked=[(s,k) for s in pc.SEEDS for k in views])

def make(passing):
    products = []
    for i,s in enumerate(pc.SEEDS):
        scenes = []
        for n in range(8):
            x, y = ((3.,1.),(0.,-1.),(-1.,2.),(0.,0.))[n%4]
            x, y = x*(i+1),y*(i+1)
            swap = ["R",1,0]
            chosen = swap if x else None
            a = dict(W1=x,W4=y,W2=x-y,C_eval=10.,N6=10.+y,S=10.+x,
                     W3=None,S_action=chosen,S_abstain=not bool(x))
            row = dict(id="made"+str(n),index=n,fold=n%5,slots=[0,1],outside=[2],
                       actions=[["N"],swap],**{k:dict(a) for k in views})
            scenes.append(row)
        products.append(dict(model=pc.MODEL, seed=s, binding=v.pin, scope="E9", gate={"pass":s in passing},
                             scenes=scenes, W3_status="pending", census=[[r["id"],True] for r in scenes],
                             fold_sha="test", ordered_ids_sha256="test", bootstrap="test"))
    def data(members):
        a = [r[pc.VIEW] for p in products if p["seed"] in members for r in p["scenes"]]
        result = dict(W3=None,C_eval_minus_C_train=None)
        for name in ("C_eval","W4","N6","W2","W1","S"):
            avg = sum(z[name] for z in a)/len(a)
            item = dict(point=avg,A95=[avg,avg],undefined=0)
            if len(members)>1 and name.startswith("W"): item["state"]="A"
            result[name] = item
        return result
    def view(d):
        return {pc.VIEW:{**{k:z for k,z in d.items() if z is not None},"W3":{"status":"pending"}}}
    n = len(passing)
    by = {s:data((s,)) for s in passing}
    pooled = data(passing) if n>=2 else None
    j = dict(model=pc.MODEL, scope="K6 synthetic outcomes only. Table fixture.", label="PC fixture",
             gates=[p["gate"] for p in products],passing=list(passing),n_passing=n,
             status="joint" if n>=2 else ("seed only" if n else "archive only"),
             _private_decomp=dict(per=by,joint=pooled),delta_mm=0.1,
             per_seed={str(s):dict(views=view(by[s])) for s in passing})
    if n>=2:j["views"]=view(pooled)
    return products,j

def rejected(call):
    try: call()
    except ValueError: return
    raise AssertionError("expected rejection")

def test():
    for passing in ((),pc.SEEDS[1:2],pc.SEEDS[::2],pc.SEEDS):
        p,j=make(passing)
        out=pc.inspect_joint(v,p,j)
        n=len(passing)
        a,b=out["primary"],out["supplement"]
        assert a["primary_rows"]==(0,8,24,32)[n] and a["passing"]==passing
        assert b["status"]==("complete" if n else "no_passing") and b["columns"]==33
        assert b["supplement_rows"]==(0,1,3,4)[n]
        print("members",n,"primary_rows",a["primary_rows"],"supplement_rows",b["supplement_rows"],b["status"])
    p,j=make(pc.SEEDS)
    del p[1]["scenes"][0][pc.VIEW]["S_abstain"]
    partial=pc.inspect_joint(v,p,j)
    assert partial["primary"]==a and partial["supplement"]["status"]=="incomplete"
    assert partial["supplement"]["executed"]==("same_read","absent","same_read","absent")
    p,j=make(pc.SEEDS)
    original=pc._supplement
    def broken(*args):raise ArithmeticError("simulated")
    try:
        pc._supplement=broken
        failed=pc.inspect_joint(v,p,j)
        assert failed["primary"]==a and failed["supplement"]==dict(status="error",kind="ArithmeticError")
    finally:pc._supplement=original
    p[0]["scope"]="T1"
    rejected(lambda:pc.inspect_joint(v,p,j))
    p,j=make(pc.SEEDS)
    p[0]["scenes"][0]["fold"]=4
    rejected(lambda:pc.inspect_joint(v,p,j))
    p,j=make(pc.SEEDS[::2])
    j["passing"]=list(pc.SEEDS)
    rejected(lambda:pc.inspect_joint(v,p,j))
    header=paper23.HEAD+paper24.EXTRA+paper29.SIGNED
    row=[pc.MODEL,"WOMD","mean","0.5"]+["0"]*28+["same_read"]
    core={pc.SEEDS:0.5}
    pc.check_columns(header,[row],core)
    row[3]="0.51"
    rejected(lambda:pc.check_columns(header,[row],core))
    print("primary preserved on missing flag and supplemental exception")
    print("rejected T1, wrong fold, added nonpasser, wrong terminal W2")
    print("PC table arithmetic only; no K6 execution, access or T1 handoff")

if __name__=="__main__":test()
