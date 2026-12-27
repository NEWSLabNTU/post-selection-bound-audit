"""Future in-memory input adapter only. No opener, transfer, grant, fitting or scoring.
An independently authorized parent owns all channels and supplies its already-verified
common support, route certificates and once-only streams. Never use this as authorization.
"""
from types import SimpleNamespace as NS
import hashlib,json,math,re
SEEDS=(20261006,20261007,20261008)
ORIGINS='06b3b5b5e3de1c7fc2fb28edf914a4096256e84b7cb15161b72461dc837bd70e'
THREE='2c4fe68a642d48f90eb33d36923db20a8570bb67cb66a217a8c5d50102da8d38'
MAIN='a3123cd93e29325d359463056e2b00786f299ff9b43b2b85b518245886dfb609'
W,N=5858,3150786
PINS={'HEADER.json','RUN_IDENTITY.json','LEDGER.jsonl','READBACK.json'}
def need(b):
    if not b:raise ValueError('MTR source binding')
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(x):return isinstance(x,str) and re.fullmatch('[0-9a-f]{64}',x)
def bound(raw,pin):
    need(sha(raw)==pin)
    v=json.loads(raw)
    need(enc(v)==raw)
    return v

def table(seed,index,pair_closed,files,fit_bytes):
    """At the 241 custodian only, on the same already-authorized bytes.
    pair_closed is original CLOSED.json. files is the 'files' field of the candidate.
    No residuals are required. Never expose or send the table from here.
    """
    import numpy as np
    tag='c'+str(seed)[-2:]
    need(seed in SEEDS)
    rec=index[tag]
    z=bound(pair_closed,rec['closed'])
    need(rec['rows']==36854 and z['exit_sha256']==rec['exit_sha'] and sha(enc(files))==z['artifact'])
    need(set(files)=={'fit.private','residuals.private'} and digest(files['residuals.private']))
    fit=bound(fit_bytes,files['fit.private'])
    a,b=map(lambda v:np.asarray(v,dtype=np.float64),(fit['cuts'],fit['values']))
    need(a.shape==(9,) and b.shape==(10,30,2) and np.isfinite(a).all() and np.isfinite(b).all())
    need(np.all(a[1:]>=a[:-1]) and len(fit['support'])==10)
    need(all(type(n) is int and n>=5 for n in fit['support']))
    need(fit['eligibility']['all']==rec['rows'] and sum(fit['support'])<=fit['eligibility']['eligible']<=rec['rows'])
    a.flags.writeable=b.flags.writeable=False
    return a,b

def route(index,terminal,seed,arm,att):
    tag=str(seed)[-2:]
    need(seed in SEEDS and arm in ('F','C'))
    src=index[tag]
    need(att.seed==seed and att.arm==arm and att.root==src[arm])
    need(att.host==('241' if tag=='06' else '139'))
    names=PINS
    if tag=='08':
        need(att.receipt==terminal['closed'])
        proof=terminal['arms']['formal' if arm=='F' else 'certificate']
        need(att.pins==proof['pins'] and proof['exits']==[0,0])
    else:
        # Actual same-domain issuer binds 06 fingerprints to CAUSE and 07 to 07B.
        # The index contains no substitute C original readback for 07.
        need(att.receipt==src['receipt'])
        if tag=='07':
            if arm=='F':need(att.pins==src['F_pins'])
            else:
                need(att.exception=='07B' and att.C_exit==1 and att.C_end=='UNKNOWN')
                names=PINS-{'READBACK.json'}
    need(set(att.pins)==names and all(digest(v) for v in att.pins.values()))

class Once:
    """No seek, replay, lookahead or extra iteration. Independent input is upstream-owned."""
    def __init__(self,source,kind,ids,origin,menus):
        self.source,self.kind,self.ids,self.origin,self.menus=source,kind,ids,origin,menus
        self.spent=False
    def __len__(self):return len(self.ids)
    def __iter__(self):
        need(not self.spent)
        self.spent=True
        return self.rows()
    def rows(self):
        n=actions=replaceable=0
        for item in self.source():
            need(n<len(self.ids) and len(item)==(2 if self.kind=='C' else 5))
            m=item[0]
            need((m.sid,m.superset_index)==(self.ids[n],self.origin[n]))
            need((tuple(m.slots),tuple(m.outs))==self.menus[n])
            actions+=len(m.physical);replaceable+=int(bool(m.outs))
            n+=1
            yield item
        need(n==len(self.ids) and actions==N and replaceable==3247)

