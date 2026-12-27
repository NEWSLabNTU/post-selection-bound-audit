"""PC synthesis only. Fail if any negative is accepted."""
from fixture_r3 import *
from contextlib import contextmanager
from copy import deepcopy
import re
root=h.H/"records"/sys.argv[1]
root.mkdir()
T5=h.H.parents[2]
def required():
    c=(T5/"cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md").read_text("utf-8-sig").splitlines()
    s=(T5/"cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/R1_READER_SPEC_R3_FROZEN.md").read_text("utf-8-sig").splitlines()
    found={}
    for i,x in enumerate(c):
        m=re.match(r"\| ((?:[PDEKT]\d+[ab]?|Next-[ABCD])) ",x)
        if m:found[m[1]]=i+1
    for i,x in enumerate(s):
        m=re.match(r"- \*\*(R1-\d+)",x)
        if m:found[m[1]]=i+1
    return found
def table(lines,expected):
    got={}
    for x in lines:
        k,fn,desc,line,case=x.strip("|").split("|")
        if k in got or not (fn and desc and case):raise ValueError("row")
        got[k]=int(line)
    if got!=expected:raise ValueError("coverage")
def docs():
    lines=[x for x in (h.H/"COVERAGE_r2.psv").read_text("utf8").splitlines() if x]
    d=required()
    print("H1 actual",lines,"expected",d)
    table(lines,d)
    for i,x in enumerate(lines):deny("H1 omit "+x.split("|")[1],lambda:table(lines[:i]+lines[i+1:],d))
    items=(h.H/"INPUTS_NDP.psv").read_text("utf8").strip().splitlines()
    eq("H6 rows",[x.split("|")[1] for x in items],"L06 L07 L08 MENU CACHE HIST FOLD SOURCE GATE TRAIN RELEASE S0".split())
    for p in ["cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh","cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh","cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/RUN_NDP08_243_FORMAL_CL1017.sh","cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/NDP06_243_FORMAL_LAUNCH_RECEIPT_20261209.json"]:
        print("H6 source",p,l.digest(T5/p))
        for x in (T5/p).read_text("utf-8-sig").splitlines():
            if re.match(r'^(?:W=|N=|S=|O=|A=|I=|C=|CK=|AD=|AC=|[a-f0-9]{64} |  "formal_|  "exact_script)',x):print(x)
    print("H6 SQL columns expected from producer",producer()[0][1],"observed",items[-1])
    for field in re.findall(r"[(,](\w+) (?:TEXT|INTEGER|BLOB)",l.SCHEMA[1]):assert field in items[-1]

