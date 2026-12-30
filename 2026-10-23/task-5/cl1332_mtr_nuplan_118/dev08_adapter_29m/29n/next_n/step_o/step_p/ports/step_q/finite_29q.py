"""Finite additional writes in the 29Q P12 synthetic rehearsal only.

Pure controller-side adapter. The existing allocator authenticates the exact
modules, request, receipt, offers, control and finite together under its lock.
No process, network, reservation, quota grant, live read, signer or file here.
Keep the decision and its basis together. Its quota is ONLY the effective
internal write ceiling. No value here certifies a site-wide entitlement.
"""
import json
from typing import NamedTuple

PURPOSE = 'P12_29Q_SYNTHETIC_NO_TRUTH'
ROLES = ('user', 'group', 'project', 'policy')
FIRST = (64 << 20, 64)


def require(ok, why):
    if not ok:
        raise ValueError(why)


def _pair(row, *, unknown=False):
    require(type(row) is tuple and len(row) == 2 and
            all((unknown and x is None) or (type(x) is int and x >= 0) for x in row), 'quantity')
    return row


class Decision(NamedTuple):
    choice: object                 # Original (supply, group, allocation) or None
    purpose: str
    generation: str
    external: str                  # Never a claim of full external coverage
    status: tuple                  # Exact combined status, including inactive_report
    candidate: tuple               # Observed aggregate or (None,None)
    limits: tuple                  # Independent known bounds or None by dimension
    visible: tuple                 # Original descriptor minima
    outstanding: tuple             # Incremental debits only
    internal: tuple                # Allocator's net ceiling for these NEW offers
    usable: tuple                  # Conservative finite task budget, bytes and inodes
    budgets: tuple                 # Selected partitions only, for the original holders
    binding: tuple                 # Home, placement, unit, outer hash, allocation window


def _budget(finite, packet, control, ready):
    p = finite
    require(type(p) is dict and set(p) == set(
        'purpose generation home placement sampled_ns unit stdout_sha256 remaining limits costs'.split()),
        'finite fields')
    require(p['purpose'] == PURPOSE, 'purpose')
    require(all(p[k] == control[k] for k in ('generation', 'home', 'placement', 'sampled_ns'))
            and type(p['sampled_ns']) is int and type(p['unit']) is int
            and p['unit'] == packet['unit'] and p['stdout_sha256'] == packet['stdout_sha256'],
            'finite binding')
    cap = _pair(p['remaining'])
    limits = p['limits']
    require(type(limits) is dict and set(limits) == set(ROLES), 'limit classes')
    obs = packet['quota_observation']
    require(type(obs['status']) is list and type(obs['account_candidate']) is list, 'observations')
    status = tuple(obs['status'])
    candidate = tuple(obs['account_candidate'])
    gross = list(obs['free'])
    # An active user/group quantity can be withheld by the combined receiver
    # when another class is unresolved. Never erase a known active restriction.
    for i, role in enumerate(ROLES):
        bound = _pair(limits[role], unknown=True)
        for j, value in enumerate(bound):
            if value is not None:
                gross[j] = min(gross[j], value)
            elif i < 3 and status[i] == 'active' and candidate[j] is None:
                require(control.get('quota') is not None, 'masked active limit')
    for j, value in enumerate(candidate):
        if value is not None:
            gross[j] = min(gross[j], value)
    costs = p['costs']
    require(type(costs) is dict and type(ready) is tuple and
            set(costs) == {o.cell for o in ready}, 'cost set')
    for offer in ready:
        row = costs[offer.cell]
        require(type(row) is tuple and len(row) == 3 and row[0] == offer.ref, 'cost reference')
        admin, private = _pair(row[1]), _pair(row[2])
        require(all(a >= first for a, first in zip(admin, FIRST)), 'administrative budget')
        require(tuple(a + b for a, b in zip(admin, private)) ==
                _pair((offer.scratch, offer.inodes)), 'full incremental cost')
    return cap, tuple(gross)


