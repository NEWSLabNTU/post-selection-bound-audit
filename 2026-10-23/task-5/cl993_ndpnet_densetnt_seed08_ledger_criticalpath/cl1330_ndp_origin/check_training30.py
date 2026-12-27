"""PC-only differential checks. No site access, runtime credentials, or data paths.
The receipt catalog is authentic. Payloads below are generated in memory only.
The positive payload case starts at the internal join, not a bypass in bind().
"""
import ast
import hashlib
import io
import json
import sys
from copy import deepcopy
from pathlib import Path
from types import SimpleNamespace

import numpy as np

HERE = Path(__file__).resolve().parent
T = HERE.parents[1]
R = Path("cl436_womd_reader_implementation/k31_cl1027")
PC = T/R/"cl1330_ndp_t1_pc"
ND = T/"cl1330_keyan10/ndp"
CODE = ND/"s5_staged/code"
ROOT = CODE/"tree"
ENTRY = ROOT/R/"cl1257_main"
DEV = ROOT/R.parent/"s12/records/cl885_candidate_and_A/candidate/dev35"
assert __debug__ and sys.flags.isolated and sys.dont_write_bytecode and Path.cwd()==T

def sha(b):
    return hashlib.sha256(b).hexdigest()

def checked(p, h):
    b = p.read_bytes()
    assert sha(b)==h, p.name
    return b

checked(HERE/"training30.py","ab61cbb4df730703bfafe55e75ff4fec27a690ca4aaf3c39f729b5d141e4fccf")
checked(PC/"bind_pc.py","0d7dcbbfd086e5dc56a801b0dfc6f43484869e75e109a92a2bc7530161381d4f")
sys.path[:0] = [str(HERE),str(PC)]
import training30 as tr
import bind_pc

def wire(x):
    return json.dumps(x,sort_keys=True,allow_nan=False,ensure_ascii=False).encode()

def passed(label):
    print("PASS",label,flush=True)

def reject(label, fn):
    try:
        fn()
    except (ValueError,KeyError):
        passed("rejected "+label)
        return
    raise AssertionError(label)

# Passive metadata. No signer or production parent is constructed.
cfg, env = bind_pc.fields()
assert bind_pc.READER==tr.READER and cfg["train_sha"]==tr.TRAIN
assert all(rec["producer_record_verified"] is rec["paired_environment_resolved"] is False
           and rec["build"]==rec["precision"]=="unknown" for rec in env.values())
link = json.loads(checked(PC/"reader_link.json","6f8d48cd424fca5d7c2c008c3a92801a7ce4030cc2d983fa27fed227fb001b72"))
assert link["reader_manifest"]==tr.READER and link["authority"] is False
refs = (ENTRY/"train_refs.json").read_bytes()
match = (HERE/"T1_SOURCE_MATCH.json").read_bytes()
rows, files, marker = tr.catalog(refs,match)
doc = json.loads(checked(ND.parent/"records/numeric_sources_ndp_r2.json",tr.SOURCE_MAP))
assert doc["authorization"] is False and doc["runtime_verified"] is False and doc["signoff"] is None
for s in tr.KEYS:
    assert doc["per_seed"][s]["calibration"]==rows[s]["calibration_files"]
    assert cfg["ledgers"][s]==rows[s]["historical_241"]
passed("original 63-reader code, 3x7 fields, 9 references and numeric source map only")
reject("changed match receipt",lambda:tr.catalog(refs,match+b" "))
reject("changed train references",lambda:tr.catalog(refs+b" ",match))

# Read only the exact approved source tree. No application module initialization.
def source(path):
    return checked(path,cfg["code"][path.relative_to(ROOT).as_posix()])

def functions(p,names,context):
    ns = dict(context)
    nodes = [f for f in ast.parse(source(p)).body if isinstance(f,ast.FunctionDef) and f.name in names]
    assert {f.name for f in nodes}==set(names)
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(p),"exec"),ns)
    return SimpleNamespace(**{name:ns[name] for name in names})

sys.path[:0] = [str(DEV),str(DEV/"cl298")]
import cl240_core, cl247_core
from womdr import draws, common
for mod in (cl240_core,cl247_core,draws,common):
    source(Path(mod.__file__))
r = functions(ROOT/R/"cl1084_g/candidate/reader_r2.py",
              ["require","finite","training","encode","sha"],dict(np=np,hashlib=hashlib,json=json))
r.C = cl240_core
adapter = functions(ENTRY/"adapter_r3.py",["need","digest","consume_training"],{"re":__import__("re")})
mp = ENTRY/"main.py"
main = functions(mp,["identity","profiles"],dict(r=r,profile=cl247_core,draws=draws,np=np,sha=r.sha,encode=r.encode))
def block(start,end):
    text = ast.parse(source(mp))
    body = sorted([n for n in ast.walk(text) if isinstance(n,ast.stmt) and
                   start<=n.lineno and n.end_lineno<=end and n.col_offset==8],
                  key=lambda n:n.lineno)
    assert body[0].lineno==start and body[-1].end_lineno==end
    return compile(ast.Module(body=body,type_ignores=[]),str(mp),"exec")

