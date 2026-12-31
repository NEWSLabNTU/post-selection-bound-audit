"""NDPNet-only P12 administrative supply. Python 3.12 -IB, inside the desk lock.

Verify this file independently before importing. No SSH, installation, worker,
issuer, reservation store or private source. Keep all arguments in custody.
The executing coordinator owns the live ledger, lock, debit and independent
readback. The authenticated holder retains the real two space checks, append,
account, revocation, installation, sole wait and end-of-run reconciliation.
"""
import json
import time
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
from types import ModuleType
from typing import NamedTuple

D = Path(__file__).resolve().parent
G, M = 1 << 30, 1 << 20
CELL = 'NDPNet'
WALL = 86400 * 10**9
TREE = 32*G
WORK = 29220745337
ADMIN, PRIVATE = (128*M, 256), (64*M, 128)
WRITE = (192*M, 384)
CPU, TASKS = 16, 16
CPU_SET = tuple(range(16,22))


def need(value, why):
    if not value:
        raise ValueError(why)


def pin(b):
    return sha256(b).hexdigest()


def code(name, path, digest):
    data = path.read_bytes()
    need(path.resolve() == path and pin(data) == digest, 'software')
    module = ModuleType(name)
    module.__file__ = str(path)
    exec(compile(data, str(path), 'exec', dont_inherit=True), module.__dict__)
    return module


# This imports definitions and administrative pins only. Never invoke the DT
# owner, allocator, template, test or release. All Offers share one desk class.
dt = code('dt_reference', D/'dt_book_29q_r2.py',
          '497eeeb7a5c084ec0c5a36bb234b319dafc7933d3a116f1d4a16d859f955afd0')
for _k in ('qpre', 'adminq', 'auth', 'hrq', 'l12858so', 'l12859so'):
    dt.raw(_k)
desk, finite, receiver = (dt.mod(k) for k in ('qdesk', 'dtenv', 'mb'))
_root = Path(desk.__file__).parent / 'ready2'
reserve = code('nd_reserve', _root/'landing_o'/'reserve_o.py',
               'd04b4fddff03aaf9127b42379cfff1c5306652e894babef2c782f9c3459fa328')
admin = code('nd_admin', _root/'admin_charge.py',
             'c9c6a5366b9a2d1e095a918b0a7951c7b9696e34848fd2351e9ab8214bb82047')
need(desk.ND == CELL and desk.U.TREE == TREE and desk.U.SYSTEM == 8*G
     and desk.U.SECONDS == 86400 and desk.p.WALL == WALL, 'version')
# 30A. DT paid for on disk only. Growth for both previously running jobs.
_base = (('de074d09e30dde56beb46bf9e883226c5538c5eb36abe8cfb8605d783fb7cff7',6*G,0,64*M,64),
         ('be33979ed0dd9c570d974f945a7633210734edc2a72a551a70a3095d80ed00a8',6*G,0,144*M,640))



class Frame(NamedTuple):
    number: int
    stdout: bytes
    stderr: bytes
    meta_raw: bytes
    wrapper_rc: int
    projection: str
    sampled_ns: int
    end: int
    scope_evidence: str
    unit: int
    # Gross external limits (or unknown), in finite.ROLES order.
    limits: tuple


class Plan(NamedTuple):
    frame: Frame
    attempt: str
    admitted_ns: int
    evidence: str
    additional: tuple
    generation: str
    ref: str


def frame12860():
    """Original combined receipt, NEVER extend the recorded admission window."""
    return Frame(12860, dt.raw('l12860so'), dt.raw('l12860se'), dt.raw('l12860ma'),
                 0, dt.projection, dt.stamp, dt.end, dt.P['hrq'][1], dt.unit,
                 tuple((None, None) for _ in finite.ROLES))


def next_frame(*, number, stdout, stderr, meta_raw, wrapper_rc, stdout_pin,
               meta_pin, projection, sampled_ns, end, scope_evidence, unit, limits):
    """New independently authenticated combined_29p receipt, same placement.
    end is an absolute, independently authorized exclusive admission deadline.
    Keep the AB/WF/DT charges, or have the original coordinator rebind a new
    ledger version. A changed home, placement, collector or role set needs review.
    """
    need(type(number) is int and number > 12860 and sampled_ns > dt.stamp
         and pin(stdout) == stdout_pin and pin(meta_raw) == meta_pin
         and stdout_pin != dt.P['l12860so'][1], 'next receipt')
    need(type(limits) is dict and set(limits) == set(finite.ROLES), 'limits')
    result = Frame(number, stdout, stderr, meta_raw, wrapper_rc, projection, sampled_ns,
                   end, scope_evidence, unit, tuple(limits[k] for k in finite.ROLES))
    _receipt(result)
    return result


