from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import io
from types import ModuleType
import numpy as np

target=home/"join27.py"
raw=target.read_bytes()
J="ced961086992e4bfd9d5887b623d532d075e183f16beab7b97577035e1d37e13"
ck("host",sha(raw),J)
j=ModuleType("pc_join27")
j.__file__=str(target)
exec(compile(raw,str(target),"exec"),j.__dict__)
s,seg,delta_code=j.load_code()
p=s.post_module()
env=j.bind(p,seg,delta_code)
for name,path,h in j.CODE:
    ck("code "+name,sha(path.read_bytes()),h)
ck("post",sha(Path(p.__file__).read_bytes()),s.POST_SHA)
ck("kernel",sha(p.KERNEL.read_bytes()),p.PIN)
ck("ENV",tuple(k for k in ("partition","mean_seed","checked_rows","donor","shared")
              if env[k] is getattr(p,k)),("partition","mean_seed","checked_rows","donor","shared"))
def tag(x): return sha(x.encode("utf8"))
def encode(head,cols):
    h=dict(head,arrays=[[name,[n]] for name in cols])
    return j.wire(h)+b"\n"+b"".join(np.asarray(z,dtype="<f8").tobytes() for z in cols.values())
# One new fixture with balanced folds, not the prior rehearsal or the old PC sample.
n=50
buckets=[[] for _ in range(5)]
for i in range(10000):
    key="SYNTH-JOIN-Z-%05d"%i
    bucket=buckets[int(tag("womd-fold-v1|"+key),16)%5]
    if len(bucket)<10:bucket.append(key)
    if all(len(z)==10 for z in buckets):break
ids=tuple(w for bucket in buckets for w in bucket)
ck("cover",list(map(len,buckets)),[10]*5)
kind=np.tile(np.arange(10),5)
order=sha(j.wire(list(ids)))
index=tag("fixture-index")
ip="/fixture-only/INPUT.json"
base="/fixture-only/members"
source={}
manifest_rows=[]
for w,k in zip(ids,kind):
    stream=io.BytesIO()
    t=np.zeros((32,21,39),dtype="<f4")
    t[0,20,35]=k
    np.savez_compressed(stream,s0_obj_trajs=t,s0_obj_trajs_mask=np.ones((32,21),dtype=bool))
    name="w/"+tag(w)[:24]+".npz"
    b=stream.getvalue()
    manifest_rows.append(dict(meta=dict(window_id=w),file=name,sha256=sha(b)))
    source[base+"/"+name]=b
source[ip]=j.wire(dict(windows=manifest_rows))
parent=s.Parent(sha(source[ip]),order,index,tag("fixture parent"),n)
# Only the legacy prefix proof is constructed. For band references use the observed analytical draws.
prefix=sha(np.random.Generator(np.random.PCG64(20261115)).integers(0,n,(2000,n)).astype("<i8").tobytes())
C,G,S,D,N="C|F0","CG|F0","S|F0","Sdonor|F0","N6|F0"
one=np.ones(n)
g=(kind%2).astype(float)
d=np.tile(np.array([-1,0,1,-5,-4,-2,-1,1,3,8],dtype=float),5)
on={k:np.ones(n,dtype=bool) for k in (C,S,D,N)}
on[G]=g.astype(bool)
counts={k:dict(acted=int(b.sum()),abstained=int((~b).sum()),not_replaceable=0) for k,b in on.items()}
ticket=tag("SYNTHETIC-ID-ONLY")
def make(k,wrong_w2=False):
    role=s.CASES[k]
    release=tag("made-"+role) if k<2 else s.RUN1
    programs=s.MADE_CODE if k<2 else tag("run1-code")
    entries,proofs,data=[],[],{}
    for mult,seed in enumerate(s.SEEDS[:1] if k<2 else s.SEEDS,1):
        m=(k+1) if k<2 else mult
        bline=10*m*one
        totals={a:bline+m*val for a,val in zip((C,G,S,D,N),(one,g,g+d,2*one,one))}
        totals.update(baseline=bline,S_choice=0*one,Sdonor_choice=one)
        product=dict(W1=m*(g+d),W4=m*one,W2=m*(g+d-one))
        if wrong_w2:product["W2"][3]+=1
        F=tag("F-pointer-%s-%d"%(role,seed))
        hdr=dict(seed=seed,version=1,index=index,source=F,gate={"pass":True})
        stat=dict(resampling=dict(indices_sha256=prefix,scenarios=n,replicates=2000))
        native=dict(windows=n,acted=n,abstain_nonempty=0,empty_swap=0)
        payload=(("F_statistics",dict(hdr,unit="mm",table=stat),totals),
                 ("F_acted",dict(hdr,order_sha256=order,counts=counts),dict(on,replaceable=one)),
                 ("F_product",dict(hdr,native27=native,eps=1e-10),product))
        receipts,final={"F":F},{}
        folder=s.ROOTS[k]+"/records_%d"%seed
        for arm,head,cols in payload:
            latest=arm
            if arm=="F_acted" and k==2 and mult==2:
                receipts[arm]=tag("old-do-not-open")
                latest=arm+"_2"
            raw=encode(dict(head,arm=latest),cols)
            data[folder+"/"+latest]=raw
            receipts[latest]=sha(raw)
            final[arm]=dict(name=latest,sha256=sha(raw),copies=1,folder=folder)
        evidence=tag("HANDED-%s-%d"%(role,seed))
        h=dict(seed=seed,index=index,receipts=receipts)
        entries.append(dict(seed=seed,exit_rc=0,check_rc=0,head="gate passed",tail="F ACCEPTED, C accepted",
           exited=True,judged="none",acceptance=0,open=[],past_label_opens=1 if k==2 else None,
           latest_complete=True,evidence=evidence,handed=h,final=final))
        act=final["F_acted"]
        proofs.append(s.Entry(seed,0,0,"gate passed","F ACCEPTED, C accepted",0,"none",0,evidence,F,
                              act["name"],act["sha256"]))
    admin=tag("administrative-"+role)
    design=tag("original-design-"+role)
    c=s.Case(role,s.ROOTS[k],release,parent,admin,programs,design,(0,0,0),0,tuple(proofs))
    x=dict(role=role,root=c.root,release=release,parent=s.asdict(parent),administrative=admin,
           programs=programs,design_proof=design,prelabel_codes=[0,0,0],proof_complete=True,
           unresolved_HOLD=[],exited=True,entries=entries,
           joint=None if k<2 else dict(attempt="joint/a01",exited=True,exit_rc=0,acceptance=2,disposition="HELD"))
    return j.wire(x),s.fingerprint(c),data
