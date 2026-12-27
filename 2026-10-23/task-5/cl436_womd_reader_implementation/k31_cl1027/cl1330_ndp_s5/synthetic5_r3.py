"""Memory-only adapter integration. Mocked training budgets excluded. No receiver, admission or real files."""
from pathlib import Path
from io import BytesIO
import hashlib,sys,json,os
from types import SimpleNamespace as NS
sys.path.insert(0,str(Path(__file__).resolve().parent/"code"))
import host5 as h
import numpy as np
M,B,O,A,S=h.modules()
pins=json.loads(h.checked(h.HERE/"s5_source_pins.json",h.SEAL))
cfg=h.configuration(M,S,pins,"0"*64)
assert cfg["ledgers"]==pins["ledgers"] and cfg["training_status"]==pins["training_status"]
import projected, policies
projected.PJ.wording()
assert policies.core.Config().threads==1
for i in range(3):
    m=dict(lexical=5,heading=0.,origin=[0.,0.],speed=(.49,.5,5.)[i])
    y=S.background(m,S.SEEDS[i],np.zeros((6,30,2)),1)
    expected=np.random.default_rng([125705,1268,1,1,i,5]).choice([-5.,5.],size=(30,2))
    expected[:,0]+=np.arange(1,31)/30*((i-1)*20)
    assert np.array_equal(y,expected/1000)
print("PASS config, original code manifest, projection wording, 3 tier/seed cases",flush=True)
rng=np.random.default_rng(771)
ordered=[]
for n in range(25):
    key="fixture"+str(n)
    fold=O.fold(key)
    m=dict(id=key,slots=list(range(32)),outside=[32],index_number=n,fold=fold,actions=94,
           heading=.2,origin=[4.,7.],context=rng.normal(size=18),speed=(.1,1.,6.)[sum(r["fold"]==fold for r in ordered)%3]+n/100,
           history=dict(s0_obj_trajs=np.zeros((32,21,39)),s0_obj_trajs_mask=np.ones((32,21),bool)))
    m["cv"]=np.tile(m["origin"],(30,1))
    ordered.append(m)
lex=sorted(m["id"] for m in ordered)
for m in ordered:m["lexical"]=lex.index(m["id"])
assert set(m["fold"] for m in ordered)==set(range(5))
class DB:
    name="NDPNet"
    checkpoint="synthetic"
    def __init__(self,seed):
        self.seed=seed
        self.index={}
        blob=bytearray()
        for m in ordered:
            a=np.zeros(m["actions"],dtype=S.ROW)
            start=len(blob)//2933
            a["ordinal"]=start+np.arange(len(a))
            a["scores"]=rng.random((len(a),6))
            a["top"]=a["scores"].argmax(1)
            a["xy"]=m["origin"]+(rng.normal(0,.012,(len(a),6,1,2))+np.array([2.,.1]))*S.U[:,None]
            raw=a.tobytes()
            self.index[m["id"]]=start,len(a),None,hashlib.sha256(raw).hexdigest()
            blob.extend(raw)
        self.path=NS(open=lambda mode:BytesIO(blob))
    def window(self,m):
        start,n,_,_=self.index[m["id"]]
        with self.path.open("rb") as f:
            f.seek(start*2933)
            a=np.frombuffer(f.read(n*2933),M.adapter.ROW)
        return list(zip(M.r.menu(m["slots"],m["outside"],M.r.MODELS["NDPNet"]),a["xy"],a["scores"],a["top"]))
dbs={s:(DB(s),{}) for s in S.SEEDS}
# Small support only in THIS process. Existing policy engine training is outside this delta check.
S.PLAN.update(windows=len(ordered),eligible=len(ordered),actions=len(ordered)*94)
cfg.update(order_sha=M.identity([[m["id"],m["index_number"],m["lexical"]] for m in ordered]),
           positive_control=M.identity(S.PLAN),scientific_approval=M.identity(S.PLAN))
def policy_boundary(scenes,actions,targets,speeds,design,fit,history,*,seed,geometry_result):
    assert len(actions)==len(scenes)==len(targets) and all(not a for a in actions)
    for s in scenes:policies.action_map(s)
    return policies.second(scenes,geometry_result)
policies.run=policy_boundary
receipt=dict(config=M.identity(cfg),authorization=cfg["clearance"],scope="E9",source=cfg["source"],
             reader=cfg["code"],ledger_refs=cfg["ledgers"],shared_support=cfg["order_sha"],
             bound_folds=cfg["folds"],training_status=cfg["training_status"],plan=cfg["scientific_approval"],
             readback_verified=True,isolation_verified=True,source_kind="synthetic_only",
             independent_domain=True,no_truth_handle=True)
print(S.run(M,B,O,A,cfg,receipt,ordered,dbs,lambda *a:print(*a,flush=True)))