consume = block(381,395)
scoring = next(n for n in ast.parse(source(mp)).body if isinstance(n,ast.FunctionDef) and n.name=="scoring")
profile_nodes = [n for n in scoring.body if 219<=n.lineno<=221]
assert len(profile_nodes)==3
profile_attach = compile(ast.Module(body=profile_nodes,type_ignores=[]),str(mp),"exec")

# Deliberately incomplete non-releasable metadata: no external approvals or session.
# Real catalog on public bind: never fetch. All later positive data use synthetic rows.
demo = dict(cfg,training_status={s:"available" for s in tr.KEYS},review_only=False,
            numeric_inventory_sha256=sha(b"placeholder for non-issuable synthetic metadata"))
pin = main.identity(demo)
adm = dict(binding=pin,marker_sha256=marker,source_map_sha256=tr.SOURCE_MAP,
           files=files,profiles={s:{"status":"pending"} for s in tr.KEYS})

def unused(name):
    raise AssertionError("pre-read")
def pre(demo,adm):
    return tr.bind(demo,main.identity(demo),train_refs=refs,source_match=match,admission=adm,load_once=unused)

pre(demo,adm)
passed("passive injection fetches nothing; no reader activation")
reject("source map used as formal inventory",lambda:pre(dict(demo,numeric_inventory_sha256=tr.SOURCE_MAP),
       dict(adm,binding=main.identity(dict(demo,numeric_inventory_sha256=tr.SOURCE_MAP)))))
reject("wrong map",lambda:pre(demo,dict(adm,source_map_sha256=marker)))
reject("wrong marker",lambda:pre(demo,dict(adm,marker_sha256=tr.MATCH)))
reject("missing administrative file",lambda:pre(demo,dict(adm,files=dict(list(files.items())[1:]))))
reject("wrong administrative binding",lambda:pre(demo,dict(adm,binding=marker)))
reject("no training profile decision",lambda:pre(demo,dict(adm,profiles={})))
reject("unverified reference",lambda:pre(demo,dict(adm,profiles=dict(adm["profiles"],
       **{tr.KEYS[0]:dict(status="accepted_aggregate",reference=marker,origin_verified=False,summary_only=True)}))))
reject("not an aggregate",lambda:pre(demo,dict(adm,profiles=dict(adm["profiles"],
       **{tr.KEYS[0]:dict(status="accepted_aggregate",reference=marker,origin_verified=True,summary_only=False)}))))

def pack(cuts,values):
    out = io.BytesIO()
    np.savez(out,cuts=cuts,values=values)
    return out.getvalue()

def sample():
    sim = deepcopy(rows)
    payload, want = {},{}
    for i,s in enumerate(tr.KEYS):
        # No training record bytes exist here. Only a fixture digest.
        seed = int(s)
        mf,tf,rf = tr._names(s)
        checkpoint = sha(("dummy-model"+s).encode())
        sim[s]["historical_241"] = {"checkpoint":checkpoint}
        cuts = np.arange(9,dtype="<f8")+0.5
        values = (np.arange(600,dtype="<f8").reshape(10,30,2)-300)*(i+1)
        want[seed] = (cuts,values)
        payload[tf] = pack(cuts,values)
        mh = sha(("records-hash-only"+s).encode())
        info = sim[s]["counts_evidence_only"]
        meta = dict(model="ndpnet",seed=seed,weight_sha256=checkpoint,records_sha256=mh,
                    table_sha256=sha(payload[tf]),frame=tr.FRAME,rule=tr.RULE,roots=100,
                    records=info["selected"],selected=info["selected"],used=info["used"],
                    per_stratum=info["per_stratum"],v0_counts_1mps=[info["used"]]+[0]*30)
        payload[mf] = wire(meta)
        sim[s]["calibration_files"] = {n:dict(bytes=len(payload[n]),sha256=sha(payload[n])) for n in (mf,tf)}
        sim[s]["calibration_files"][rf] = dict(sha256=mh)
    return sim,payload,want

