"""Local review copy. Keep core.before, peer, barrier and child. Replace only the administrative final ack."""
import socket
from cl1306_keyan10.auto.core import interface,runner,transport,observe
from cl1306_keyan10.auto.core.pair import need
from cl1306_keyan10.auto.core.bounds import SEEDS
child=runner.child
def dispatch(authority):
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
            run.register_pair(seed,parent,remote)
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
        close(run,workers,results)

def close(run,workers,results):
    need(set(results)=={('H','U'),('H','O'),('H','Fo'),('Fo','Fu'),('Fu','U'),('O','U')})
    need((results['H','O'] is None)==(results['O','U'] is None))
    expected={(seed,b,k) for seed in (*SEEDS,'mean') for b in ('N6','S') for k in (2,3,5)}
    for bridge,cells in results.items():
        if cells is None:need('O' in bridge);continue
        need(set(cells)==expected and all(x>=0 for x in cells.values()))
    need(run.original_exits_and_eof_bound(SEEDS) is True and run.counters_reconciled() is True)
    need(run.only_approved_restricted_scalars_and_index() is True)
    need(run.commit_restricted_summary_only(results) is True)
    need(run.durable_pending_pc() is True)
