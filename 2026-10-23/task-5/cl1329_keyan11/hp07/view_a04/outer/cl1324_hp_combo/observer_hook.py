"""Operator-side observer slot for CL1324. No new collection or registry authority.
Inject the pinned original observer, pc_link, witness module and coordinator callback.
Only the origin wrapper is adapted from observer.py aff40de5...c4dc.
"""
import os
import socket
from types import SimpleNamespace


def bind(observer, pc, witness_module, capture):
    """capture(run, p, a, combo_holder, pending_sha, rows) must return True."""
    need = observer.need
    MANIFEST = observer.MANIFEST
    need(callable(capture) and callable(witness_module.witness))
    spent = False

    def origin(activation,o,adapter,initial,verified,archive,exchange):
        """Use the pinned CL1311 caller. The external original operator owns
        authentication, private isolation through exit and the original read-only scope.
        Do not supply a network payload or untrusted site as the verified object.
        """
        nonlocal spent
        need(not spent)
        spent = True
        saved = []
        need(o.MANIFEST==initial.manifest==MANIFEST)
        adapter.source(o,verified)
        need(verified.executor==initial.original_holder)
        need(verified.state=='ACTIVE_ONCE' and verified.target=='241')
        for k in ('original_domain','bytes_decision','lifetime_decision'):
            o.digest(verified.evidence[k])
        need(verified.evidence['bytes_decision']==o.BYTES_DECISION)
        need(verified.evidence['lifetime_decision']==o.LIFETIME_DECISION)
        op=os.getpid()
        used=[]
        def linked(p,a):
            need(not used and p==initial.pc_prelog)
            used.append(a)
            return exchange(p,a)
        def observe():
            a,=used
            need(os.getpid()==op and os.geteuid()==os.getuid()==verified.uid)
            need(socket.gethostname()==verified.host)
            need(o.Path('/proc/sys/kernel/random/boot_id').read_text().strip()==verified.boot)
            need(not saved)
            outer_bytes, inner = observer.collect(o)
            obs = observer.observation(o, verified, a, outer_bytes, inner)
            saved.append((obs, inner['H.events']))
            # The provenances below are limited to the authenticated operator's
            # original private administrative files. No independent PC signature.
            start,bound=obs.events['start'],obs.events['bound']
            o.digest(bound[3][3])
            need(start[0]==bound[0]==o.RUN and start[2]==bound[1]==a)
            need(initial.activation<start[4]<=bound[2]<=obs.first_open)
            need(obs.cpu[2]==o.TREE and len(obs.cpu[1])==3)
            for proc in obs.cpu[1]:
                need(proc['private_domain']==str(o.BASE/o.RUN))
                need(proc['loaded_tree']==o.TREE and proc['grant']==o.GRANT)
                need(all(proc[k]==getattr(verified,k) for k in ('host','uid','boot')))
            obs.original=start[3]==op
            obs.original_domain=obs.original and bound[3][0]==obs.result['pid']
            obs.authenticated=verified.authenticated is True and obs.original_domain
            return obs
        origin_result, outer = activation.origin_once(o,adapter,initial,verified,archive,linked,observe)
        need(os.getpid() == op and len(saved) == len(used) == 1)
        obs, raw = saved.pop()
        rows = witness_module.witness(o, pc, initial, used[0], obs, raw, origin_result, outer)
        del obs, raw
        need(capture(initial.run, initial.pc_prelog, used[0], initial.combo_holder,
                     origin_result.pending_sha, rows) is True)
        return origin_result, outer

    return SimpleNamespace(origin=origin)
