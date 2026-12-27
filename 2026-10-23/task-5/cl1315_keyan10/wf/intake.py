"""Mixin for the original authenticated issuer. No standalone capability."""
from .item7 import need,SEEDS
from .fields import PairStore,Fields
from .pair_store import private,put,checked,sync
from .descriptive import table
from .receipt import wire
import json,os

class Intake:
    def confirm_qualification(self,s,p):
        t=self._reservation
        need(not hasattr(self,'proof') and self._scan_taken and t.seed==s==p['seed'])
        need(t.pid==os.getpid() and t.digest==p['prelog'] and t.roster==p['roster'] and t.identity==p['identity'])
        n,f,k=p['counts']
        need((n,f,k)==(5867,9,5858) and f<=n//100 and n-f==k)
        need(len(bytes.fromhex(p['validity']))==32)
        self.proof=p.copy()
        return True
    def confirm_annotation_coverage(self,s,ann,r):
        need(self.proof['seed']==s and not hasattr(self,'coverage') and set(ann)<=set(r.ids))
        need(len(r.ids)==5858 and all(type(x['unresolved']) is int and x['unresolved']>=0 and
                 type(x['selected']) is set for x in ann.values()))
        self.coverage=[len(ann),len(r.ids)-len(ann),
            sum(not x['selected'] and not x['unresolved'] for x in ann.values()),
            sum(not x['selected'] and x['unresolved']>0 for x in ann.values())]
        return True
    def close_description(self,s,d):
        need(s==self.proof['seed'] and not hasattr(self,'description_pin'))
        # Private path from the independently admitted site, never an argument from the seed.
        root=self.original.private_stage(self._reservation)
        private(root)
        data=wire([s,self.proof,self.coverage,d])
        path=root/'NATIVE_PRIVATE.json'
        pin=put(path,data)
        sync(root)
        checked(path,pin)
        self.description_pin=pin
        return self.original.bind_private_exit_member(self._reservation,path.name,pin)
    def qualified(self,m,r):
        need(not hasattr(self,'native_records'))
        proofs={};exits={};cov={};self.native_records={}
        for s in SEEDS:
            cert=self.original.verified_stage_exit(s,r)
            need(cert.seed==s and cert.verified is True and cert.rc==0)
            private(cert.root)
            path=cert.root/'NATIVE_PRIVATE.json'
            b=path.read_bytes()
            from hashlib import sha256
            need(sha256(b).hexdigest()==cert.files[path.name])
            seed,p,c,d=json.loads(b)
            need(seed==s and cert.reservation==dict(p)['prelog'])
            proofs[s]=dict(p);exits[s]=True
            cov[s]=c
            self.native_records[s]=dict(d)
        need(all(x==cov[SEEDS[0]] for x in cov.values()))
        self.census=dict(eligible=5867,exceptions=9,scored=5858,
           annotation_columns=['annotated','absent','explicit_empty','unresolved_only'],counts=cov)
        return m.site_calls.qualified_roster(r,proofs,exits)
    def publish_native(self,gates):
        # Only after core retention. Do not claim a descriptive estimate for a missing arm.
        result=table(self.native_records,gates)
        root=self.original.verified_private_aggregate_root()
        private(root)
        for name,obj in [('CENSUS.json',self.census),('NATIVE_DESCRIPTIVE.json',result)]:
            path=root/name
            b=json.dumps(obj,ensure_ascii=False,allow_nan=False,separators=(',',':')).encode()
            pin=put(path,b)
            sync(root)
            checked(path,pin)
            need(self.original.bind_aggregate_member(name,pin) is True)
        return True
    def empty_pair_once(self,seeds,mm,ids):
        proof=self.original.verified_pair_threshold(seeds,mm,ids)
        return PairStore(proof.root,seeds,mm,ids,Fields(proof))

def supervised(original,signed,fn,*args):
    # Caller authenticates the exact phase, process, artifacts and operation.
    bound=original.authorize_existing(signed,fn)
    try:return fn(*args)
    except BaseException as exc:
        original.preserve_original_failure(bound,type(exc).__name__)
        raise
