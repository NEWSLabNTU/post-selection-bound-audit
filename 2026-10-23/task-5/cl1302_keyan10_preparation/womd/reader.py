"""Mechanical changes to an isolated overlay, no runtime or target imports."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from base import *
cfg=json.loads(identify('W15').read_bytes())
rows=[('seed','readback','excerpt_sha','checkpoint','payload','accepted','S0_F0_sha','match_excerpt_lines','review_source','unissued')]
assert cfg['review_only'] is True and cfg['model']=='NDPNet'
for i,(s,b) in enumerate(sorted(cfg['ledgers'].items()),16):
    x=identify('W%d'%i)
    assert sha(x)==b['readback_sha']
    assert lines(x)[0]=='BEGIN NDPNet '+s
    v=['NDPNet',int(s),b['payload'],b['checkpoint'],b['readback_sha']]
    assert hashlib.sha256(json.dumps(v,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()).hexdigest()==b['accepted']
    for n,f in [(2,'manifest_sha'),(3,'checkpoint'),(7,'payload'),(12,'S0_F0_sha')]:assert b[f] in lines(x)[n-1]
    assert cfg['order_sha'] in lines(x)[9] and cfg['folds'] in lines(x)[9]
    rows.append([s,str(x),sha(x),b['checkpoint'],b['payload'],b['accepted'],b['S0_F0_sha'],'1–3,7,10,12',sha(identify('W15')),','.join(k for k in ('plant','source','clearance','positive_control','scientific_approval') if cfg[k] is None)])
table('womd/BINDINGS.tsv',rows)
s=identify('J02').read_text('utf8')
m=once(s,'        need(cfg["scope"] in ("E9","T1"),"scope")','''        need(name=="NDPNet" and cfg.get("review_only") is False,"NDPNet final package required")
        need(cfg["scope"] in ("E9","T1"),"scope")''')
m=once(m,'        need(l.digest(Path(__file__).with_name("train_refs.json"))==cfg["train_sha"],"training references")','''        need(set(cfg["training_status"])==set(map(str,SEEDS)),"training status by seed")
        if "available" in cfg["training_status"].values():
            need(l.digest(Path(__file__).with_name("train_refs.json"))==cfg["train_sha"],"training references")''')
m=once(m,'        m.update(speed=x["speed"]','''        if not rehearsal:
            L=len(m["outside"])
            need((x["N"],x["L"],x["eligible_context"])==(len(m["slots"])-1+L,L,L>0),"context coverage")
        m.update(speed=x["speed"]''')
m=once(m,'    for k in ("source","clearance","positive_control"):','''    need(identity([[m["id"],m["index_number"],m["lexical"]] for m in ordered])==cfg["order_sha"],"order")
    for k in ("source","clearance","positive_control"):''')
m=once(m,'        db.scan(roster,True,pin)','''        count,eligible,features_sha=db.scan(roster,True,pin,actual_prepare=r.prepare_scene)
        need((count,eligible,features_sha)==(3299254,3247,b["S0_F0_sha"]),"actual S0 and both F0 paths")''')
m=once(m,'            b["calibration"]=runtime.bound_table(cfg["train_sha"],cfg["model"],seed,db.checkpoint)','''            # Each statement and scope is bound outside the run, before any reservation.
            status=cfg["training_status"][str(seed)]
            need(runtime.training_disposition(pin,seed,status) is True,"training disposition")
            if status=="available":
                table=runtime.bound_table(cfg["train_sha"],cfg["model"],seed,db.checkpoint)
                need(r.training(table,cfg["model"],seed,db.checkpoint) is not None,"bound table mismatch")
                b["calibration"]=table
            else:
                need(status in ("pending_absent","pending_invalid"),"no dummy or silent downgrade")
                b["calibration"]=None
            b["training_status"]=status''')
m=once(m,'    prof=profiles(history,actions,targets,speeds,M)','''    prof=profiles(history,actions,targets,speeds,M)
    # Actual training E10 profiles are separate. A table alone is not that evidence.
    prof["calibration_disposition"]=meta["training_status"]''')
m=once(m,'        with runtime.reserve(pin,seed,cfg["scope"]) as source:', '''        with runtime.reserve(pin,seed,cfg["scope"]) as source:
                need(runtime.source_matches(pin,seed,source,
                     "synthetic_only" if cfg["scope"]=="E9" else "signed_main") is True,"source domain")''')
m=once(m,'    (out/"joint.json").write_bytes(encode(j))','''    if cfg["scope"]=="E9":
        j["scope"]="K6 artificial outcomes only"
    (out/"joint.json").write_bytes(encode(j))''')
a=identify('J04').read_text('utf8')
b=once(a,'    def scan(self,menu,full,expected):','    def scan(self,menu,full,expected,*,actual_prepare=None):')
b=once(b,'                native,X=inputs(m,z,self.name)','''                native,X=inputs(m,z,self.name)
                if actual_prepare is not None:
                    need(full and self.name=="NDPNet","actual S0 path")
                    # Reuse this validated block. No extra file access or outcome source.
                    pack=[(k[0],v['xy'],v['scores'],int(v['top'])) for k,v in zip(r.physical(m),a)]
                    _,_,_,actual,views=actual_prepare(m,pack,r.MODELS[self.name])
                    need(actual.shape==native.shape and actual.dtype==native.dtype and
                         actual.tobytes()==native.tobytes() and list(X)==list(views),"S0 path")
                    for key in X:
                        need(views[key].shape==X[key].shape and views[key].dtype==X[key].dtype
                             and views[key].tobytes()==X[key].tobytes(),"F0 path")''')
# Explicit early stop before a provider reservation if final evidence is not independently matched.
m=once(m,'        need(pin==identity(cfg),"binding changed")','''        need(pin==identity(cfg),"binding changed")
        need(runtime.verified_evidence(pin,cfg,stage="plan" if cfg["scope"]=="E9" else "K6_pass") is True,
             "do not use control plan as final receipt")''')
diff=''
for f,x,y in [('main_candidate_r2.py',s,m),('r9_input.py',a,b)]:
    ast.parse(y)
    put('womd/reader/'+f,y)
    diff+=delta(x,y,'cl1257_main/'+f)
put('womd/reader.diff',diff)
print('accepted excerpts:',len(rows)-1)
print('r9 primitives models', [line[:110] for line in doc('W21') if 'MODELS' in line][:1])
