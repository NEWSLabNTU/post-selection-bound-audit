"""Restricted issuer mixin and calls. No grants, file discovery, credentials or CLI."""
import json,os
import numpy as np
from .receipts import need,sha,wire,SEEDS
from .adapter import Unopened,identity_pin,roster_pin,order_pin
from .physical import bind

STAGE='968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac'
EXCLUDED='ae4127bfed3b81f47ea854a3d04efeae5c83fdc7f4dcc147f2329000dd9b7d7d'

def projection(stage_bytes,excluded_bytes,source_identity,wf9):
    # Original authenticated metadata only. No source data opening.
    need(sha(stage_bytes)==STAGE and sha(excluded_bytes)==EXCLUDED)
    stage=[json.loads(line) for line in stage_bytes.splitlines()]
    rows=[json.loads(line) for line in excluded_bytes.splitlines()]
    need(len(stage)==len(source_identity)==5867 and len(rows)==9)
    need(set(wf9)=={'receipt','start','end','index','verified'})
    return dict(stage=stage,identity=source_identity,
                expected=tuple((x['superset_index'],x['scenario_id']) for x in rows),**wf9)

class QualificationPorts:
    # Compose with the real issuer, which supplies self.original and confirm_qualification.
    # The original issuer owns atomic prelog and binds the EXACT Unopened via match_seed_context.
    def claim_metadata_only_once(self):
        need(not hasattr(self,'_metadata_taken'))
        self._metadata_taken=True
        return projection(**self.original.original_metadata_once())
    def require_seed_prelog(self,s,obj,b):
        need(s in SEEDS and obj.seed==s and obj.state=='claimed' and not hasattr(self,'_reservation'))
        self._reservation=None
        t=self.original.authenticated_reservation(s,obj)
        need(t.pid==os.getpid() and t.seed==s and t.purpose=='first_read_W3_12b')
        need(t.unopened is obj and t.prior_source_accesses==0 and t.committed is True)
        need(t.roster==roster_pin(obj.r)==b['roster'] and t.identity==identity_pin(obj.r)==b['identity'])
        need(t.order==order_pin(obj.orders)==b['order'] and t.all_prelabel_before_access is True)
        need(set(t.seals)==set(SEEDS))
        for k in SEEDS:
            z=t.seals[k]
            need(z['seed']==k and z['verified'] is True and z['actions']==3150786 and z['outside']==0)
            need(z['roster']==t.roster and z['identity']==t.identity and z['parity']==b['parity'])
            need(z['index']==obj.site.z[k].order['index'] and z['F_index']==obj.site.z[k].f['header']['ledger/INDEX.json'])
        need(t.order==t.seals[s]['order'] and sha(t.raw)==t.digest and len(set(t.digest))>1)
        self._reservation=t
        return t.digest
    def check_original_eligibility_order(self,s,rows,b):
        t=self._reservation
        need(t.seed==s and t.identity==b['identity'] and len(rows)==5867)
        need(sha(wire([x['scenario_id'] for x in rows]))==b['universe'])
        return self.original.match_prenative_projection(t,rows)
    def claim_native_truth_once(self,s,obj,rows):
        t=self._reservation
        need(t.unopened is obj and obj.state=='opening' and s==t.seed and os.getpid()==t.pid)
        need(not hasattr(self,'_scan_taken'))
        self._scan_taken=True
        ds,cursor=self.original.claim_bound_scan_once(t,rows)
        def stream():
            for i,row in enumerate(rows):
                need(row['superset_index']==i)
                sid,ego=row['scenario_id'],row['sdc_id']
                # The authenticated cursor verifies the original byte digest, scene and SDC
                # before projecting the requested field. Never call scene_once for exceptions.
                base=dict(superset_index=i,sid=sid,sdc_id=ego)
                if row['cached']:
                    yield dict(base,scene=cursor.scene_once(i,sid,ego))
                else:
                    bits=np.asarray(cursor.sdc_validity_once(i,sid,ego,21,51))
                    need(bits.shape in ((30,),(30,1)) and bits.dtype.kind in 'biuf')
                    yield dict(base,valid_21_50=bits.copy())
            need(cursor.finish_exact(5867,5858,9) is True)
        return ds,stream()

def prelabel(m,auth,modules,receipts,F_bytes,files_bytes):
    return m.site.nonlabel(m,auth,modules,receipts,F_bytes,files_bytes)

def one(m,auth,modules,receipts,F_bytes,files_bytes,s,r,orders,model,idx,cuts,tolerance):
    site=bind(auth,m,modules,receipts,F_bytes,files_bytes)
    obj=Unopened(site,s,r,orders,model,cuts)
    m.parent.run_seed(m,auth,s,r,obj,orders,model,idx,cuts,tolerance)
    need(obj.state=='exhausted' and obj.proof['seed']==s)
    return obj.proof

def qualified_roster(r,proofs,verified_exits):
    # Private pooling only. Caller authenticates all three proofs and real exits.
    from types import SimpleNamespace
    need(r.eligibility is None and set(proofs)==set(verified_exits)==set(SEEDS))
    need(len({v['prelog'] for v in proofs.values()})==3)
    need(len({v['validity'] for v in proofs.values()})==1)
    for s in SEEDS:
        p=proofs[s]
        need(p['seed']==s and tuple(p['counts'])==(5867,9,5858) and verified_exits[s] is True)
        need(p['roster']==roster_pin(r) and p['identity']==identity_pin(r))
    return SimpleNamespace(**dict(vars(r),eligibility=(r.ids,9)))