def actual_loop():
    sim,payload,want = sample()
    cfg2 = dict(demo,ledgers={s:sim[s]["historical_241"] for s in sim})
    pin2 = main.identity(cfg2)
    profiles = deepcopy(adm["profiles"])
    ref = sha(b"dummy-aggregate")
    profiles[tr.KEYS[1]] = dict(status="accepted_aggregate",origin_verified=True,summary_only=True,reference=ref)
    hashes = {n:v["sha256"] for row in sim.values() for n,v in row["calibration_files"].items()}
    approval = dict(adm,files=hashes,binding=pin2,profiles=profiles)
    calls = []
    def fetch(name):
        calls.append(name)
        return payload.pop(name)
    obj = tr._Training(pin2,sim,tr._join(cfg2,pin2,approval,sim,hashes,marker),fetch)
    dbs = {seed:(SimpleNamespace(checkpoint=b["checkpoint"]),dict(b))
           for seed in tr.SEEDS for b in [cfg2["ledgers"][str(seed)]]}
    exec(consume,dict(cfg=cfg2,pin=pin2,dbs=dbs,runtime=obj,r=r,adapter_r3=adapter,need=r.require))
    assert obj.finish() is True and not payload
    assert calls==[n for s in tr.KEYS for n in tr._names(s)[:2]]
    for seed,(_,item) in dbs.items():
        table = item["calibration"]
        assert tuple(table["support"])==tuple(sim[str(seed)]["counts_evidence_only"]["per_stratum"])
        actual = r.training(table,"NDPNet",seed,item["checkpoint"])
        assert all(a.tobytes()==b.tobytes() for a,b in zip(actual,want[seed]))
        assert item["training_profile"]==({"accepted_profile_ref":ref} if seed==tr.SEEDS[1] else "pending")
    passed("main L381-395 + training + consume_training, three seeds, six unique buffer requests, byte equality")
    reject("fourth call",lambda:obj.training_disposition(pin2,tr.SEEDS[0],"available"))
    return dbs

dbs = actual_loop()
# The same evaluation-side profile must be computed under either training disposition.
history, actions, targets, speeds = [],[],[],[]
for i in range(9):
    xy = np.zeros((1,21,2))
    xy[0,:,0] = np.arange(-20,1)
    history.append(dict(s0_obj_trajs=xy,s0_obj_trajs_mask=np.ones((1,21),dtype=bool)))
    y = np.zeros((30,2))
    y[:,0] = np.arange(1,31)
    actions.append({"Y":[y+1.]})
    targets.append(y)
    speeds.append(10.)
M = draws.build_matrix(len(speeds))
checks = []
for seed in tr.SEEDS[:2]:
    meta = dbs[seed][1]
    space = dict(meta=meta,profiles=main.profiles,history=history,actions=actions,targets=targets,speeds=speeds,M=M)
    exec(profile_attach,space)
    result = space["prof"]
    assert result.pop("training")==meta["training_profile"] and result["mix"]=="unavailable"
    for t in (10,20,30):
        for family,value in (("CV",0.),("top1",1.)):
            for layer in ("all","p2","p2a1"):
                cell = result[f"{family}_{t}_{layer}"]
                assert cell["n"]==9 and cell["mean_m"]==value and cell["median_m"]==value
            assert result[f"{family}_{t}_p0"]=={"n":0}
    checks.append(wire(result))
assert checks[0]==checks[1]
passed("main L160-184 and L219-221 evaluation 12b unchanged under pending vs aggregate, CV/top1, 1/2/3s, P3, acceleration, small cells")

def bad_payload(kind):
    sim,payload,want = sample()
    seed = tr.SEEDS[0]
    row = sim[str(seed)]
    mf,tf,rf = tr._names(seed)
    meta = json.loads(payload[mf])
    cuts,values = want[seed]
    if kind=="changed_raw":
        payload[tf]+=b"!"
    elif kind=="changed_meta":
        payload[mf]+=b"!"
    else:
        if kind=="first_cut": cuts[0]=0.25
        if kind=="descending": cuts[3]=1.
        if kind=="dtype": values=values.astype("f4")
        if kind=="zero": values.fill(0)
        if kind=="shape": values=values[:9]
        if kind=="nonfinite": values[0,0,0]=np.nan
        payload[tf]=pack(cuts,values)
        meta["table_sha256"]=sha(payload[tf])
        if kind=="seed": meta["seed"]+=1
        if kind=="weight": meta["weight_sha256"]=marker
        if kind=="record": meta["records_sha256"]=marker
        if kind=="table": meta["table_sha256"]=marker
        if kind=="frame": meta["frame"]="other"
        if kind=="support": meta["per_stratum"][0]=4
        if kind=="support_type": meta["per_stratum"][0]=3174.
        if kind=="support_order": meta["per_stratum"].reverse()
        if kind=="bins": meta["v0_counts_1mps"][0]-=1
        if kind=="support_missing": del meta["per_stratum"]
        payload[mf]=wire(meta)
        # Fixed fixture envelopes mirror each invalid input so the semantic checks are exercised.
        for name in (mf,tf):
            row["calibration_files"][name]=dict(bytes=len(payload[name]),sha256=sha(payload[name]))
    obj=tr._Training(pin,sim,{},payload.pop)
    assert obj.training_disposition(pin,seed,"available")
    reject(kind,lambda:obj.bound_table(tr.TRAIN,"NDPNet",seed,row["historical_241"]["checkpoint"]))
    assert obj._next==-1

for kind in ("changed_raw","changed_meta","seed","weight","record","table","frame",
             "support","support_type","support_order","support_missing","bins",
             "dtype","zero","shape","nonfinite","first_cut","descending"):
    bad_payload(kind)
passed("no registration, timing, training records, private tables, truths, hosts or publication")
