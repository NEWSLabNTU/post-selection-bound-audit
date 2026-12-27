"""Synthetic acceptance only. Does not load the S0 extracts."""
import os,sys
for k in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS"):
    os.environ[k]="1"
os.environ["CUDA_VISIBLE_DEVICES"]=""
from pathlib import Path
from contextlib import ExitStack
from unittest.mock import patch
from dataclasses import replace
import ast,builtins,hashlib,json,sqlite3
import numpy as np
import main_r3 as h
from main_r3 import l,r,SEEDS as seeds
p=h.H.parents[2]/"cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work"
def eq(k,a,b):
    print(k,"observed",a,"expected",b,flush=True)
    assert a==b,k

def deny(k,call,err=ValueError,phrase=""):
    try:call()
    except err as exc:
        assert phrase in str(exc),str(exc)
        eq(k,type(exc).__name__,err.__name__)
    else:raise AssertionError(k)

def lines(path,rows):
    with path.open("x",encoding="utf8") as f:
        for z in rows:f.write(json.dumps(z)+"\n")


def producer():
    tree=ast.parse((p/"predict_ledger_r4.py").read_text("utf-8-sig"))
    ddl=tuple(n.value for n in ast.walk(tree) if isinstance(n,ast.Constant)
              and isinstance(n.value,str) and n.value.startswith("CREATE TABLE"))
    eq("E1 DDL from producer",ddl==l.SCHEMA,True)
    ns={}
    exec(compile((p/"shared_actions.py").read_bytes(),"shared_actions.py","exec"),ns)
    return ddl,ns["actions"]


def build(root,n=20,bench=False):
    global ddl,actions,native,cache,roster
    ddl,actions=producer()
    native=root/"native.jsonl";cache=root/"cache.jsonl"
    groups=[[] for _ in range(5)]
    for j in range(3000):
        w="synthetic-%04d"%j
        groups[r.common.fold_of(w)].append(w)
    a=[];c=[];data=[];folds=[]
    for j in range(n):
        w=groups[j%5][j//5]
        L=31 if bench else 2
        slots=list(range(100,132)); outside=list(range(999,999-L,-1))
        a.append(dict(window_id=w,scenario_id=w,sdc_id=100,anchor=20,pose=[0.,0.,0.],
                 roster=slots,outside=outside,actions=63+31*L))
        c.append(dict(scenario_id=w,window_id=w,status="cached",superset_index=3*j+1))
        folds.append([w,j%5])
        if bench:continue
        sign=1-2*((j//5)%2)
        t=np.zeros((32+L,21,39))
        t[:,:,0]=np.arange(21)-20+np.arange(32+L)[:,None]
        t[:, :,6]=1;t[:,:,34]=1;t[:, :,35]=10.
        t[32:,:,1]=.2*sign
        hist=dict(s0_obj_trajs=t[:32].tolist(),s0_obj_trajs_mask=np.ones((32,21),bool).tolist(),
                  cand_obj_trajs=t[32:].tolist(),cand_obj_trajs_mask=np.ones((L,21),bool).tolist(),
                  slot_ids=slots,cand_ids=outside)
        data.append(dict(id=w,context=[sign]+[0.]*17,speed=10.,fold=j%5,history=hist))
    lines(native,a[::-1]);lines(cache,c)
    roster=a
    if not bench:lines(root/"features.jsonl",data)
    return folds

def make(root,name,seed):
    base=root/(name+str(seed))
    base.mkdir()
    sql=base/"predictions.sqlite";receipt=base/"receipt.json"
    ck=r.sha(str(seed).encode())
    meta=dict(l.FIXED,model=name.lower(),seed=seed,checkpoint="synthetic",checkpoint_sha256=ck,
              rehearsal=True,action_table_sha256=l.digest(native),adapter_sha256=l.digest(p/"predict_ledger_r4.py"),
              action_code_sha256=l.digest(p/"shared_actions.py"))
    db=sqlite3.connect(sql)
    for q in ddl:db.execute(q)
    db.executemany("INSERT INTO metadata VALUES (?,?)",[(k,json.dumps(v)) for k,v in meta.items()])
    count=0
    for row in roster:
        w=row["window_id"]
        scores=np.array([.8,.8,.4,.3,.2,.1],"<f8")
        if name=="DenseTNT":scores=np.log(scores)
        for label,used,old,new in actions(row):
            xy=np.zeros((6,60,2),"<f8")
            xy[:,:,0]=2.
            xy[1,:,0]=1.5
            xy[2,:,0]=2.5
            xy[:,30:,1]=100.
            if label.startswith("R:"):
                _,i,k=label.split(":")
                i=int(i)
                xy[:,:,0]+=(.25-.001*(i//3)-.0001*int(k))*(1 if i%2 else -1)
            if label.startswith("D:"):xy[:,:,0]+=.005*int(label[2:])
            db.execute("INSERT INTO predictions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                       (name.lower(),seed,ck,w,100,20,label,json.dumps(used),old,new,0,xy.tobytes(),scores.tobytes()))
            count+=1
    db.commit();db.close()
    receipt.write_bytes(r.encode(dict(meta,predictions=count,sqlite_bytes=sql.stat().st_size,prediction_sha256=l.digest(sql))))
    return sql,receipt,l.digest(receipt)


def config(root,name,folds):
    f=root/"features.jsonl"
    cfg=dict(model=name,scope="synthetic",native=str(native),cache=str(cache),features=str(f),
             roster=l.digest(native),cache_sha=l.digest(cache),features_sha=l.digest(f),folds=h.identity(folds),
             code=h.code(),ledgers={},source=h.identity("synthetic"),positive_control=h.identity("fixture"),
             clearance=h.identity("PC only"))
    for seed in seeds:
        db,rc,pin=make(root,name,seed)
        ck=r.sha(str(seed).encode())
        cfg["ledgers"][str(seed)]=dict(sql=str(db),receipt=str(rc),receipt_sha=pin,checkpoint=ck,
                                  accepted=h.identity([name,seed,pin,ck]))
    return cfg
