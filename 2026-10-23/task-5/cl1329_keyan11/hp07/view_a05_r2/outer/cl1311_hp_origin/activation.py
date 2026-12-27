"""HP07-a05 caller source only. No CLI, service, default authority or registration.
The operators pin modules before import (see HANDOFF.md). This is not a guest
module. Each function runs on its named side. Any error or communication loss
locks the original number externally, even if the caller never got a reply.
"""
from hashlib import sha256
from types import SimpleNamespace


def need(v):
    if not v:
        raise ValueError('HP07 LOCK')


def capacity(o, budget, quota):
    """Use verified effective headrooms in bytes, net of competing commitments.
    Site applies physical/cgroup, actual per-process, GPU and filesystem/personal
    limits first. A missing cap is not evidence of an unlimited allocation.
    The reviewed outer is authoritative for field names and strict inequalities.
    """
    floor = o.budget(budget, quota)
    return dict(memory_min=floor+1, gpu_min=sum(budget['gpu'].values())+1,
                disk_min=2**31,
                memory_spare=quota['memory_headroom']-floor-1,
                gpu_spare=quota['gpu_headroom']-sum(budget['gpu'].values())-1,
                disk_spare=quota['disk_headroom']-2**31,
                process_spare={s:quota['process_headroom'][s]-v
                               for s,v in budget['process_allowance'].items()})


def pc_prefix(pc, plan, counter, committed_bytes):
    """After the coordinator's sole original prelog. No local re-issuance.
    The PC authenticates the complete mapping of counter to committed_bytes.
    Only initial's administrative projection goes to the original operator.
    """
    need(type(committed_bytes) is bytes and committed_bytes)
    need(sha256(committed_bytes).hexdigest() == counter.sha256)
    return pc.initial(plan, counter)


def pc_continue(pc, plan, counter, p, a, continuation):
    """PC verifies its independently authenticated continuation of this P.
    Called by the coordinator at the exchange below, never by the guest.
    """
    linked = pc.link(plan, counter, continuation)
    need((linked.pc_prelog, linked.admission_sha256) == (p, a))
    return continuation


def origin_once(o, adapter, initial, verified, archive, exchange, observe):
    """241 original operator, after accountable release. No alternative route.
    exchange(P,A) returns the PC-authenticated continuation. observe() supplies
    independent administrative evidence in the same domain after actual exit.
    Keep all exceptions, including observe failures, under the same external lock.
    """
    need(initial.admission_sha256 is None)
    adapter.source(o, initial)
    adapter.source(o, verified)
    capacity(o, verified.budget, verified.quota)
    proposed, a = adapter.compose(o, initial, verified, archive)
    o.current(vars_for_current(verified))
    continuation = exchange(initial.pc_prelog, a)
    raw, site = adapter.bind(o, initial, verified, archive, continuation)
    need(raw == proposed and site['admission_sha256'] == a)
    # Only PC link validates the continuation on the desktop. Recheck this
    # same P,A here before the exclusive installation, never mutate initial.
    pre = SimpleNamespace(**{k:getattr(initial,k) for k in (
        'run','grant','manifest','original_holder','combo_holder','pc','plan',
        'plan_sha','activation','pc_prelog','authenticated')})
    pre.admission_sha256 = continuation.admission_sha256
    need(o.stage(archive, raw, site) == (o.MANIFEST, a))
    result = o.invoke(raw, site)
    need(result['status'] == 'PENDING_PC' and result['exit'] == 0)
    obs = observe()
    adapter.source(o, obs)
    need(obs.result == result)
    return adapter.project(o, pre, site, obs)


def vars_for_current(verified):
    return {k:getattr(verified,k) for k in
            ('uid','host','boot','valid_from_ns','valid_until_ns')}


def pc_close(pc, reconciliation, plan, counter, continuation,
             heldout, combination, outer, original_readback):
    """Only separately authenticated projections. No guest paths or private logs.
    Keep the original PC lock on any exception. ACCOUNTED_ONLY permits no reuse.
    """
    return pc.reconcile(reconciliation.disposition, plan, counter, continuation,
                        heldout, combination, outer, original_readback)