def _placement(f):
    """Separate observed location for the independently reviewed 12873 only.
    This identifies a measurement, not the actual worker. All scope and
    deployment checks on the live attempt remain with the original owners.
    No equivalence claim between SSH sessions or their cgroup memberships.
    """
    if f.number != 12873:
        return dt.placement
    need(pin(f.stdout) == '7be1fcc96666ae9bce58a4b9e54d1eb1951afff23111a887cfd2971b35143fbd'
         and pin(f.meta_raw) == 'be56e31ab72217de3f774bb56e64ce7416c9833fd8553da9540e1ed178f6134f'
         and f.scope_evidence == '58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4'
         and f.sampled_ns == 1798597787602500100 and f.unit == 4096, '12873 binding')
    return 'ff7a08fecfba7159011516e35b5f2b927f9e3d306cbb08d4a6d8a2c8ad68d22e'


def _receipt(f):
    need(type(f) is Frame and type(f.number) is int and f.number >= 12860, 'frame')
    if f.number == 12860:
        need(f == frame12860(), 'frozen sample')
    need(all(type(n) is int and n > 0 for n in (f.unit, f.sampled_ns, f.end))
         and f.sampled_ns < f.end and type(f.stdout) is bytes
         and type(f.stderr) is bytes and type(f.meta_raw) is bytes
         and desk.p.pin(f.scope_evidence) and type(f.limits) is tuple
         and len(f.limits) == len(finite.ROLES), 'frame binding')
    pkt = receiver.receive(desk.resource, dt.raw('ma'), f.stdout, f.stderr,
                           json.loads(f.meta_raw), f.wrapper_rc, f.number)
    data, obs = pkt['frame'], pkt['quota_observation']
    h, s = data['home'], data['sample']
    need(f.projection == pkt['projection_sha256'] and f.unit == pkt['unit']
         and f.sampled_ns == s['end_ns'] and _placement(f) == data['placement']
         and (data['uid'], h['root'], h['device'], h['inode']) == dt.home, 'identity')
    # The first CPU represents the entire assigned set, charged to this job.
    # The registration is a projection. Reconcile shared capacity before the debit.
    need(set(CPU_SET) <= set(data['affinity']) and s['quota_microcores'] >= 6000000
         and (s['pid_headroom'] is None or s['pid_headroom'] >= 16), 'parallel supply')
    return data, obs


def _tag(args):
    return pin(json.dumps(args, allow_nan=False, separators=(',', ':')).encode())


def proposal(frame, *, attempt, admitted_ns, evidence, additional=()):
    """Pre-bind a plan to the independently reviewed roster of commitments.
    evidence identifies the coordinator's same-generation ledger, including
    the assigned six CPUs, sixteen task slots and no new outstanding work
    beyond _base and additional. No approval, clock override or debit here.
    """
    _receipt(frame)
    need(type(attempt) is str and attempt.strip() and attempt != 'ND29O-SW01'
         and desk.p.pin(evidence) and type(admitted_ns) is int
         and frame.sampled_ns <= admitted_ns < frame.end, 'attempt')
    need(type(additional) is tuple and all(type(v) is tuple and len(v) == 5
         and desk.p.pin(v[0]) and all(desk.p.num(n) for n in v[1:])
         and 0 <= v[2] <= v[1] and v[1] > 0 for v in additional), 'pending')
    rows = _base + additional
    need(len({v[0] for v in rows}) == len(rows), 'duplicate commitment')
    gen = _tag((CELL, frame.number, pin(frame.stdout), pin(frame.meta_raw),
                frame.projection, frame.scope_evidence, frame.limits, frame.end,
                _placement(frame), attempt, admitted_ns, evidence, rows, CPU_SET, TASKS, ADMIN, PRIVATE))
    return Plan(frame, attempt, admitted_ns, evidence, additional, gen, _tag((CELL, CPU, gen)))


def _current(plan):
    need(type(plan) is Plan and plan == proposal(plan.frame, attempt=plan.attempt,
         admitted_ns=plan.admitted_ns, evidence=plan.evidence,
         additional=plan.additional), 'generation')
    now = time.time_ns()
    need(plan.admitted_ns <= now < plan.frame.end, 'admission')
    return now


def reservation(plan):
    """Independent projection for the allocation record. Never copy by_cell.
    Only the original allocator may commit it and return the real echo.
    """
    _current(plan)
    f = plan.frame
    data, obs = _receipt(f)
    prior = _base + plan.additional
    net = [sum(row[i] for row in prior) for i in (3, 4)]
    for j, cap in enumerate(WRITE):
        known = [obs['free'][j], obs['account_candidate'][j]] + [t[j] for t in f.limits]
        need(min(v for v in known if v is not None) >= net[j]+cap, 'disk ceiling')
    available = data['sample']['usable_bytes']
    need(available - sum(r[1]-r[2] for r in prior) >= TREE + 8*G, 'memory')
    return dict(row=(CELL, 86400, TREE, f.sampled_ns, f.end), ref=plan.ref,
                generation=plan.generation, placement=_placement(f), cpu=CPU,
                admitted_ns=plan.admitted_ns, last_check_ns=f.end-1, expires_ns=f.end+WALL,
                resources=dict(available=available, commitments=[list(r[:3]) for r in prior],
                cores=6000000, tasks=TASKS, threads=TASKS, scratch=WRITE[0], quota=WRITE[0],
                free_bytes=data['home']['free_bytes']-net[0], inodes=WRITE[1],
                free_inodes=WRITE[1], allocated_bytes=TREE, wall_ns=WALL))


