"""Two bounded CPU-only shards with the exact N0 entry and supervisor receipt primitives."""
import concurrent.futures as cf
from collections import Counter
import json
from pathlib import Path
import os
import subprocess
import sys
import time
import WAIT_NDP_NOISE_CL1017_34_CANDIDATE as worker

root=Path(sys.argv[1])
input_dir=Path(sys.argv[2])
entry=Path(sys.argv[3])
assert os.environ.get("CUDA_VISIBLE_DEVICES")=="" and os.environ["N0_MAIN_ENTRY"]
index=input_dir/"windows.jsonl"
assert worker.sha(index)=="7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90"
rows=[json.loads(s) for s in index.read_text().splitlines()]
table={r["window_id"]:r for r in rows}
assert len(table)==5858
candidates=[r for r in rows if 2<=len(r["roster"])-1<=5 and 1<=len(r["outside"])<=3]
assert len(candidates)>=2
segments=([candidates[0]["window_id"]],[candidates[1]["window_id"]])
assert set(segments[0]).isdisjoint(segments[1])
arms="N2:0,N1:0,N1b:0,N1:0.1,N1b:0.1,N2:0.01,N2:0.1"

def launch(base,i,slot):
    start=time.monotonic()
    ids=segments[i];sid=f"mini_{i+1}"
    worker.claim(base,sid,ids,slot)
    w=base/f"{sid}.txt"
    w.write_text("\n".join(ids)+"\n")
    out=base/sid
    cmd=[sys.executable,"-B",str(entry),"--model","ndpnet","--seed","20261006",
         "--inputs",str(input_dir),"--output",str(out),"--arms",arms,"--windows",str(w),
         "--device","cpu","--predictor","marker"]
    with (base/f"{sid}.log").open("x") as f:
        subprocess.run(cmd,check=True,stdout=f,stderr=subprocess.STDOUT)
    p=out/"receipt.json"
    result=json.loads(p.read_text())
    products={k:(out/(k+".sqlite")) for k in result["arms"]}
    expected=worker.per_arm("zero",ids,table)|worker.per_arm("positive",ids,table)
    assert result["windows"]==len(ids) and result["predictor"]=="marker"
    assert result["n0_sha256"]==worker.sha(entry)
    assert {k:r["rows"] for k,r in result["arms"].items()}==expected
    for k,v in products.items(): assert worker.sha(v)==result["arms"][k]["sha256"]
    worker.complete(base,sid,ids,worker.sha(p),expected,time.monotonic()-start,0,
                    sum(p.stat().st_size for p in products.values()))
    return p,products,expected

outputs=[]
for label,k in (("serial",1),("parallel",2)):
    base=root/label;base.mkdir()
    with cf.ThreadPoolExecutor(max_workers=k) as ex:
        fs=[ex.submit(launch,base,i,(i%k)+1) for i in range(2)]
        outputs.append([f.result() for f in fs])
for i,((r1,a1,n1),(r2,a2,n2)) in enumerate(zip(*outputs),1):
    assert n1==n2 and a1.keys()==a2.keys() and r1.read_bytes()==r2.read_bytes()
    assert all(a1[k].read_bytes()==a2[k].read_bytes() for k in a1)
    print("REHEARSAL_BYTE_IDENTICAL",i,"arms",len(a1),"actions",sum(n1.values()),"product_receipt",worker.sha(r1),flush=True)

b=root/"parallel"; sid="mini_1"; ids=segments[0]
try: worker.claim(b,sid,ids,3)
except FileExistsError: print("REHEARSAL_DUPLICATE_REFUSED",sid,flush=True)
else: raise RuntimeError("duplicate claim accepted")
proof=json.loads((b/f"{sid}.done.json").read_text())
missing=b/"negative_one_field.json"
del proof["products_sha256"]
worker.exclusive(missing,proof)
r,_,expected=outputs[1][0]
try: worker.confirmed(b,sid,ids,worker.sha(r),expected,missing)
except AssertionError: print("REHEARSAL_MISSING_FIELD_REFUSED",sid,flush=True)
else: raise RuntimeError("incomplete receipt accepted")

# Same production selector, synthetic readiness only.
jobs=[dict(seed=s) for s in (6,7,8)]
states={(s,p):dict(next=0,count=1,passed=False) for s in (6,7,8) for p in ("zero","positive")}
ready={6:True,7:True,8:False}
assert worker.next_block(jobs,ready,states)[0]["seed"]==6
states[6,"zero"]["next"]=1
assert worker.next_block(jobs,ready,states)[0]["seed"]==7
states[6,"zero"]["passed"]=True
j,phase,_=worker.next_block(jobs,ready,states)
assert (j["seed"],phase)==(6,"positive")
print("REHEARSAL_PHASE_SELECTOR_PASS")
print("REHEARSAL_ALL_PASS")