def _project(resource,b,d,control,now_ns,gross,cap):
    # Original resource_o.project scope, expiry and debit checks. No global
    # quota is created. The net task ceiling applies AFTER prior commitments.
    frame,need,number,pin,sha = resource.frame,resource.need,resource.number,resource.pin,resource.sha
    raw=(json.dumps(d,separators=(",",":"),allow_nan=False)+"\n").encode()
    frame(raw)
    s,h,c=d["sample"],d["home"],control
    need(c["raw_sha256"]==sha(raw) and c["placement"]==d["placement"]
         and c["home"]==(d["uid"],h["root"],h["device"],h["inode"])
         and c["same_scope"] is True and pin(c["scope_evidence"]),"scope")
    need(number(c["sampled_ns"],1) and c["sampled_ns"]==s["end_ns"]
         and number(c["expires_ns"],1) and number(now_ns,1)
         and s["end_ns"]<=now_ns<c["expires_ns"],"generation")
    scratch,nodes=gross
    cpus=c["spare_cpu_ids"]
    need(type(cpus) is tuple and all(number(x) for x in cpus) and len(set(cpus))==len(cpus)
         and set(cpus)<=set(d["affinity"]),"cpu ids")
    need(all(number(c[k]) for k in ("available","spare_microcores","spare_tasks"))
         and pin(c["commitment_evidence"]) and type(c["commitments"]) is tuple,"accounting")
    # Already-charged bytes are current amounts on the same basis as available.
    # CPU and tasks are independently NET of older reservations. No second debit.
    pending=[]
    ids=set()
    for tag,total,paid,disk_delta,inode_delta in c["commitments"]:
        need(pin(tag) and tag not in ids and number(total,1)
             and all(number(x) for x in (paid,disk_delta,inode_delta)),"commitment")
        ids.add(tag)
        pending.append((tag,total,paid))
        scratch-=disk_delta
        nodes-=inode_delta
    need(scratch>=0 and nodes>=0,"reserved disk")
    if c.get('quota') is not None:
        # If an original all-applicable document exists, preserve its checks.
        # Intersect two net results, never debit an already net result.
        _,original,_=resource.project(b,d,control,now_ns)
        scratch,nodes=min(scratch,original.scratch),min(nodes,original.inodes)
    scratch,nodes=min(scratch,cap[0]),min(nodes,cap[1])
    micro=min(c["spare_microcores"],s["quota_microcores"],1000000*len(cpus))
    tasks=c["spare_tasks"] if s["pid_headroom"] is None else min(c["spare_tasks"],s["pid_headroom"])
    env=b.Envelope(s["end_ns"],c["expires_ns"],min(c["available"],s["usable_bytes"]),
                   tuple(pending),8<<30,micro,tasks,scratch,nodes,c["same_scope"])
    return s,env,cpus


def _select(desk,frame,control,now_ns,ready,sample,env,cpus):
    # desk_o.choose ledger and selection blocks, using the very same p and U.
    p,U,ND,DT,need=desk.p,desk.U,desk.ND,desk.DT,desk.need
    g=control['generation']
    need(p.pin(g) and type(ready) is tuple and 1<=len(ready)<=2,'ready')
    debits={key:upper for key,upper,_ in env.pending}
    prior=control['booked']
    need(type(prior) is tuple,'ledger')
    cells=set()
    ids=set()
    used=set()
    for cell,key,cpu in prior:
        need(cell in (ND,DT) and debits.get(key)==U.TREE and p.num(cpu)
             and cpu not in cpus and cpu not in used and cell not in cells and key not in ids,'ledger')
        cells.add(cell)
        ids.add(key)
        used.add(cpu)
    for offer in ready:
        need(type(offer) is p.Offer and offer.cell in (ND,DT) and offer.cell not in cells
             and offer.ref not in debits and offer.ref not in ids,'already-booked')
        need((offer.generation,offer.placement)==(g,control['placement']),'generation')
        cells.add(offer.cell)
        ids.add(offer.ref)
    disk=sum(x[3] for x in control['commitments'])
    free=frame['home']['free_bytes']
    # Supply.current_quota denotes the current finite TASK quota only.
    # Keep physical bytes separate for the original worker's space rechecks.
    s=p.Supply(g,control['placement'],sample,env.expires_ns,env.available,env.pending,
               env.spare_microcores,env.spare_tasks,cpus,env.scratch,free-disk,env.inodes,
               control['same_scope'],True,True)
    need(min(s.quota,s.free_bytes)==env.scratch,'disk-accounting')
    # No pinning outside the allocator's CPU set. A caller may offer two
    # alternatives on a sole core, but cannot book both on it.
    available=tuple(o for o in ready if o.cpu in cpus)
    if not available:
        return None
    needs=tuple(p._demand(o,s,now_ns) for o in available)
    options=U.options(sample,env,needs,now_ns)['options']
    for names,blocked,_ in options:
        selected=tuple(o for o in available if o.cell in names)
        if blocked or len({o.cpu for o in selected})!=len(selected):
            continue
        allocation=p.prepare(s,selected,now_ns)
        return s,selected,allocation
    return None