def _same(a, b):
    if type(a) is not type(b):
        return False
    if type(a) is dict:
        return a.keys() == b.keys() and all(_same(a[k], b[k]) for k in a)
    if type(a) in (list, tuple):
        return len(a) == len(b) and all(_same(x, y) for x, y in zip(a, b))
    return a == b


def choose(plan, *, rows, directory_and_metadata_bytes, max_decimal_digits,
           owner_costs_checked, deployment_bound, observer_bound):
    """Under original lock, after U.reserve. rows = U.reserve(...)[0].
    Require the original holder's ceilings, including Z.measure, journal, full
    control, failures and overlap. Do not charge the original 55 again.
    """
    expected = reservation(plan)
    f = plan.frame
    need(type(rows) is dict and set(rows) == {'other_control','other_private'}, 'rows')
    need(all(v is True for v in (owner_costs_checked, deployment_bound, observer_bound)),
         'evidence')
    base = dict(cell=CELL, generation=plan.generation, placement=_placement(f), ref=plan.ref,
                cpu=CPU, threads=TASKS, admitted_ns=plan.admitted_ns,
                last_check_ns=f.end-1, expires_ns=f.end+WALL,
                roles=desk.p.ROLES[CELL], coverage=desk.p.PROOFS[CELL],
                work_bound_bytes=WORK, owner_costs_checked=owner_costs_checked,
                deployment_bound=deployment_bound, observer_bound=observer_bound)
    minimum = reserve.offer(desk, admin, base, unit=f.unit,
                            directory_and_metadata_bytes=directory_and_metadata_bytes,
                            max_decimal_digits=max_decimal_digits, **rows)
    private = reserve._increment(rows['other_private'], 'private')
    required = (minimum.scratch-private[0], minimum.inodes-private[1])
    need(all(0 < x <= y for x,y in zip(private, PRIVATE)), 'private ceiling')
    need(all(x <= y for x,y in zip(required, ADMIN)), 'admin ceiling')
    offer = replace(minimum, scratch=WRITE[0], inodes=WRITE[1])
    core = dict(generation=plan.generation, home=dt.home, placement=_placement(f),
                sampled_ns=f.sampled_ns)
    control = dict(**core, raw_sha256=f.projection, same_scope=True,
                   scope_evidence=f.scope_evidence, expires_ns=f.end,
                   spare_cpu_ids=CPU_SET, available=expected['resources']['available'],
                   spare_microcores=6000000, spare_tasks=TASKS,
                   commitment_evidence=plan.evidence, commitments=_base + plan.additional,
                   booked=(), quota=None)
    budget = dict(**core, purpose=finite.PURPOSE, remaining=WRITE,
                  limits=dict(zip(finite.ROLES, f.limits)), unit=f.unit,
                  stdout_sha256=pin(f.stdout), costs={CELL:(plan.ref, ADMIN, PRIVATE)})
    binding = dict(request_sha256=receiver.REQUEST, number=f.number,
                   stdout_sha256=pin(f.stdout), projection_sha256=f.projection,
                   unit=f.unit, generation=plan.generation)
    decision = finite.choose_29q(desk, receiver, submitted=dt.raw('ma'), stdout=f.stdout,
                    stderr=f.stderr, meta=json.loads(f.meta_raw), wrapper_rc=f.wrapper_rc,
                    expected_number=f.number, binding=binding, control=control,
                    now_ns=_current(plan), ready=(offer,), finite=budget)
    need(decision.choice is not None and decision.external == 'UNKNOWN'
         and _same(decision.choice[2], {CELL:expected}), 'supply')
    desk.committed(decision.choice, CELL, expected, _current(plan))
    return decision


def for_holder(plan, decision, echo):
    """Only after a real debit. Use the actual allocator's authenticated echo.
    The caller retains the original decision in its lock, releases each once
    and binds exactly these four tuple-preserving fields to Z.start.
    """
    need(_same(echo, reservation(plan)), 'independent echo')
    need(decision.generation == plan.generation and decision.external == 'UNKNOWN'
         and decision.purpose == finite.PURPOSE and decision.internal == WRITE
         and decision.usable == WRITE and decision.budgets == ((CELL,plan.ref,ADMIN,PRIVATE),)
         and _same(decision.choice[2], {CELL:echo}), 'selection')
    clock = _current(plan)
    terms = desk.nd_terms(decision.choice, echo, clock)
    need(_same(terms['sample'], json.loads(plan.frame.stdout)['frame']['sample'])
         and _same(terms['confirmed_row'], echo['row'])
         and len(terms['chosen']) == 1 and terms['chosen'][0]['cell'] == CELL,
         'parent terms')
    check = desk.U.options(terms['sample'],desk.U.b.Envelope(**terms['scope']),
                           tuple(desk.U.b.Need(**n) for n in terms['chosen']),clock)
    need(check['options'][0][:2] == ((CELL,), ()), 'admission drift')
    return terms, finite.WriteBudget(desk, decision, CELL, echo, clock)
