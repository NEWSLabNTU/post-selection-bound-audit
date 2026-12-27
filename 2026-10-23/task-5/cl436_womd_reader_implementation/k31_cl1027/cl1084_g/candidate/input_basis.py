"""Input inventory, arithmetic and CL1061 fold explanation. No label source or prediction payload."""
import hashlib,json,importlib.util
from pathlib import Path
import numpy as np
base=Path(__file__).resolve().parents[1]
home=base.parents[2]
p=home/"cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work"
def verify(k,obs,ex):
    print(k,"observed",obs,"expected",ex)
    assert obs==ex
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def load(p):return [json.loads(x) for x in p.read_text("utf8").splitlines()]
a=p/"final_evidence_r4/native/windows.jsonl"
b=p/"indexes/cache/WINDOWS.jsonl"
for path in (a,b,p/"indexes/stage0/windows.jsonl",p/"shared_actions.py",p/"predict_ledger_r4.py"):
    print(path,digest(path))
rows=load(a)
n=sum(len(r["roster"])-1 for r in rows)
rep=sum((len(r["roster"])-1)*len(r["outside"]) for r in rows)
total=sum(r["actions"] for r in rows)
verify("K31",[len(rows),n,rep,n,total],[5858,148468,2996460,148468,3299254])
for k in range(20261006,20261009):
    meta=json.loads((home/"cl993_ndpnet_densetnt_seed08_ledger_criticalpath"/"dense_s0pre118/rows"/f"s0_meta_{k}.json").read_bytes())
    verify(str(k)+" table",digest(a),meta["action_table_sha256"])
    verify(str(k)+" action code",digest(p/"shared_actions.py"),meta["action_code_sha256"])
    print(k,meta["checkpoint"],meta["checkpoint_sha256"],meta["adapter_sha256"])
print("xy60+scores per seed",total*5808,"first30+scores+u8 top",total*2929,"3 seeds",3*total*2929,
      "with 4-byte ordinal",total*2933,3*total*2933)
src=base.parent/"cl1056_f/orthogonal/generate.py"
spec=importlib.util.spec_from_file_location("orth",src)
g=importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
def fold(w):return int.from_bytes(hashlib.sha256(("womd-fold-v1|"+w).encode()).digest(),"big")%5
cases=list(g.roster(fold,20261006))
verify("orthogonal total",len(cases),5858)
for k in range(5):
    train=[x for x in cases if x["fold"]!=k]
    for v in (2.,5.):
        subset=[x for x in train if x["speed"]==v]
        signs=[int(x["context"][0]) for x in subset]
        print("excluded",k,"speed",v,"plus/minus",signs.count(1),signs.count(-1))
        verify("fit-side median sign",float(np.median(signs)),1. if v==2. else 0.)
print("RESULT: PASS")
