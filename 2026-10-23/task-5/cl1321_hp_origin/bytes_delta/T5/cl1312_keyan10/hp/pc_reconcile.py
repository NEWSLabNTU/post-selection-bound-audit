"""PC-side administrative check. Prelog and original two endpoints remain external.
Never load the private file-level journal or result trajectories. No release authority."""
import hashlib,csv,json,io,re
SEEDS=(20261006,20261007,20261008)
def need(ok):
    if not ok:raise ValueError('HP07 LOCK')
def digest(x):
    need(type(x) is str and re.fullmatch('[0-9a-f]{64}',x) and int(x,16)>0)
    return x
def disposition(pre,heldout,combination,outer,original_readback):
    result={'run':'HP07-a01','retry':False,'state':'LOCK','technical_independence':False}
    try:
        need(all(x.authenticated and x.run==result['run'] and x.grant==pre.grant for x in
                (pre,heldout,combination,outer,original_readback)))
        need(pre.grant=='694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6')
        need(pre.activation<heldout.start<=heldout.cpu_complete<=heldout.gpu_start<=outer.stop)
        need(pre.manifest==heldout.manifest=='97a83f363c1da437aaebd9d3bb24176d0ff6218cc9963ea983d5a3d3c0503449')
        need(pre.original_holder==heldout.executor and pre.combo_holder==combination.executor)
        need(heldout.executor!=combination.executor and pre.pc not in (heldout.executor,combination.executor))
        # Authenticated outer envelope carries invoke() fields unchanged plus the decoded .bound event.
        need(outer.status=='PENDING_PC' and type(outer.exit) is int and outer.exit==0)
        need(outer.signal is None and outer.original is True)
        run,admission,stamp,identity=outer.bound
        host,local,birth,mount=identity
        need(run==outer.run and digest(admission)==digest(pre.admission_sha256))
        digest(mount)
        need(all(type(n) is int and n>0 for n in (stamp,birth,host,local,outer.pid,outer.wrapper,heldout.pid)))
        need(host==outer.pid and local==heldout.pid and host!=outer.wrapper)
        need(tuple(heldout.cpu_pass)==tuple(heldout.weights)==SEEDS and len(heldout.exits)==3)
        need(all(x==0 for x in heldout.exits) and heldout.denials==0 and heldout.eof_count==3)
        # The latter two fields are hashes of pending.pc, never the closed.json digest.
        proof=digest(outer.proof)
        need(proof==digest(heldout.pending_sha)==digest(original_readback.pending_sha))
        need(getattr(outer,'pending_sha',proof)==proof and original_readback.durable is True)
        need(heldout.original_domain and heldout.first_open>=pre.activation and not heldout.reopened)
        rows=list(csv.DictReader(io.StringIO(pre.plan.decode('utf-8-sig')),delimiter='\t'))
        need(len(rows)==len(heldout.tickets)==18 and len(combination.tickets)==3)
        need(hashlib.sha256(pre.plan).hexdigest()==pre.plan_sha)
        for r in rows:
            k=r['item'];u=heldout.tickets[k]
            need(u.phase==r['phase'] and u.bindings==r['historical_bindings'])
            need(u.attempts==1 and u.verified==u.closed==int(r['members']) and not u.conflict)
            if k.startswith('combo_'):need(combination.tickets[k]==u)
        need(heldout.cpu_receipts_bound and heldout.process_checked and heldout.lease_verified)
        result.update(state='ACCOUNTED_ONLY',pending=proof)
    except (AttributeError,TypeError,KeyError,IndexError,UnicodeError,ValueError):pass
    return result
