"""Uninstalled review library. Custodian launcher, one-time projection and restricted reducer
are explicitly unresolved host dependencies. No switch for real access and no command entry.
"""
import hashlib,socket
from . import interface,reducer
from . import fields,policy,observe,transport
from .pair import need
from .bounds import SEEDS
def scoped(site,m):
    from pathlib import Path
    import numpy as np
    from .scope29 import ScopedRidge,LIB
    path=Path(np.__file__).resolve().parent.parent/'numpy.libs'/LIB
    return ScopedRidge(site.parent_pid,site.child_pid,m.ACT.ridge,path)

def child(guard,seed,sock):
    # Only an independently authenticated, fresh, unprivileged process can enter here.
    # No device context until the last preflight has passed and the reservation is confirmed.
    with guard.take_one_projection(seed) as pack:
        ws,a,m=pack.windows,pack.coefficients,pack.modules
        rows=[(w.key,w.rec,w.day) for w in ws]
        need(rows==pack.authorised_roster and set(a)==set(fields.DECISION))
        need(pack.f0_columns==pack.bound_f0_columns and len(pack.f0_columns)==36)
        need(all(w.L==max(0,w.meta['N_w']-14) and w.speed==pack.anchor_speed[w.key] for w in ws))
        need(pack.validate_bytes_and_model_pins() is True)
        ridge=scoped(guard.site,m)
        plans=policy.preflight(m,seed,ws,a,ridge,guard.site.private_first)
        historical=[hashlib.sha256(transport.encode(v[3])).hexdigest() for v in plans]
        # Dedicated, independent control channel. No model results on this channel.
        guard.report_cpu_match_and_block(seed,rows,historical)
        need(guard.verify_barrier_and_device_lease(seed,pack.grant) is True)
        sink=observe.Stream(pack.private_reducer)
        with guard.checked_model(seed) as ad:
            need(guard.attest_runtime(seed,ad) is True)
            need(type(sink.r) is reducer.Reducer)
            extra=policy.execute(m,ad,seed,ws,a,plans,sink,ridge)
            expected=[3139908,policy.EXPECTED[seed][0],3139908,extra]
            need(sink.count==expected and ad.items==2*sum(expected[:2])+extra)
            sink.r.finish(expected)
            need(guard.verify_frozen_runtime(seed,ad) is True)
        terminal=transport.send(sock,seed,rows,pack.grant,sink.paths)
        # Provider checks stream digest independently against the receiving side.
        guard.seal_child_summary(seed,terminal,expected,pack.private_reducer)
def execute(authority):
    # Authority belongs to the separately bound, authenticated supervisor, never a CLI object.
    # On errors the context quarantines partial attempts and all workers. No restart or merge.
    with authority.consumed_scope('AutoBot-unlabelled-pair-full-menu') as run:
        roster=list(run.primary_roster())
        second=list(run.independent_roster())
        need(len(roster)==len({w for w,r,d in roster})==4817 and roster==second)
        need(len({r for w,r,d in roster})==len({d for w,r,d in roster})==243)
        interface.before(run,roster,second)
        workers={}; paths={}
        for seed in SEEDS:
            parent,remote=socket.socketpair()
            parent.settimeout(run.approved_timeout)
            with remote:
                # supervisor duplicates precisely this socket into one isolated child
                # and verifies process identity; it never unpickles child bytes.
                proc=run.start_cpu_only(child,seed,remote,interface.project)
            interface.peer(run,proc,seed)
            workers[seed]=proc,parent
        for seed in SEEDS:
            proc,_=workers[seed]
            check=proc.preflight_result()
            need(check.ordered_keys==roster and check.seed==seed)
            need(check.pins==run.approved_input_pins(seed))
            need(check.h_trajectory_digests==[run.h_checks(seed)[w] for w,r,d in second])
        interface.barrier(run,workers)
        need(run.confirm_all_three_historical_checks() is True)
        need(run.confirm_mtr06_released_and_lease_241_gpu0() is True)
        for seed in SEEDS:
            proc,parent=workers[seed]
            interface.peer(run,proc,seed)
            proc.authorize_device_once()
            with parent:
                v,digest=transport.receive(parent,seed,second,run.grant,run.h_checks(seed))
            need(proc.reconcile_terminal(digest,expected_exit=0) is True)
            need(not paths.keys() & v.keys())
            paths.update(v)
        results=observe.aggregate(paths,roster,second)
        need(len(results['H','U'])==24)
        interface.close(run,workers,results)
