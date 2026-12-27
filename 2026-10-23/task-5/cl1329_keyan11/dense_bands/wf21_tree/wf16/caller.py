"""Bound by the restricted original supervisor. Exactly one role per process."""
import os
from .intake import Intake
from .site_calls import QualificationPorts,one,prelabel
from .origin import ScanOrigin
from .adapter import order_pin,identity_pin,roster_pin
from .item7 import SEEDS,need
from .site import pool

class Issuer(Intake,QualificationPorts):
    # Inherit together with the attested operator's existing custody and output methods.
    def bind_after_verified_order(self,s,r,pre,b,orders,stages):
        need(s in SEEDS and pre['actions']==3150786 and pre['outside']==0)
        need(b['seed']==s and b['identity']==identity_pin(r) and b['order']==order_pin(orders))
        need(r.eligibility is None and b['roster']==roster_pin(r))
        return self.original.commit_nonlabel_member(s,dict(b,actions=pre['actions'],
            outside=pre['outside'],verified=True),r,orders,stages)
    def verify_all_prelabel_and_seed(self,s,r,obj,orders,idx,tol):
        need(not hasattr(self,'_source') and obj.state=='new' and obj.seed==s and r.eligibility is None)
        need(obj.r is r and obj.orders is orders and obj.site.auth is self)
        seals=self.original.authenticated_nonlabel_snapshot(s,r,idx,tol)
        need(set(seals)==set(SEEDS))
        for i in SEEDS:
            b=seals[i]
            need(i==b['seed'] and b['verified'] is True and b['actions']==3150786 and b['outside']==0)
            need(b['roster']==roster_pin(r) and b['identity']==identity_pin(r))
            need(obj.site.z[i].order['index']==b['index'])
            need(obj.site.z[i].f['header']['ledger/INDEX.json']==b['F_index'])
        need(seals[s]['order']==order_pin(orders))
        self._source=(s,obj,r,orders,idx)
        self._seals=seals
        return True
    def bind_chain(self,s,sources,view,primary,mirror):
        seed,obj,r,o,d=self._source
        need(seed==s and all(a is b for a,b in zip(sources,(r,obj,o,d))))
        need(not hasattr(self,'_views') and obj.state=='new')
        self._views=(view,primary,mirror)
        return True
    def authenticated_progress(self,scope,ev):
        s,obj,r,o,d=self._source
        state=self.original.authenticated_progress(scope,ev)
        need(state['seed']==s and state['roster_digest']==roster_pin(r))
        need(obj.state=='new' and len(r.universe)==5867 and len(r.traces)==9 and len(r.ids)==5858)
        return dict(state,structural_census=(len(r.universe),len(r.traces),len(r.ids)))
    def reserve_or_join_exact_unit(self,scope,ev):
        need(not hasattr(self,'_txn'))
        self._txn=self.original.reserve_or_join_exact_unit(scope,ev)
        return self._txn
    def confirm_in_memory_sources(self,ev,s,model,orders,primary,draws,mirror,claim):
        k,obj,r,o,d=self._source
        need(k==s and o is orders and d is draws and obj.model==model and obj.state=='new')
        need(primary is self._views[1] and mirror is self._views[2])
        need(not hasattr(self,'_claim'))
        self._claim=claim
        return self.original.verify_claim_context(ev,s,claim,self._txn,obj,self._seals)
    def take_verified_prelabel_once(self,s,obj):
        need(self._source[0]==s and self._source[1] is obj and obj.state=='claimed')
        need(not hasattr(self,'_taken'))
        self._taken=True
        return self._seals[s],self.original.recover_stages_from_seal(s,self._claim)
    def confirm_first_read_context(self,s,obj,b):
        need(self._taken and self._source[1] is obj and self._seals[s] is b)
        return self._source[0]==s and obj.state=='claimed'
    def require_seed_prelog(self,s,obj,b):
        result=super().require_seed_prelog(s,obj,b)
        t=self._reservation
        need(t.transaction==self._txn and t.claim==self._claim and t.seals==self._seals)
        return result

def enter(authority,m,job):
    need(isinstance(authority,Issuer) and isinstance(authority.original,ScanOrigin))
    a=authority.original
    role=a.verify_bound_job_once(job,m)
    try:
        if role=='prelabel':return prelabel(m,authority,*job.inputs)
        if role=='seed':
            a.bind_scan_metadata(*job.scan_metadata)
            one(m,authority,*job.inputs)
            need(a._wf_scan_state=='confirmed')
            return
        need(role=='pool')
        return pool(m,authority,*job.inputs)
    except BaseException as e:
        a.preserve_original_failure(job,type(e).__name__)
        raise
