"""241-only in-process bridge between the approved service and close_r2/phase.py.
Never invoke from a shell. No connection creation, key storage, grants or input discovery.
The custodian owns the original admin channel, signed GO, durable one-use lock,
authenticated predecessor tuples, exclusive binary streams and terminal STOP.
"""
import json
from contextlib import contextmanager
import relay30 as r
import split
import receive as rx

def check(ctx, spec, grant, inventory, permit, rows, project):
    a=ctx.permit
    stage=spec['stage']
    prefix=split.PHASES[:split.PHASES.index(stage)]
    verb='send_history' if stage=='project' else 'receive_'+stage
    r.need(grant.phase==a['phase']==verb and a['truth_join'] is False and a['attempt']==1)
    r.need(grant.inventory==inventory==spec['inventory_sha256']==a['inventory_sha256'])
    r.need(grant.permit==r.token(permit) and spec['item13_sha256']==a['item13_sha256'])
    r.need(set(a['prior'])==set(prefix+(stage,)))
    done={k:r.token(a['prior'][k]) for k in prefix+(stage,)}
    split.stage_link(stage,spec['sender'],inventory,rows,{k:done[k] for k in prefix})
    links=[r.token(a['transfer_links'][k]) for k in prefix[2:]]
    r.need(len(set(links+[spec['link']]))==len(links)+1)
    if stage!='project':r.need(spec['link']==a['transfer_links'][stage])
    limit=a['transfer_limit_bytes'][stage]
    r.need(type(limit) is int and limit==spec['limit_bytes'])
    r.need(type(project['windows']) is int and project['windows']>0)
    r.need(spec['files']==(project['windows']+1 if stage=='project' else 2*project['windows']+4))
    r.need(project['comparison_sha256']==a['accepted_comparison'])
    return dict(prior=done,prior_links=links,authenticated_rows=rows,project_pin=project)

def pin241(ctx):
    """Reconstruct locally from the original project commitment, not the sender's offer."""
    from wfledger.history import load_cache_index
    path=ctx.root/'project.done.json'
    obj=ctx.read(dict(path=str(path),sha256=ctx.permit['prior']['project']))
    r.need(obj['phase']=='project' and obj['status']=='PASS' and
           obj['inventory']==ctx.permit['inventory_sha256'] and obj['item13']==ctx.permit['item13_sha256'])
    p=obj['private']
    index=load_cache_index(ctx.root/'cache',p['cache_sha256'])
    return split.project_pin(p,index)

class Station241:
    """Create only within the trusted transfer service on 241, one object per stage.
    Publish public on the original admin connection. The custodian then invokes
    phase.exchange_from_verified_bootstrap(station) in that SAME process.
    """
    def __init__(self,custodian,spec):
        from channel30 import Offer
        self._service=custodian
        self._spec=r.validate(spec)
        self._offer=Offer(241,self._spec)
        self._state='offered'

    @property
    def public(self):
        return json.loads(r.wire(self._offer.public))

    def verified_transfer_for_this_process(self):
        r.need(self._state=='offered')
        self._state='spent'
        # Original service verifies the signed pair and consumes its administrative nonce.
        g=self._service.verified_transfer_for_this_process()
        spec=r.validate(self._spec)
        tag=r.pair_sha(spec,self.public,g.peer_public)
        r.need(tag==r.token(g.pair_sha256) and g.inventory==spec['inventory_sha256'])
        r.need(g.phase==('send_history' if spec['stage']=='project' else 'receive_'+spec['stage']))
        r.need(r.token(g.permit)==g.permit_pins['241']!=r.token(g.permit_pins['142']))
        if spec['stage']=='project':
            r.need(g.prior_pins is None)
        else:
            r.need(set(g.prior_pins)=={'permit','access','done'} and
                   r.token(g.prior_pins['permit']) not in g.permit_pins.values())
        self._grant=g
        self._tag=tag
        self._state='authorized'
        return g

    def prebind(self,ctx,channel,names,check_chain):
        import prior30
        r.need(self._state=='spent' and channel.tag==self._tag and channel.spec==self._spec)
        r.need(self._spec['receiver']==241 and not channel.source)
        return prior30.receive(ctx,self._spec['stage'],self._grant.prior_pins,names,check_chain,channel)

    @contextmanager
    def verified_channel(self,ctx,inventory_sha,permit_sha):
        r.need(self._state=='authorized')
        self._state='spent'
        g=self._grant
        # Dedicated binary handles are owned exclusively by this transfer.
        # Never await a PC decision here. On exceptions the outer service retains STOP.
        try:
            spec=r.validate(self._spec)
            rows=tuple(tuple(row) for row in g.authenticated_rows)
            kw=check(ctx,spec,g,inventory_sha,permit_sha,rows,pin241(ctx))
            r.need(r.pair_sha(spec,self.public,g.peer_public)==self._tag==g.pair_sha256)
            r.need(g.rx is not g.tx)
            from channel30 import verified_channel
            def persist(receipt):
                r.need(receipt['session']==self._tag and receipt['stage']==spec['stage']
                       and receipt['link']==spec['link'] and receipt['files']==spec['files']
                       and 0<receipt['bytes']<=spec['limit_bytes'])
                for name in ('frames','wire_bytes','wire_sha256'):
                    r.need(type(receipt[name]) is list and len(receipt[name])==2)
                r.need(all(type(n) is int and n>0 for n in receipt['frames']+receipt['wire_bytes']))
                r.need(sum(receipt['wire_bytes'])<=r.bound(spec))
                for h in receipt['wire_sha256']:r.token(h)
                # Both originals survive even if the later phase.done cannot be written.
                ack=dict(native.ack)
                a=ctx.save(g.phase+'.ack',ack)
                r.need(a['sha256']==receipt['ack_sha256'] and ctx.read(a)==ack)
                pin=ctx.save(g.phase+'.transport',receipt)
                return ctx.read(pin)==receipt
            with verified_channel(ctx,inventory_sha,permit_sha,local=self._offer,
                    peer_public=g.peer_public,pair_sha256=self._tag,rx=g.rx,tx=g.tx,
                    authenticated_rows=kw['authenticated_rows'],project_pin=kw['project_pin'],
                    permit_pins=g.permit_pins,persist=persist) as native:
                yield native
                r.need(native.state=='closed' and native.receipt['ack_sha256']==r.sha(rx.encode(native.ack)))
        finally:
            try:
                g.tx.close()
            finally:
                g.rx.close()
        self._state='closed'
