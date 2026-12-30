"""One new 28I R2 execution. Locked scalar table, unmodified original reducer."""
from pathlib import Path
from dataclasses import replace
from datetime import datetime
import sys,json,copy
from intake_r import ref,verify,base,root,bound,eq
def pins(when):
    print(when,datetime.now().astimezone().isoformat())
    bound(Path(__file__),sys.argv[1])
    for k in (61,62,1,2,7,12,13,14,15,34,45,46,47,49,50,51):
        verify(k)
    for p,h in [["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\intake_r.py","cdabcb6582eb617411a41bdccd03bf0ced2fb462942896e9e5838c428e673b31"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\sample_r.py","a2ce2a41712d5227787eaac9b034ec44a58ea3a546072e806220787d2c6ade78"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\scalar_r.py","47143ab7745d119d770e78c3d03b59147669768e71d006d8b4ca7791ea553fdb"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\make_book_r.py","72f1929f12189114d0e771b8f261c177fdf5546ac5793d96db94c3f5d4f13f52"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\TABLE_PROTOCOL_R.md","095d91200e774f58e0446f767712b8aba13c069225ef7ea5a4aabb9f6599ac64"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\CLAIMS_TABLE_PROTOCOL_R.txt","8330196eb798ae0a3f74087f9ee7ec16bb9fe61c84ad39c802c2dc4a5d06bd33"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\records\\reference_r.json","b6d1afb09e3340fb09b83254675e1c5019c8dd95e64fa19010692a896f5a4157"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\records\\book_r.txt","edd5c3e084cad20772a7e1e657d0c50f476895461554286bb1e8dd134eb06e10"]]:
        bound(root/p,h)
    body=bound(base/"PLAN_SEPARATE_R.md",sys.argv[2]).decode("utf8")
    log=bound(base/"CLAIMS_PLAN_SEPARATE_R.txt",sys.argv[3]).decode("utf-8-sig").splitlines()
    eq("receipt",log[-1],"RESULT: PASS")
    eq("binding","draft sha256 after fill: "+sys.argv[2] in log,True)
    eq("properties",[l.split("|")[1] for l in body.splitlines() if l.startswith("|I")],
       ["I"+str(i) for i in range(1,9)])
pins("before")
import sample_r
import numpy as np
reference=json.loads(bound(base/"records/reference_r.json","b6d1afb09e3340fb09b83254675e1c5019c8dd95e64fa19010692a896f5a4157"))
eq("handbook",sorted(reference),["empty","joint","single"])
sys.path.insert(0,str((root/ref[45][0]).parent))
import paired_i as P
eq("original location",Path(P.__file__).resolve()==root/ref[45][0],True)
print("environment",sys.version,np.__version__,"deterministic toy arrays")
def buffers(mode):
    s=sample_r.toy(mode)
    order=s["order"]
    mask=lambda key:np.array([i in s[key] for i in range(len(order))],dtype=bool)
    p=P.Partition(order,np.array(s["fold"]),mask("own"),np.array(s["layer"]),mask("near"),s["cuts"])
    rows=[]
    for seed,t,b in s["rows"]:
        totals={(k+"|F0" if k!="baseline" else k):np.array(x,dtype=np.float64) for k,x in t.items()}
        bits={k+"|F0":np.array(y,dtype=bool) for k,y in b.items()}
        rows.append(P.Record(seed,order,totals,bits))
    draws=np.tile(np.asarray(s["draws"],dtype="<i2"),(10000,1))
    draws.flags.writeable=False
    return p,tuple(rows),draws

def full(mode):
    args=buffers(mode)
    result=P.reduce_selected(*args)
    want=reference[mode]
    eq(mode+" keys",sorted(result),sorted(want))
    for block in sorted(want):
        x,y=result[block],want[block]
        for k in sorted(y):
            if block in ("stationary","folds","fallback"):
                for j in sorted(y[k]):
                    eq(mode+" "+block+" "+k+" "+j,x[k][j],y[k][j])
            else:
                eq(mode+" "+block+" "+k,x[k],y[k])
    eq(mode+" exact serialization",P.reconcile(result,want),True)
    return args,result

codes=[]
def rejected(code,operation,expected="review-values"):
    try:
        operation()
        got="unexpected success"
    except P.Mismatch as e:
        got=str(e)
    eq(code,got,expected)
    codes.append(code)

def mutate(code,mode,path,new):
    bad=copy.deepcopy(reference[mode])
    cur=bad
    for k in path[:-1]:
        cur=cur[k]
    eq(code+" changed once",cur[path[-1]]!=new,True)
    cur[path[-1]]=new
    rejected(code,lambda:P.reconcile(results[mode],bad))

results={}
for m in ("joint","single","empty"):
    args,results[m]=full(m)
    if m=="joint":p,rows,draws=args
mutate("I1","joint",("stationary","P10","groups","low","contribution"),10/3)
mutate("I2a","joint",("stationary","near_stationary","I","A95",0),2/3-6/8)
mutate("I2b","single",("stationary","near_stationary","R","point"),3/12)
mutate("I3","joint",("middle_high","v3_v6","contribution_full_mm"),-6/5)
mutate("I4a","joint",("fallback","own","minus_N6_fill","A95",1),6/8)
mutate("I4b","joint",("fallback","all","minus_CG","n"),8)
other=copy.deepcopy(rows)
eq("I5 active zero before",bool(other[0].bits["S|F0"][1]) and
   other[0].totals["baseline"][1]==other[0].totals["S|F0"][1],True)
other[0].bits["S|F0"][1]=False
rejected("I5",lambda:P.reconcile(P.reduce_selected(p,other,draws),reference["joint"]))
mutate("I6a","joint",("folds","20261007","1","n_U"),1)
mutate("I6b","joint",("folds","20261006","4","sum_C_F0_O_mm"),-3.)
mutate("I6c","joint",("folds","20261008","3","sum_C_F0_U_mm"),0.)
mutate("I6d","joint",("folds","20261008","2","n_O"),0)
mutate("I7","empty",("fallback","own","minus_S","A95"),[0.,0.])
rev=(replace(rows[0],order=tuple(reversed(p.order))),*rows[1:])
rejected("I8",lambda:P.reduce_selected(p,rev,draws),"order")
eq("positive",len(results),3)
eq("codes",codes,["I1","I2a","I2b","I3","I4a","I4b","I5","I6a","I6b","I6c","I6d","I7","I8"])
pins("after")
print("PASS R2 synthetic only, 8 properties 3 positives 13 negatives")