def choose_29q(desk, receiver, *, submitted, stdout, stderr, meta, wrapper_rc,
               expected_number, binding, control, now_ns, ready, finite):
    """One locked decision. Supply an independently verified net task budget,
    per-class gross known limits, total incremental costs and original ledger.
    Do not use a missing or unverified complete ledger. No fallback on errors.
    """
    packet = receiver.receive(desk.resource, submitted, stdout, stderr, meta,
                              wrapper_rc, expected_number)
    outer, inner = packet['stdout_sha256'], packet['projection_sha256']
    require(outer != inner, 'roles')
    require(binding['request_sha256'] == receiver.REQUEST and
            type(binding['number']) is int and binding['number'] == expected_number, 'receipt')
    require(binding['stdout_sha256'] == outer, 'stdout')
    require(binding['projection_sha256'] == inner == control['raw_sha256'], 'projection')
    require(type(binding['unit']) is int and binding['unit'] == packet['unit'], 'unit')
    require(binding['generation'] == control['generation'], 'generation')
    cap, gross = _budget(finite, packet, control, ready)
    d = packet['frame']
    sample, env, cpus = _project(desk.resource, desk.U.b, d, control, now_ns, gross, cap)
    result = _select(desk, d, control, now_ns, ready, sample, env, cpus)
    selected = () if result is None else result[1]
    obs = packet['quota_observation']
    return Decision(result, PURPOSE, control['generation'], 'UNKNOWN', tuple(obs['status']),
                    tuple(obs['account_candidate']), tuple((r, finite['limits'][r]) for r in ROLES),
                    tuple(obs['free']), tuple(sum(x[i] for x in control['commitments']) for i in (3, 4)),
                    cap, (env.scratch, env.inodes),
                    tuple((o.cell, *finite['costs'][o.cell]) for o in selected),
                    (control['home'], control['placement'], packet['unit'], outer, env.expires_ns))


class WriteBudget:
    """For one selected cell in its existing trusted, serialized holder.

    Construct once on its independent allocation echo. Precharge disjoint
    physical growth bounds before any corresponding write, including temporary
    work and retained failures. No credits on removal, no retry on an exception.
    The holder owns persistence, all actual writes and the two real space checks.
    """
    def __init__(self, desk, decision, cell, echo, handoff_ns):
        require(decision.purpose == PURPOSE and decision.choice is not None, 'no selection')
        supply, _ = desk.committed(decision.choice, cell, echo, handoff_ns)
        require(echo['generation'] == supply.generation == decision.generation, 'allocation echo')
        picked = [b for b in decision.budgets if b[:2] == (cell, echo['ref'])]
        require(len(picked) == 1, 'partition')
        self._left = dict(zip(('admin', 'private'), picked[0][2:]))
        self._reserved = self._left.copy()
        self._failed = None
        self._sealed = False

    def _open(self):
        require(self._failed is None and not self._sealed, 'held or closed')

    @property
    def failure(self):
        return self._failed

    def apply(self, part, growth, operation):
        """operation() must raise the original error on incomplete or failed I/O."""
        self._open()
        try:
            left = self._left[part]
            delta = _pair(growth)
            require(all(a <= b for a, b in zip(delta, left)), 'write ceiling')
            self._left[part] = tuple(b - a for a, b in zip(delta, left))
            return operation()
        except BaseException as exc:
            self._failed = exc
            raise

    def finish(self, actual, *, error=None):
        """Reconcile independent final peak deltas, including asynchronous errors.
        Never substitutes for the owner's original return or meter checks.
        """
        self._open()
        self._sealed = True
        try:
            if error is not None:
                raise error
            require(type(actual) is dict and set(actual) == set(self._left), 'final partition')
            for part, allowed in self._reserved.items():
                require(all(a <= b - c for a, b, c in zip(_pair(actual[part]), allowed,
                                                          self._left[part])), 'uncovered growth')
        except BaseException as exc:
            self._failed = exc
            raise
        return True