class Runtime:
    scope="synthetic"
    def __init__(self,folds):
        self.sign={x[0]:1-2*((j//5)%2) for j,x in enumerate(folds)}
        self.started=[];self.done=[];self.reads=0
    def verify(self,pin,cfg):return self.scope==cfg["scope"]
    @contextmanager
    def reserve(self,pin,seed,kind):
        assert kind=="T1" and self.started==self.done and seed==seeds[len(self.started)]
        self.started.append(seed)
        yield self
    def accept(self,seed,digest):
        assert self.started[-1]==seed and len(digest)==64
        self.done.append(seed)
    def read(self,seed,w):
        self.reads+=1
        return seed,w,np.ones(30,bool),np.tile([self.sign[w]*.5,0.],(30,1))

def selected(scene,rt):
    # For each fold, exactly balanced training errors about x=2. The residual prior
    # predicts the planted sign. Gate-tuned maximal utility uses the extremal offset.
    want=["R",1 if rt.sign[scene["id"]]>0 else 2,0]
    got=scene["F0-29"]["S_action"]
    if got!=want:raise ValueError("S action %r expected %r"%(got,want))

def check(name,folds):
    cfg=config(root,name,folds)
    rt=Runtime(folds)
    out=root/(name+"-result")
    (root/(name+".json")).write_bytes(r.encode(cfg))
    for k in ("code","roster","folds","features_sha","cache_sha","clearance","source","positive_control"):
        bad=deepcopy(cfg);bad[k]=""
        deny("H3 missing "+k,lambda:h.execute(bad,h.identity(bad),rt,out,True))
    for seed in seeds:
        for k in ("checkpoint","receipt_sha","accepted"):
            bad=deepcopy(cfg);bad["ledgers"][str(seed)][k]=""
            deny("H3 "+str(seed)+" missing "+k,lambda:h.execute(bad,h.identity(bad),rt,out,True))
    deny("H2 release pin",lambda:h.execute(cfg,"0"*64,rt,out,True),phrase="release")
    eq("H3 reservations",(rt.started,rt.reads),([],0))
    badrt=Runtime(folds)
    with patch.object(badrt,"read",side_effect=ValueError("fault")):
        deny("H2 after entry",lambda:h.execute(cfg,h.identity(cfg),badrt,root/(name+"-fault"),True),phrase="fault")
    eq("H2 no continuation",(badrt.started,badrt.done),([seeds[0]],[]))
    j=h.execute(cfg,h.identity(cfg),rt,out,True)
    eq(name+" H2 three serial",rt.done,list(seeds))
    eq("H2 reads",rt.reads,3*len(folds))
    eq("H2 passers",j["n_passing"],3)
    eq("H2 pairs",len(j["extension"]["pairs"]),3)
    eq("H2 signed output",len(j["per_seed"]),3)
    products=[];parts={}
    for seed in seeds:
        z,parts[seed]=h.accepted(out,seed,j["receipts"][seed],h.identity(cfg))
        products.append(z)
        eq("H2 recomputed all",z["checked"],len(folds)*(63+62))
        eq("H2 site",z["projection"]["status"],"complete")
        eq("H2 donor reuse",z["projection"]["donor_sequence"]["equal"],True)
        eq("H2 profiles",len(z["profiles"]),81)
        eq("H2 W3",z["W3_status"],"pending")
        eq("H2 controls",set("first K1 K2 K7".split())<=set(z["controls"]),True)
        eq("H2 signed profile",z["profiles"]["top1_30_all"]["mean_m"],2.)
        for s in z["scenes"]:selected(s,rt)
        eq("H5 correct active keys",sum(not s["F0-29"]["S_abstain"] for s in z["scenes"]),len(folds))
        print(name,seed,z["controls"]["K1"],"projection",z["projection"]["site_index"],"expected complete",flush=True)
    s=deepcopy(products[0]["scenes"][0])
    s["F0-29"]["S_action"][2]=1
    deny("H5 other incoming",lambda:selected(s,rt),phrase="S action")
    with ExitStack() as stack:
        rows,dbs=h.bind(cfg,stack)
        m=rows[0]
        pack=r.prepare_scene(m,l.window(*dbs[seeds[0]],m),r.MODELS[name])
        gt=Runtime(folds).read(seeds[0],m["id"])[3]
        s["action_ade"][4]+=1.
        deny("H2 independent mismatch",lambda:h.reconcile(s,pack,gt),phrase="independent ADE")
    bad=deepcopy(products);bad[-1]["scenes"].pop()
    deny("H2 missing window",lambda:h.joint(name,bad,parts),phrase="joint windows")
    bad=deepcopy(products);bad[1]["scenes"][3]["F0-29"]["N6"]+=1.
    deny("H2 wrong arm",lambda:h.align(name,bad),phrase="paired arms")
    bad=deepcopy(j);bad["views"]["F0-29"]["W2"]["gt"]=1
    deny("H2 private field",lambda:h.disclosure(bad),phrase="private")
    bad=deepcopy(j);bad["gates"][0]["n"]=4
    deny("H2 small support",lambda:h.disclosure(bad),phrase="small cell")
    deny("H2 seed pin",lambda:h.accepted(out,seeds[0],"0"*64,h.identity(cfg)),phrase="signed seed")
    for view in h.VIEWS:
        rng=np.random.Generator(np.random.PCG64(20261115))
        I=rng.integers(0,len(folds),size=(20000,len(folds)))
        for k,(a,b) in dict(W1=("S","C_eval"),W4=("N6","C_eval"),W2=("S","N6")).items():
            x=np.array([[s[view][a]-s[view][b] for s in p["scenes"]] for p in products]).mean(axis=0)
            e=[x.mean(),*np.quantile(x[I].mean(axis=1),[.025,.975])]
            row=j["views"][view][k]
            print(view,k,"observed",row,"expected point and A95",e)
            np.testing.assert_allclose([row["point"],*row["A95"]],e,rtol=1e-12,atol=1e-8)
    eq("H2 scale",j["delta_mm"],20.)
    eq("H2 states",[j["views"]["F0-29"][k]["state"] for k in ["W4","W2"]],["A","D"])
    for n in [2,1,0]:
        q=deepcopy(products)
        for z in q[n:]:z["gate"]["pass"]=False
        sub=h.joint(name,q,parts)
        eq("H2 dependency "+str(n),(sub["n_passing"],"delta_mm" in sub,len(sub["per_seed"])),(n,n>=2,n))
    f=lambda a,b:np.array([[a,10,b,10]]*3,float)
    eq("H2 E9 mean not pooled",h.average_ratios([dict(x=f(1,1)),dict(x=f(1,2))])["x"]["point"],.75)
    print(name,"PASS",flush=True)

docs()
folds=build(root)
assert sys.argv[2] in ("DenseTNT","NDPNet")
check(sys.argv[2],folds)
print("H1 H2 H3 H5 H6 synthetic PASS")
