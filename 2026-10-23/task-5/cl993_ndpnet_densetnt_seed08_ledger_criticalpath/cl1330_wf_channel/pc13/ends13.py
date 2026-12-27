"""Offline source for original verified service processes, never imported on relay.
Bootstrap owns module/host/permit authentication and durable attempt locks.
Call with an exclusive process-bound order. No constructors for services,
jobs, descriptors or credentials here. Never put ctx, prior or ACK on the PC.
"""
from hashlib import sha256
import json


def need(ok):
    if not ok:
        raise ValueError('WF transfer hold')


def enter241(bootstrap241,phase,service,spec):
    # The original 241 operator authenticates the offer, retains station in
    # process, and supplies its grant only once after both peers approve GO.
    station=bootstrap241.station(service,spec)
    need(service.publish_public_once(station.public) is True)
    phase.exchange_from_verified_bootstrap(station)  # exits 0 or 2
    raise RuntimeError('241 exit unknown')


def enter142(endpoint142,service,ctx,prior,spec):
    # Inside the issuer's existing authorization and STOP scope. Transfer
    # descriptors belong exclusively to this phase. No second exchange.
    r=endpoint142.channel30.r
    s=r.validate(spec)
    stage=s['stage']
    local=endpoint142.prepare(ctx,stage,pair=s['pair'],files=s['files'],expires_ns=s['expires_ns'])
    need(local.host==142 and r.wire(local.spec)==r.wire(s))
    need(service.publish_public_once(dict(local.public)) is True)
    g=service.verified_transfer_for_this_process()
    need(g.phase==ctx.permit['phase'] and g.inventory==s['inventory_sha256'])
    need(r.pair_sha(s,g.peer_public,local.public)==g.pair_sha256)
    need(g.permit==g.permit_pins['142']!=g.permit_pins['241'] and g.rx is not g.tx)
    if stage=='project':
        need(g.prior_pins is None)
    else:
        need(type(g.forward_exit) is int and g.forward_exit==0 and g.no_stop is True)
        need(g.forward_done_sha256==g.prior_pins['done']==ctx.permit['prior'][stage])
    saved=[]
    def persist(receipt):
        need(not saved and receipt['session']==g.pair_sha256 and receipt['stage']==stage)
        need(receipt['link']==s['link'] and receipt['files']==s['files'])
        need(sum(receipt['wire_bytes'])<=r.bound(s))
        raw=r.wire(receipt)
        need(service.persist_closure_and_readback(stage,raw)==raw)
        saved.append(raw)
        return True
    ack=endpoint142.complete(ctx,prior,local,public241=g.peer_public,
        approved_pair_sha=g.pair_sha256,rx=g.rx,tx=g.tx,
        authenticated_rows=g.authenticated_rows,project_pin=g.project_pin,
        inventory_sha=g.inventory,permit_sha=g.permit,permit_pins=g.permit_pins,
        persist=persist,prior_pins=g.prior_pins)
    raw,=saved
    closure=json.loads(raw)
    need(closure['ack_sha256']==sha256(endpoint142.channel30.rx.encode(ack)).hexdigest())
    # Link the already sealed closure to the ACK, never rewrite the closure.
    need(service.commit_private(stage,ack,closure) is True)
    return ack  # local only, original phase still owes done, true exit and readback
