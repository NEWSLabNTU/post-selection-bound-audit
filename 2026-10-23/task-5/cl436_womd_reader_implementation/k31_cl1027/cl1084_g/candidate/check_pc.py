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
import ledger as l
import reader as r
root=r.ROOT/"records"/sys.argv[1]
p=r.ROOT.parents[2]/"cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work"
seeds=r.common.SEEDS
native=root/"native.jsonl"
cache=root/"cache.jsonl"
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

def layout():
    groups=[[] for _ in range(5)]
    for j in range(500):
        w="synthetic-%04d"%j
        g=groups[r.common.fold_of(w)]
        if len(g)<5:g.append(w)
    a=[]; c=[]; hist={}; index={}
    for j in range(21):
        w=groups[j%5][j//5]
        n,L=(3,0) if j==20 else (31,32 if j==0 else 1)
        a.append(dict(window_id=w,scenario_id=w,sdc_id=100,anchor=20,pose=[0.,0.,0.],
                 roster=list(range(100,101+n)),outside=list(range(999,999-L,-1)),actions=1+2*n+31*L))
        c.append(dict(scenario_id=w,window_id=w,status="cached",superset_index=3*j+1))
        hist[w]=dict(context=np.zeros(18),cv=np.tile([10.,0.],(30,1)),speed=6. if j==20 else 2.,fold=j%5)
        index[w]=j
    lines(native,a[::-1]);lines(cache,c)
    return a,hist,index

def producer():
    tree=ast.parse((p/"predict_ledger_r4.py").read_text("utf-8-sig"))
    ddl=tuple(n.value for n in ast.walk(tree) if isinstance(n,ast.Constant)
              and isinstance(n.value,str) and n.value.startswith("CREATE TABLE"))
    eq("E1 DDL from producer",ddl==l.SCHEMA,True)
    ns={}
    exec(compile((p/"shared_actions.py").read_bytes(),"shared_actions.py","exec"),ns)
    return ddl,ns["actions"]

def make(name,seed):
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
                xy[:,:,0]+=.25 if int(label.split(":")[1])%2 else -.25
            db.execute("INSERT INTO predictions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                       (name.lower(),seed,ck,w,100,20,label,json.dumps(used),old,new,0,xy.tobytes(),scores.tobytes()))
            count+=1
    db.commit();db.close()
    receipt.write_bytes(r.encode(dict(meta,predictions=count,sqlite_bytes=sql.stat().st_size,prediction_sha256=l.digest(sql))))
    return sql,receipt,l.digest(receipt)

def format_test(name,files):
    db,m,n=l.open_db(*files[seeds[0]],native,name.lower(),seeds[0],True)
    try:
        mapping=l.roster(native,cache)
        eq("E1 cache positions",all(x["index_number"]==3*index[w]+1 for w,x in mapping.items()),True)
        count=0
        for row in roster:
            results=list(l.window(db,m,mapping[row["window_id"]]))
            keys=[k for k,_,_,_ in results]
            def order(keys=keys,row=row):
                assert [":".join(str(t) for t in k if t!=-1) for k in keys]==[z[0] for z in actions(row)]
            order()
            if row==roster[0]:
                deny("E1 lexical",lambda:order(sorted(keys,key=lambda k:":".join(map(str,k)))),AssertionError)
                rec=db.execute("SELECT * FROM predictions WHERE window_id=? AND action='S0'",(row["window_id"],)).fetchone()
                def change(pos,v):
                    data=list(rec);data[pos]=v
                    meta=mapping[row["window_id"]]
                    l.decode(data,m,meta,next(l.physical(meta)))
                deny("E1 short xy",lambda:change(11,rec[11][:-1]),ValueError,"blob length")
                deny("E1 late NaN",lambda:change(11,rec[11][:-8]+np.array([np.nan],"<f8").tobytes()),ValueError,"finite")
                deny("E1 second maximum",lambda:change(10,1),ValueError,"first maximum")
                deny("E1 checkpoint",lambda:l.metadata(db,dict(m,checkpoint_sha256="0"*64)),ValueError,"receipt metadata")
                eq("E1 native scores unchanged",results[0][2].tobytes()==rec[-1] and abs(results[0][2].sum()-1)>1, True)
            count+=len(keys)
        eq("E1/E4 "+name+" all rows",count,1055+19*94+7)
        with patch.object(l,"K",14):deny("E4 read-before K14",lambda:l.roster(native,cache),ValueError,"K31")
    finally:db.close()

class Provider:
    synthetic=True
    def __init__(self):self.entered=self.calls=0
    def enter(self):self.entered+=1
    def read(self,k,w):
        assert self.entered==1
        self.calls+=1
        return k,w,np.ones(30,bool),np.tile([.5*(-1)**(index[w]//5),0.],(30,1))

def safe(obj):
    if isinstance(obj,dict):
        assert set(obj).isdisjoint({"truth","error","trajectory","gt","residual","frame_error","xy"})
        for value in obj.values():safe(value)
    elif isinstance(obj,list):
        assert not(len(obj)==30 and all(isinstance(x,(float,int)) or
               (isinstance(x,list) and len(x)==2 and all(isinstance(y,(float,int)) for y in x)) for x in obj))
        for value in obj:safe(value)

def outputs(folder):
    eq("E3 files",sorted(z.name for z in folder.iterdir()),["components.npz","main.json"])
    d=json.loads((folder/"main.json").read_bytes())
    safe(d)
    deny("E3 forbidden column",lambda:safe(dict(d,extra=[[0,1]]*30)),AssertionError)
    eq("E3 gate",d["gate"]["pass"],True)
    ids=[z["window_id"] for z in roster]
    eq("E3 order",d["ordered_ids_sha256"],r.common.ids_digest(ids))
    eq("E5 pending",(d["W3_status"],len(d["scenes"])),("pending",21))
    for i,row in enumerate(d["scenes"]):
        assert (row["id"],row["index"],row["fold"])==(ids[i],3*i+1,i%5)
        assert len(row["actions"])==len(row["action_ade"])==len(row["mode_ade"])==roster[i]["actions"]
        assert all(len(m)==6 and min(m)==z and a==m[0] for m,z,a in zip(row["mode_ade"],row["minADE6"],row["action_ade"]))
        assert row["U32"]==(250. if i==0 else None)
        assert row["abstain"]==(i==20)
        assert len(row["donor_indices"])==(0 if i==20 else 20)
        for v in ("F0-29","F0-36-weight6"):
            g=row[v]
            assert g["W3"] is None and g["W4"]==g["N6"]-g["C_eval"] and g["W2"]==g["S"]-g["N6"]
            assert np.isfinite([g["W4"],g["W2"]]).all()
    eq("E3 keyed views and K31 scored",sum(len(x["actions"]) for x in d["scenes"]),2848)
    matrix=np.random.default_rng(20261115).integers(0,21,(20000,21))
    eq("E3 shared matrix",d["bootstrap"]["sha"],hashlib.sha256(matrix.astype("<i8").tobytes()).hexdigest())
    eq("E3 components hash",l.digest(folder/"components.npz"),d["components"]["sha"])
    with np.load(folder/"components.npz",allow_pickle=False) as parts:
        eq("E3 components keys",sorted(parts.files),sorted(list(d["placebos"])+["H_over_E","Hcomb_over_E"]))
        for key in parts:
            full=key in d["placebos"]
            ids=matrix if full else matrix[:2000]
            if full:
                h=np.full(21,500.)
                if key.startswith("swap"):h[:]=250.;h[-1]=0.
                x=h.copy()
                if key.endswith("rot"):x[:]=0.
                if key.endswith("donor"):x[-1]=np.nan
            else:
                x=np.r_[np.full(20,250.),0.]
                h=np.array([2000.-500.*(-1)**(i//5) for i in range(21)])
            def totals(X,H):
                return np.stack((np.nansum(X,axis=-1),np.isfinite(X).sum(axis=-1),
                                 H.sum(axis=-1),np.isfinite(H).sum(axis=-1)),axis=-1)
            expected=np.vstack((totals(x,h),totals(x[ids],h[ids])))
            observed=parts[key]
            print("E3/E5",key,"rows observed",len(observed),"expected",len(expected),
                  "point sums/counts observed",observed[0],"expected",expected[0],flush=True)
            np.testing.assert_allclose(observed,expected,atol=1e-8,rtol=0)
            if full:
                want=np.nanmean(x)/np.mean(h)
                eq("E5 "+key+" point",abs(d["placebos"][key]["point"]-want)<1e-10,True)
    return d

def scoring(files):
    name="DenseTNT"
    with ExitStack() as stack:
        batch=r.connect(stack,name,files,native,cache,hist,{})
        s=seeds[0]
        fake=Provider()
        old=builtins.__import__
        def blocked(mod,*args,**kw):
            if mod=="cl298_core":raise ImportError("injected")
            return old(mod,*args,**kw)
        with patch("builtins.__import__",blocked):
            deny("E6 missing fit module",lambda:r.evaluate(name,s,batch,fake,fake.enter,root/"bad"),ImportError,"injected")
        eq("E6 no reservation or callback",(fake.entered,fake.calls),(0,0))
        original=r.MODELS[name]
        with patch.dict(r.MODELS,{name:replace(original,slots=14)}):
            deny("E4 K14 before scoring",lambda:r.preflight(name,batch,s),ValueError,"K31")
        m=batch[s].roster[-1]
        pack=r.prepare_scene(m,batch[s].predictions(m),original)
        deny("E4 K14 in score",lambda:r.score_prepared(m,pack,np.zeros((30,2)),replace(original,slots=14),0),ValueError,"K31 scored")
        products=[]
        for case in ("missing","zero"):
            if case=="zero":
                tab=dict(model=name,seed=s,checkpoint=batch[s].checkpoint,cuts=np.arange(1.,10.),
                         support=np.full(10,5),values=np.zeros((10,30,2)))
                batch[s]=replace(batch[s],train=tab)
            src=Provider()
            r.evaluate(name,s,batch,src,src.enter,root/case)
            eq("E6 enter then synthetic count",(src.entered,src.calls),(1,21))
            products.append(outputs(root/case))
        for k in ("scenes","gate","placebos","bootstrap"):
            eq("E5 no substitution "+k,products[0][k]==products[1][k],True)

root.mkdir()
ddl,actions=producer()
roster,hist,index=layout()
for name in ("NDPNet","DenseTNT"):
    files={k:make(name,k) for k in seeds}
    format_test(name,files)
scoring(files)
print("RESULT: PASS")
