"""WF-MAIN. Private only. Site parent verifies real exits before any publication."""
from hashlib import sha256
import json
import math
import numpy as np
from .caller import Issuer,enter
from .adapter import roster_pin
from .item7 import SEEDS,need
from .receipt import wire
from .pair_store import private,put,checked,sync
from . import reduced

def write(root,name,b,bind):
    private(root)
    dst=root/name
    pin=put(dst,b)
    sync(root)
    checked(dst,pin)
    need(bind(name,pin) is True)
    return pin

class Output(Issuer):
    def match_draw_receipt(self,r,version,full,first,fresh):
        # parent.matrix_proof has regenerated the whole (20000,5858) stream.
        need(not hasattr(self,'draw16') and first==fresh and version==np.__version__)
        need(all(len(bytes.fromhex(x))==32 for x in (first,full)))
        self.draw16=(roster_pin(r),version,full,first)
        return True
    def _member(self,name,b):
        t=self._reservation
        return write(self.original.private_stage(t),name,b,
                     lambda n,h:self.original.bind_private_exit_member(t,n,h))
    def in_seed_profile_only(self,s,training):
        need(self._reservation.seed==s and not hasattr(self,'tr16'))
        need(set(training)=={'cells','a0_unavailable'})
        self.tr16=self._member('TRAIN_PROFILE_PRIVATE.json',wire(training))
        return True
    def retain_admin(self,b):
        t=self._reservation
        need(not hasattr(self,'adm16') and t.claim==self._claim)
        x=json.loads(b)
        need(set(x)=={'claim','unit','bindings','files'} and x['files']=={})
        need(x['unit']=='main_'+str(t.seed) and x['claim']==t.claim)
        self.adm16=self._member('ADMIN_PRIVATE.json',b)
        return True
    def local_profile_receipt(self,s,evaluation):
        need(self._reservation.seed==s and not hasattr(self,'profile16'))
        if evaluation is None:
            need(not hasattr(self,'tr16'))
            self.profile16=None
        else:
            need(len(evaluation)==36)
            pin=self._member('EVAL_PROFILE_PRIVATE.json',wire(evaluation))
            self.profile16=(self.tr16,pin)
        return self.profile16
    def stage_private_once(self,s,part,profile,frames,arms,b7):
        t=self._reservation
        need(s==part[0]==t.seed and profile==self.profile16 and self.adm16 and self.description_pin)
        need(self.draw16[0]==t.roster and self.proof['prelog']==t.digest)
        data=reduced.pack(self.core16.native,self._source[2].ids,self.draw16,t.digest,
                          part,profile,frames,arms,b7)
        self.reduction16=self._member('REDUCED.bin',data)
        return True
    def check_three_exits_before_pool(self,seeds,r,idx):
        need(seeds==SEEDS and not hasattr(self,'cert16') and self.draw16[0]==roster_pin(r))
        certs={}
        for s in seeds:
            c=self.original.verified_stage_exit(s,r)
            need(c.seed==s and c.verified is True and c.rc==0)
            private(c.root)
            need({'NATIVE_PRIVATE.json','ADMIN_PRIVATE.json','REDUCED.bin'}<=set(c.files))
            certs[s]=c
        need(len({c.reservation for c in certs.values()})==len({c.root for c in certs.values()})==3)
        self.cert16=certs
        return True
    def take_private_once(self,r,idx):
        need(not hasattr(self,'taken16') and self.draw16[0]==roster_pin(r))
        self.taken16=True
        for s,c in self.cert16.items():
            p=c.root/'REDUCED.bin'
            checked(p,c.files[p.name])
            data=p.read_bytes()
            need(sha256(data).hexdigest()==c.files[p.name])
            z=reduced.restore(self.core16.native,r.ids,self.draw16,c,data)
            del data
            need(all((n in c.files)==(z[1] is not None)
                 for n in ('TRAIN_PROFILE_PRIVATE.json','EVAL_PROFILE_PRIVATE.json')))
            if z[0][1].gate['pass']:
                self.eps16=max(getattr(self,'eps16',0.),z[0][1].duals[2])
            yield z
    def check_profile_receipt(self,s,profile):
        f=self.cert16[s].files
        return profile==(f['TRAIN_PROFILE_PRIVATE.json'],f['EVAL_PROFILE_PRIVATE.json'])
    def _save(self,name,x):
        return write(self.original.verified_private_aggregate_root(),name,wire(x),
                     self.original.bind_aggregate_member)
    def record_thresholds_once(self,r,threshold,gates,mu):
        ok,delta,ref,mm=threshold
        need(self.draw16[0]==roster_pin(r) and tuple(s for s in SEEDS if gates[s]['pass'])==ok)
        need(ref==(20261007 if not ok or 20261007 in ok else min(ok)) and mu*.01==mm)
        need((delta is not None)==(len(ok)>=2))
        self.threshold16=threshold
        self._save('THRESHOLD_PRIVATE.json',(self.draw16,threshold,mu,gates))
        need(self.original.bind_threshold(r,threshold,gates,mu) is True)
        return True
    def retain_core_once(self,rows,gates,frozen):
        ok,delta,_,_=self.threshold16
        need(set(gates)==set(SEEDS) and set(frozen)==set(ok))
        groups=[(s,) for s in ok]+([ok] if len(ok)>1 else [])
        keys=('B','W3','B_minus_W3','W4','N6_S0','W2','W1','S_S0')
        by={(r[3],r[4]):r for r in rows}
        need(len(rows)==len(by)==8*len(groups))
        ordered=[]
        for g in groups:
            for k in keys:
                r=by[g,k]
                need(r[:3]==('WF','F0-36','mm') and len(r)==10)
                need(all(math.isfinite(x) for x in r[5:8]) and r[6]<=r[7])
                need(r[-1]==(delta if len(g)>1 else None))
                ordered.append(r)
            for a,b,c,sign in [('W4','W2','W1',1),('B','W4','N6_S0',1),
                               ('B','W1','S_S0',1),('B','W3','B_minus_W3',-1)]:
                # Only reconcile points. Paired intervals come from the same draws upstream.
                need(abs(by[g,a][5]+sign*by[g,b][5]-by[g,c][5])<=self.eps16)
        self.core_receipt16=self._save('CORE_PRIVATE.json',(ordered,gates,frozen))
        self.core_ids16=(rows,gates,frozen)
        return True
    def accept_aggregates_once(self,rows,gates,frozen,pairs,ratios,direction,comparisons,conditional,archive,split20):
        need(all(a is b for a,b in zip(self.core_ids16,(rows,gates,frozen))))
        passed=tuple(str(s) for s in SEEDS if gates[s]['pass'])
        need(tuple(split20)==passed)
        for cell in split20.values():
            if cell is None:continue
            need(type(cell)==dict and set(cell)=={'h_S','h_N','p','q'})
            need(all(type(x)==float and math.isfinite(x) and x>=0 for x in cell.values()))
        # No worker, per-scenario vector, fitted model or raw profile is returned.
        from . import tables21
        side=tables21.wf(rows,gates,split20)
        self._save('SUPPLEMENT_PRIVATE.json',dict(core=self.core_receipt16,pairs=pairs,
            ratios=ratios,direction=direction,arms=comparisons,conditional=conditional,archive=archive,gain20_mm=split20,gain21_tables=side))
        return True

def execute(authority,m,job):
    need(isinstance(authority,Output) and not hasattr(authority,'core16'))
    authority.core16=m.core
    return enter(authority,m,job)
