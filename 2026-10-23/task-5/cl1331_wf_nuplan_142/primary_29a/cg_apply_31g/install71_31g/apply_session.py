"""WF 31G application, installed separately from the original projection code. A reviewed, isolated bootstrap must import this
under its fixed module name and terminate the entire process after one call.
No launcher, fallback verifier, signer, private store or executable fixture here.
"""
import os, re, resource, sys
from types import MappingProxyType
import phase
import json, hashlib

# Single fresh child. The service retains the independent durable consumption lock.
_spent=False
_live=None
def _unique(pairs):
    need(len(dict(pairs))==len(pairs))
    return dict(pairs)

need=phase.need
SEEDS=(20261006,20261007,20261008)
def hex64(v):
    need(type(v) is str and re.fullmatch('[0-9a-f]{64}',v))
    return v

def consume(authority,ctx,ih,ph):
    global _live,_spent
    need(not _spent and _live is None and not phase.STARTED)
    _spent=True
    # Bootstrap verifies the signature, immutable environment, pinned module origins,
    # exact item 13 and the current owner grant before calling this reviewed process.
    # External atomic service validates the same tuple and denies reuse after any exit.
    a=ctx.permit
    need(type(a['attempt']) is int and a['attempt']==1 and set(a['prior'])==set(phase.ORDER))
    need(set(a['fits'])==set(map(str,SEEDS)) and a['order']==list(SEEDS))
    need(a['purpose']=='apply-without-labels' and type(a['grant_id']) is str and a['grant_id'])
    need(type(a['owner']) is str and type(a['signed_at']) is str)
    need(a['output_policy']=='stage-private-only')
    need(phase.complete([a['fits'],a['batch'],a['speed_source'],a['output_binding']]))
    pins=dict(scope=a['scope'],grant_id=a['grant_id'],phase='apply',attempt=1,
              owner=a['owner'],signed_at=a['signed_at'],host=ctx.config['host'],
              inventory=hex64(ih),permit=hex64(ph),item13=hex64(a['item13_sha256']),
              prior=tuple(hex64(a['prior'][k]) for k in phase.ORDER))
    # A live trusted transport is mandatory. Never accept this receipt from argv or disk.
    token=authority.verify_and_consume(**pins)
    need(token.consumed_for==pins)
    receipt=hex64(token.durable_receipt_sha256)
    _live=(authority,ctx,receipt,ih,ph)
    return receipt

def checked_fits(ctx,authority,token):
    global _live
    cap,_live=_live,None
    need(cap is not None and cap[0] is authority and cap[1] is ctx and cap[2]==token and phase.STARTED)
    need(ctx.output(ctx.root/'apply.access.json')==
         dict(inventory=cap[3],permit=cap[4],phase='apply',grant=token))
    # External service checks independent A witness or B durable acknowledgement,
    # O4 reconciliation, receipt validity and the locked first success for each system.
    fits={}
    used=set()
    for seed in SEEDS:
        pin=ctx.permit['fits'][str(seed)]
        launch=pin['launch_id']
        need(type(launch) is str and launch and launch not in used)
        need(launch==f'wf{seed}_a01' and set(pin['public'])==set(pin['blob'])=={'sha256'})
        used.add(launch)
        query=dict(grant_receipt=token,system=seed,launch_id=launch,
                   receipt=hex64(pin['public']['sha256']),handoff=hex64(pin['blob']['sha256']),
                   binding=hex64(pin['binding']),manifest=hex64(pin['manifest']),
                   confirmation=hex64(pin['archive_proof']))
        witness=authority.verified_first_success(**query)
        need(witness.locked_and_archived_for==query)
        raw=witness.public_bytes
        need(type(raw) is bytes and hashlib.sha256(raw).hexdigest()==query['receipt'])
        obj=json.loads(raw,object_pairs_hook=_unique)
        need(type(obj) is dict and callable(witness.take_handoff_once))
        need(obj['schema']=='cl449-blindfit-receipt-v1' and obj['entry_version']=='cl1025-wf-blindfit-1.0')
        need(obj['system']==seed and type(obj['system']) is int and obj['launch_id']==launch)
        need(obj['status']=='SUCCESS' and all(type(obj[k]) is int and obj[k]==0
             for k in ('exit_status','nonfinite_flag')))
        need(obj['binding_sha256']==query['binding'] and obj['code_manifest_sha256']==query['manifest']
             and obj['handoff_sha256']==query['handoff'])
        fits[seed]=(MappingProxyType(obj),MappingProxyType(query),witness.take_handoff_once)
    return fits