original=tuple(make(i) for i in range(3))
# Single semantic change. Recompute the synthetic custody hashes to keep the identity layer valid.
wrong=make(1,True)
class Fake:
    def __init__(self,mutation=None):
        self.events=[]
        self.paths=[]
        self.summaries=[]
        self.decline=mutation=="ack"
        self.parts=(original[0],wrong if mutation=="W2" else original[1],original[2])
    def acquire(self,scope,code):
        self.events.append("acquire")
        self.code=code
        return j.wire(dict(ticket=ticket,scope=scope,code=code,exclusive=True,new_label_access=False,
                    receiver="custodian-summary-only",parent=s.asdict(parent),input=ip,npz_root=base,
                    input_authority=parent.root_binding,admin_pins=[sha(x[0]) for x in self.parts],
                    case_pins=[x[1] for x in self.parts]))
    def admin(self,t,r):
        self.events.append("admin-"+r)
        return self.parts[s.CASES.index(r)][0]
    def take(self,t,logical,path,pin):
        self.paths.append(path)
        if logical[0]=="speed":return source[path]
        return self.parts[s.CASES.index(logical[0])][2][path]
    def confirm(self,t,z,summary):
        role=z["role"]
        self.events.append("confirmation-"+role)
        self.summaries.append(summary)
        k=s.CASES.index(role)
        raw,pin,_=self.parts[k]
        seeds=s.SEEDS[:1] if k<2 else s.SEEDS
        mode="pre06" if k<2 else "three"
        h=sha(j.wire([ticket,self.code,role,sha(raw),pin,mode,seeds,sha(summary)]))
        if self.decline and k==1:return None
        if t==ticket and z==dict(role=role,case_pin=pin,review_pin=h,mode=mode,seeds=seeds,status="passed"):
            return ticket,role,h,"accepted"
# Observe only this in-memory example. No replacements of any numerical routine.
seen_matrix=[]
handed_bytes=[]
parts=[]
def observe(frame,event,ret):
    co=frame.f_code
    if co.co_filename==p.__file__:
        if co.co_name=="matrix" and event=="return":seen_matrix.append(ret)
        if co.co_name=="decode" and event=="call":
            loc=frame.f_locals
            if loc["name"].startswith("F_acted"):handed_bytes.append(loc["blob"])
        if co.co_name=="reduction" and event=="call":parts.append(frame.f_locals["M"])
    if co.co_filename==seg.__file__ and co.co_name=="appendix" and event=="call":
        parts.append(frame.f_locals["draws"])
a=Fake()
sys.setprofile(observe)
try:
    result=j.once(a)