def deferred_c(index,terminal,seed,certificates):
    # Called only inside three_r3's separate C failure boundary after F passed.
    ch=certificates[seed]
    route(index,terminal,seed,'C',ch)
    return ch.stream

def inputs(*,index_bytes,terminal_bytes,terminal_sha,authority,roster,draws,history_cuts,
           streams,checks,training,tolerance,certificates=None):
    """Return only the kwargs for three_r3.collect(core=main, **kwargs).
    authority is the future authenticated parent, not a status flag. claim_inputs_once
    verifies its actual science decision, common support, channels and separate rights.
    It must bind the CL1329 modules, 06/07 in-domain fingerprints, 08 accepted capture,
    the prior 07 failures and the issued table digests before any iterator is entered.
    """
    idx=bound(index_bytes,ORIGINS)
    t=bound(terminal_bytes,terminal_sha)
    need(t['start']=='4dbec96c9242c625f652c0002c60dd5d6c5bc5b371f27e04dbaccc48c1f24f27')
    need(t['run']=='MT139-CL1311-08-a01' and t['state']=='ADMIN_CLOSED' and t['release'] is False)
    need(t['prior07']==idx['07']['receipt'] and t['prior07_C_exit']==1 and t['prior07_C_end']=='UNKNOWN')
    need(t['common']=='UNRESOLVED' and t['science07']=='NOT_ACCEPTED' and t['production_only'] is True)
    for name in ('06','07','08'):
        c=t['census'] if name=='08' else idx[name]['census']
        need(c['windows']==W and c['actions']==N and c['replaceable_windows']==3247 and c['hold_N4'] is False)
        need(c['outside_unique_max']==c['S0_replaceable_outside']==0)
    need(all(set(d)==set(SEEDS) for d in (streams,checks,training)))
    need(certificates is None or set(certificates)==set(SEEDS))
    rows=tuple(roster)
    ids=tuple(m.sid for m in rows)
    origin=tuple(m.superset_index for m in rows)
    menus=tuple((tuple(m.slots),tuple(m.outs)) for m in rows)
    need(len(set(ids))==len(ids)==W and tuple(sorted(set(origin)))==origin)
    need(sum(bool(u) for _,u in menus)==3247 and draws.shape==(20000,W))
    need(len(history_cuts)==2 and all(math.isfinite(x) for x in history_cuts) and history_cuts[0]<=history_cuts[1])
    need(len(tolerance)==2 and all(math.isfinite(x) and x>=0 for x in tolerance))
    for seed in SEEDS:
        route(idx,t,seed,'F',streams[seed])
        need(checks[seed].seed==seed and checks[seed].arm=='F' and checks[seed].receipt==streams[seed].receipt)
        need(training[seed].seed==seed and training[seed].closed==idx['c'+str(seed)[-2:]]['closed'])
    need(authority.claim_inputs_once(THREE,MAIN,ORIGINS,terminal_sha,rows,draws,history_cuts,
                                    streams,checks,training,tolerance,certificates) is True)
    views={};cert=None if certificates is None else {}
    for seed in SEEDS:
        v=training[seed].table
        need(len(v)==2 and v[0].shape==(9,) and v[1].shape==(10,30,2))
        views[seed]=NS(seed=seed,model='MTR',cuts=history_cuts,table=v,tolerance=tolerance,
                       stream=Once(lambda s=seed:streams[s].stream,'F',ids,origin,menus),
                       independent=Once(lambda s=seed:checks[s].stream,'independent',ids,origin,menus))
        if cert is not None:
            cert[seed]=NS(seed=seed,ordered=ids,stream=Once(
                lambda s=seed:deferred_c(idx,t,s,certificates),'C',ids,origin,menus))
    return dict(model='MTR',ordered=ids,origin=origin,views=views,draws=draws,certificate=cert)