def inputs(ctx,projection):
    from census import key
    from wfledger.history import load_cache_index,load_window
    from speed import Metadata
    import numpy as np
    cache=ctx.root/'cache'
    index=load_cache_index(cache,projection['cache_sha256'])
    meta=ctx.read(ctx.permit['batch'])
    roster=ctx.read(ctx.config['roster'])['recordings']
    byid={r['recording_id']:r for r in roster}
    need(len(byid)==len(roster)==ctx.config['recordings'])
    need(meta['schema']=='wf-apply-metadata-proposal-2' and meta['cache']==projection['cache_sha256']
         and meta['keys']==projection['common']['sha256'] and meta['roster']==ctx.config['roster']['sha256']
         and hex64(ctx.permit['speed_source'])==ctx.config['sources']['speed.py'])
    # Verify grouping metadata here. The approved history pass supplies native v0.
    # SPEED_WINDOWS is only the control sample. It never supplies the speed column.
    names=('key','recording','day','city','vehicle','date','excess')
    cols={k:[] for k in names}
    need(len(meta['rows'])==len(index['windows'])==projection['windows'])
    for row,r in zip(index['windows'],meta['rows']):
        k=row['key']
        rec=k['recording_id']
        group=byid[rec]
        need(set(r)==set(names) and r['key']==key(rec,k['anchor_us'],k['center_id']))
        need(r['recording']==rec and r['day']==row['vehicle_day']==group['vehicle_day']
             and r['city']==group['city'] and all(type(r[f]) is str and r[f] for f in names[:6]))
        # Only from the independently verified roster projection authorized for this purpose.
        # No inference from the recording id and no vehicle/day parsing heuristic.
        need(all(type(group[f]) is str and bool(group[f].strip()) and group[f]==r[f]
                 for f in ('vehicle','date')))
        need(type(r['excess']) is int and r['excess']==len(row['candidate_ids']))
        for f in names:cols[f].append(r[f])
    batch=Metadata(*(tuple(cols[k]) for k in names[:6]),
                np.array(cols['excess'],dtype=np.int64))
    batch.excess.setflags(write=False)
    class Windows:
        def __len__(self):return len(index['windows'])
        def __iter__(self):
            for one in index['windows']:yield load_window(cache,one)
    return batch,Windows()

class _Handoff:
    """A private, single invocation object, never a serialized or caller-supplied flag."""
    def __init__(self,ctx,ledgers,fits,batch,windows):
        need(tuple(ledgers)==tuple(fits)==SEEDS)
        self.ctx,self.ledgers,self.fits=ctx,MappingProxyType(ledgers),fits
        self.batch,self.windows=batch,windows
        self.v0=None
        self.i=0
    def take(self,seed):
        need(self.i<len(SEEDS) and seed==SEEDS[self.i])
        self.i+=1
        receipt,query,take_once=self.fits.pop(seed)
        need(type(seed) is int and seed==query['system']==receipt['system'])
        # Only the trusted source can consume this one-use, grant-bound capability.
        blob=take_once(**query)
        need(type(blob) is bytes and hashlib.sha256(blob).hexdigest()==query['handoff']==receipt['handoff_sha256'])
        # Unchanged bridge passes this very object to handoff.load for recheck and decoding.
        return self.batch,self.windows,self.ledgers[seed],blob,receipt

def application(ctx,prior,authority,token):
    from bridge import apply_private
    from pairs241 import Pairs
    checked=phase.reopen(ctx,prior)
    fits=checked_fits(ctx,authority,token)
    batch,windows=inputs(ctx,prior['project'])
    h=_Handoff(ctx,checked,fits,batch,windows)
    take_cg_once=authority.take_cg_once
    sink=authority.open_private_staging(token,ctx.permit['output_binding'])
    # Use the custodian's live Pairs instance, including its original persistent callbacks.
    need(type(sink) is Pairs and sink.binding==ctx.permit['output_binding']
         and callable(sink.write_one) and callable(sink.seal))
    pins=[]
    for seed in SEEDS:
        # The independent custodian releases only this member under the live apply grant.
        cg_blob,cg_closed=take_cg_once(grant_receipt=token,system=seed,issue=f'P09_CG_31G01_{seed}')
        try:
            private,displacement=apply_private(seed,handoff_ctx=h,
                                               cg_blob=cg_blob,cg_closed=cg_closed)
        finally:
            del cg_blob,cg_closed
        pair=(seed,checked[seed].sha256)
        ack=sink.stage_pair(pair,private,displacement)
        need(ack.identity==pair)
        pins.append((seed,pair[1],hex64(ack.private_digest)))
        del private,displacement
    need(not h.fits and h.i==len(SEEDS))
    receipt=sink.finish_staging(tuple(pins))
    need(receipt.covered==tuple(pins))
    # A staged group is quarantined until the owner reconciles completion. No publication.
    return dict(staged=hex64(receipt.digest),grant=token)

def once_from_verified_bootstrap(authority):
    """Only entry for the separate, CPU-only, approved application process.
    Authority is a trusted dependency of the frozen host, never chosen by a caller.
    Service must retain refusals, partial attempts and crashes outside this process.
    """
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    need(not phase.STARTED and sys.modules.get('phase') is phase)
    try:
        grant=authority.verified_grant_for_this_process()
        # The verified parent imports this file as apply_session, with phase from INSTALL71.
        # phase._run will prepend its original code path again before application().
        here=phase.ROOT/'apply_cg_31g'
        need(sys.modules.get('apply_session') is sys.modules[__name__] and
             phase.P(__file__).resolve(strict=True)==here/'apply_session.py')
        saved=sys.path[:]
        try:
            sys.path[:0]=[str(here),str(phase.HERE)]
            import actions,bridge,pairs241
            for module in (actions,bridge,pairs241):
                need(phase.P(module.__file__).resolve(strict=True)==here/(module.__name__+'.py'))
        finally:
            sys.path[:]=saved
        phase._run('apply',hex64(grant.inventory),hex64(grant.permit),authority)
    except BaseException:
        if phase.STARTED:
            try:phase.new(phase.ROOT/'apply.stop.json',dict(status='STOP',phase='apply'))
            except BaseException:pass
        raise SystemExit(2) from None
    raise SystemExit(0)