finally:
    sys.setprofile(None)
ck("positive stages",a.events,["acquire","admin-planted","confirmation-planted","admin-blank",
                                "confirmation-blank","admin-formal","confirmation-formal"])
ck("positive result",result.get("status"),"aggregate")
ck("single output",set(result),{"status","summary"})
ck("last only",result["summary"]==a.summaries[-1],True)
ck("one source + fifteen latest",(len(a.paths),len(set(a.paths)),set(a.paths)==set(source).union(
      *(set(x[2]) for x in original))),(66,66,True))
ck("one matrix",len(seen_matrix),1)
M=seen_matrix[0]
ck("same matrix on all two-mask, donor, and appendix calls",(len(parts),all(x is M for x in parts)),(15,True))
ck("same acted bytes in support and analysis", (len(handed_bytes), len(set(map(id,handed_bytes))),
          sorted([sum(u is v for v in handed_bytes) for u in handed_bytes])), (10,5,[2]*10))
def close(label,x,y):
    say(label,"observed",x,"expected",y,"abs_tol",1e-12)
    if not np.allclose(x,y,rtol=0.,atol=1e-12):raise SystemExit(2)
for k,b in enumerate(a.summaries):
    t=json.loads(b)
    factor=[1,2,2][k]
    ck("seed scope "+str(k),(t["passers"],t["scope"],t["fallback"] is None),
       ([20261006],"single_only",True) if k<2 else (list(s.SEEDS),"joint",False))
    z=t["stationary"]["P10"]
    close("P10, I, R, fixed, paired donor "+str(k),[z["groups"]["low"]["D0"]["point"],
        z["groups"]["rest"]["D1"]["point"],z["I"]["point"],z["R"]["point"],
        t["stationary"]["near_stationary"]["groups"]["low"]["D0"]["point"],
        t["donor"]["all"]["paired"]["point"], t["donor"]["own"]["paired"]["point"]],
        [0,0,0,factor/10,-factor,-1.5*factor,-1.5*factor])
    extra=t["middle_high"]
    close("cuts "+str(k),list(extra["seventh_cut_mps_by_fold"].values()),[6.3]*5)
    for label,mask,mean,contrib in [("v3_v6",(kind>=3)&(kind<7),-3,-1.2),
                                      ("v7_v9",kind>=7,4,1.2)]:
        r=extra[label]
        ck("count "+label,(r["n"],r["missing"]),(int(mask.sum()),None))
        close("point "+label,[r["point"],r["contribution_full_mm"]],[factor*mean,factor*contrib])
        picked=mask[M]
        sample=(factor*d[M]*picked).sum(axis=1)/picked.sum(axis=1)
        close("paired band "+label,r["A95"],np.quantile(sample,[.025,.975]).tolist())
    if k==2:
        fb=t["fallback"]["table"]
        for support in ["all","own"]:
            close("fallback "+support,[fb[support][x]["point"] for x in p.TAGS],[-.4,-2.4,-1.4,-.4,-1.4])
        ck("all seed folds",[len(fb["seeds"][str(seed)]["fold_totals"]) for seed in s.SEEDS],[5]*3)
# Same total and same layer sums. Only the ordering of the verified column has changed.
swapped=d.copy()
swapped[[3,4]]=swapped[[4,3]]
swapped.flags.writeable=False
ck("same totals",(swapped.sum(),swapped[3:7].sum()),(d.sum(),d[3:7].sum()))
observed="not rejected"
try:env["_verify_column"]([({S:g+d,G:g},None,None,None)],swapped,sha(d.tobytes()))
except p.Stop as exc:observed=str(exc)
ck("negative one field, reordered delta",observed,"column-pin")
for change,phase in [("W2","calculation"),("ack","confirmation")]:
    trial=Fake(change)
    got=j.once(trial)
    ck("negative "+change,got,dict(status="STOP",role="blank",phase=phase))
    ck("no formal admission "+change,trial.events,["acquire","admin-planted","confirmation-planted",
       "admin-blank"]+(["confirmation-blank"] if change=="ack" else []))
    ck("no formal read "+change,(len(trial.paths),len(set(trial.paths)),set(trial.paths).isdisjoint(original[2][2])),
                                 (57,57,True))
ck("host after",sha(target.read_bytes()),J)
for name,path,h in j.CODE:ck("after "+name,sha(path.read_bytes()),h)
ck("after post",sha(Path(p.__file__).read_bytes()),s.POST_SHA)
ck("after kernel",sha(p.KERNEL.read_bytes()),p.PIN)
ck("after",sha(src.read_bytes()),sys.argv[1])
say("RESULT: PASS")
