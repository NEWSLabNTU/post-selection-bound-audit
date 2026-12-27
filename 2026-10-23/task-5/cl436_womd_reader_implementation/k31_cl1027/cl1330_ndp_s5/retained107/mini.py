"""PC only. Twenty-five invented windows, in-memory synthetic integration. No issuance."""
from pathlib import Path
from io import BytesIO
import hashlib,sys,json
from types import SimpleNamespace as NS
here=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(here/'conditional_a02'/'code'),str(here)]
import host5 as h
import numpy as np
M,B,O,A,S=h.modules()
import policies
from retained107.engine import Series,SPEC,one,groups,Coverage,DIRECTED
from retained107.plants import independent_stream
cfg=dict(model='NDPNet',scope='E9',code=M.code(),review_only=False,
         training_status={str(s):'pending_control' for s in S.SEEDS},source='synthetic',ledgers='fixture',
         order_sha='fixture',folds='fixture',clearance='fixture')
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
# Added fields match check_s5_controls_pc.py. No replacement of policies.run.
for j,w in enumerate(ordered):
    hist=w['history']
    hist.update(cand_ids=w['outside'],slot_ids=w['slots'],
                cand_obj_trajs=np.zeros((1,21,39)),cand_obj_trajs_mask=np.ones((1,21),bool))
    hist['s0_obj_trajs'][1:,:,0]=np.arange(1,32)[:,None]
    hist['cand_obj_trajs'][0,:,0]=j/2
policies.core.setup_torch(policies.core.Config())
class Fixture:
    scope='E9'
    def __init__(self,group):
        self.group=group
        self.targets={}
        self.cfg=dict(cfg,plant=dict(SPEC,group=list(group)))
        self.cfg['positive_control']=self.cfg['scientific_approval']=M.identity(self.cfg['plant'])
        self.pin=M.identity(self.cfg)
    def verify(self,p,c):return self.pin==p==M.identity(c)
    def verified_evidence(self,p,c,stage):return stage=='plan' and self.verify(p,c)
    def audited_inputs(self,p):
        assert self.pin==p
        return dict(scope='E9',source='synthetic',reader=M.code(),ledger_refs='fixture',shared_support='fixture',
             bound_folds='fixture',training_status=cfg['training_status'],plan=self.cfg['positive_control'],
             readback_verified=True,isolation_verified=True,source_kind='synthetic_only',
             independent_domain=True,no_truth_handle=True)
    def independent_records(self,p,seed):
        assert p==self.pin
        db=dbs[seed][0]
        with db.path.open('rb') as f:
            for m in ordered:
                start,n,_,sha=db.index[m['id']]
                f.seek(2933*start)
                yield m,S.records(f.read(n*2933),m,start,sha)
    def bind_synthetic(self,p,s,y):
        assert p==self.pin and s not in self.targets and y.synthetic
        self.targets[s]=y
        return True
    def source_matches(self,p,s,y,t):
        return p==self.pin and t=='synthetic_only' and y is self.targets[s]
    def mark(self,*args):pass
