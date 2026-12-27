
from types import SimpleNamespace
from math import fsum
import numpy as np

def need(ok, why):
    if not ok:
        raise ValueError(why)

def structural(identity, cache_ids, traces, build, matcher):
    """Pure structural membership. Never contains any future-valid bit."""
    ids=tuple(row['sid'] for row in identity)
    cache_ids=tuple(cache_ids)
    need(len(ids)==5867 and len(set(ids))==5867 and all(isinstance(k,str) and k for k in ids),'source ids')
    need(len(cache_ids)==5858 and len(set(cache_ids))==5858,'cache ids')
    need(all(row['source_sdc']==row['sdc_id'] and row['anchor']==20
             and 'valid' not in row for row in identity),'structural projection')
    excluded={(i,sid) for i,sid in enumerate(ids) if identity[i]['native_exception'] is not None}
    need(len(excluded)==9 and set(traces)==excluded,'native exception identities')
    need(all(matcher(identity[i],i,expected_build=build,original_rows=traces) is True
             for i,_ in excluded),'native exception witness')
    sup=tuple(i for i,key in enumerate(ids) if (i,key) not in excluded)
    keep=tuple(ids[i] for i in sup)
    need(set(keep)==set(cache_ids),'exact cache membership')
    lex={key:i for i,key in enumerate(sorted(ids,key=str.encode))}
    store={key:i for i,key in enumerate(cache_ids)}
    return SimpleNamespace(ids=keep,source=sup,lexical=tuple(lex[k] for k in keep),
        store=tuple(store[k] for k in keep), eligibility=None)

def checked_bits(v):
    raw=np.asarray(v)
    if raw.ndim==2 and raw.shape[1]==1:
        raw=raw[:,0]
    need(raw.ndim==1 and len(raw)>=51 and np.isin(raw[21:51],(0,1)).all(),'native validity shape or value')
    return raw[21:51].astype(bool,copy=True)

class Census:
    """One authorized ordered traversal. Nothing here goes into an unlabelled seal."""
    def __init__(self,rows):
        self.rows=tuple(rows)
        need(len(rows)==5867 and sum(x['cached'] for x in rows)==5858,'census membership')
        self.count=0
        self.eligible=0
        self.excluded=0
        self.scored=0
        self.first_ineligible=None
        self.closed=False
    def observe(self,i,sid,bits,has_target):
        need(not self.closed and i==self.count and i<len(self.rows),'census order')
        row=self.rows[i]
        need(sid==row['scenario_id'],'census identity')
        eligible=bool(bits.all())
        need(has_target is (row['cached'] and eligible),'eligible target projection')
        self.count+=1
        if not eligible and self.first_ineligible is None:
            self.first_ineligible=i
        self.eligible+=int(eligible)
        self.excluded+=int(eligible and not row['cached'])
        self.scored+=int(has_target)

    def finish(self, keep_private_receipt):
        need(not self.closed and self.count==len(self.rows),'truncated eligibility census')
        self.closed=True
        passed=(self.first_ineligible is None and self.eligible==5867 and self.excluded==9
                and self.scored==5858 and self.excluded<=self.eligible//100)
        # The index is restricted evidence; never project it to the paper table.
        rec=dict(candidates=self.count,eligible_before_native_exclusion=self.eligible,
                 eligible_native_excluded=self.excluded,scoring_support=self.scored,
                 first_ineligible_index=self.first_ineligible,passed=passed)
        need(keep_private_receipt(rec) is True,'missing restricted eligibility receipt')
        need(passed,'observed eligibility changes locked roster; hold without scoring')
        return rec

def descriptive_s0(a,y,quant,eps):
    """The original S0 action, independently checked; no action or mode re-selection."""
    modes=a.q[0,:6,:,:2]
    target=np.asarray(y,dtype=np.float64)
    need(modes.shape==(6,30,2) and target.shape==(30,2) and np.isfinite(target).all(),'3-second support')
    win=int(a.win[0])
    d=(modes-target)[...,-1,:]
    fde=1000*np.linalg.norm(d,axis=-1)
    refs=tuple(1000*np.hypot(float(v[0]),float(v[1])) for v in d)
    need(np.allclose(fde,refs,atol=eps,rtol=0) and abs(quant.last[0]-refs[win])<=eps,'independent endpoint check')
    return float(quant.minimum[0]),float(fde[win]),float(fde.min())

def descriptive_table(rows,annotated_count):
    """Per-seed S0 descriptive table; scene support and unit match the ordinary S0 mean."""
    n=len(rows)
    z=np.asarray(rows,dtype=np.float64)
    need(z.shape==(n,3) and n>0 and np.isfinite(z).all() and 0<=annotated_count<=n,'descriptive support')
    return dict(n=n, annotated_count=annotated_count,unit='mm',
        **{c:fsum(a)/n for c,a in zip(('minADE6','Top-1 FDE','minFDE6'),z.T)})
