"""HP07 original controller on 241. Only call execute from the coordinator's
authenticated release handler with a verified in-process witness. No CLI.
The trusted parent pins this source before compiling it in isolated Python.
No input can be supplied by the guest or read from an environment variable.
"""
import io
import socket
import stat
import sys
import time
import zipfile
from functools import partial
from pathlib import Path
from types import ModuleType, SimpleNamespace as NS

BUNDLE24 = '16e7ce29b2e043b7a5e0811ce467877e9b609f3382e5eb7c1cf3d65589f373d0'
ORIGIN = '01a26fb4-fe0d-71a1-9379-297cee1e1da9'
COMBO = '01a27480-fcd3-7771-b726-fc95ee4377f5'
COORD = '01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'


class Bound:
    """Original bytes only. No extraction, path fallback or guest import."""
    def __init__(self, blob):
        need(digest(blob) == BUNDLE24)
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            need(len(set(z.namelist())) == len(z.namelist()) == 20)
            self.assets = {key:z.read(key) for key in z.namelist()}
        self.modules = {}
        self.refs = json.loads(self.assets['projection.json'])['modules']

    def loaded(self, name, expected):
        raw = self.assets[name]
        need(name.endswith('.py') and digest(raw) == expected)
        if name not in self.modules:
            mod = ModuleType('_hp24_' + expected)
            exec(compile(raw, name, 'exec', dont_inherit=True), vars(mod))
            self.modules[name] = mod
        return self.modules[name]

    def role(self, key):
        ref = self.refs[key]
        return self.loaded(ref['path'], ref['sha256'])


def preflight(bound, r, a):
    """At actual release only. Enforce original host, inherited caps, domain
    preparation and validity before the approved limits18 live measurement.
    Quota applicability and supported peak inputs come from the authenticated
    original observations. No quota inference from a failed syscall.
    """
    import resource
    o, inputs = bound.role('o'), bound.role('inputs')
    need(o.PY == PY and r.executor == ORIGIN)
    o.current(vars_for_site(r))
    for key, path in (('python','/proc/self/exe'),('python',PY),
                      ('bwrap','/usr/bin/bwrap'),('nvidia-smi','/usr/bin/nvidia-smi')):
        need(digest(Path(path).read_bytes()) == inputs.BINARY[key])
    need(os.path.samefile('/proc/self/exe',PY))
    need(os.getgid() == os.getegid())
    limits = inputs.effective_limits(r.limits)
    # Do not treat a mount's free space as the operator quota. On a finite
    # limit the receipt must already subtract staged code and reservations.
    need(min(limits['disk'].values()) >= 2**31)
    o.private(o.HOME)
    need(not os.path.lexists(o.CODE))
    if os.path.lexists(o.BASE):
        o.private(o.BASE)
        need(not any(o.BASE.iterdir()))
    need(os.access(o.HOME,os.W_OK | os.X_OK))
    v = os.statvfs(o.HOME)
    need(not v.f_flag & os.ST_RDONLY and v.f_favail > 0)
    need(v.f_bavail*v.f_frsize >= min(limits['disk'].values()))
    need(os.stat('/home').st_dev == o.HOME.stat().st_dev)
    # These are the reviewed device nodes, never opened here.
    for dev in ('/dev/nvidiactl','/dev/nvidia-uvm','/dev/nvidia0'):
        need(stat.S_ISCHR(os.lstat(dev).st_mode))
    for leaf in ('/proc/sys/user/max_user_namespaces',
                 '/proc/sys/kernel/unprivileged_userns_clone'):
        path = Path(leaf)
        if path.is_file():
            need(int(path.read_text()) > 0)
    soft = resource.getrlimit(resource.RLIMIT_NOFILE)[0]
    need(all(n <= soft for n in a.fd_room.values()))
    for which, key in ((resource.RLIMIT_AS,'address_space'),(resource.RLIMIT_DATA,'data_limit')):
        cap = resource.getrlimit(which)[0]
        if cap != resource.RLIM_INFINITY:
            for row in limits['process'].values():
                need(key in row and row[key] <= cap)
    need(a.start_ns <= time.time_ns() and
         time.time_ns()+a.full_run_ns <= min(a.end_ns, r.valid_until_ns))
    o.check_payload(bound.assets['cl1312_hp_origin/code_only.zip'])


def vars_for_site(r):
    return {k:getattr(r,k) for k in ('uid','host','boot','valid_from_ns','valid_until_ns')}


class Holder:
    identity = ORIGIN

    def __init__(self, registry, record, assessment):
        self.parent = os.getpid()
        self.pair = registry.holder_pair
        need(callable(self.pair))
        self.record, self.assessment = record, assessment
        self.phase = 'pre'

    def activated(self, initial, snapshot):
        need(self.phase == 'pre' and os.getpid() == self.parent)
        self.phase = 'locked'
        r, a = self.record, self.assessment
        need(initial.authenticated is r.authenticated is a.authenticated is True)
        need((initial.original_holder,initial.combo_holder,initial.pc) == (ORIGIN,COMBO,COORD))
        need(initial.admission_sha256 is None and initial.run == r.run == RUN)
        need(initial.grant == r.grant and initial.manifest == r.manifest)
        need(initial.plan_sha == r.plan_sha and r.executor == self.identity)
        need(r.valid_from_ns <= initial.activation <= time.time_ns() < r.valid_until_ns)
        need(time.time_ns()+a.full_run_ns <= min(a.end_ns,r.valid_until_ns))
        need(snapshot['evidence'] == r.evidence and r.source_conflicts == a.source_conflicts == 0)
        self.p = initial.pc_prelog
        self.phase = 'active'
        site = dict(snapshot, state='ACTIVE_ONCE', authenticated=initial.authenticated,
                    source_conflicts=r.source_conflicts,
                    evidence=dict(snapshot['evidence'],pc_prelog=self.p))
        return NS(**site)

    def attest(self, p, a, origin, outer):
        need(self.phase == 'active' and os.getpid() == self.parent and p == self.p)
        self.phase = 'locked'
        need(origin.executor == self.identity and outer.bound[1] == a)
        need(origin.pending_sha == outer.proof and origin.original_domain is True)
        need(outer.original is True and outer.signal is None and outer.exit == 0)
        return self.pair(p, a, origin, outer)


def execute(registry, record, assessment, bundle, witness):
    """Original, trusted release process only. Supply record and assessment
    as authenticated namespace projections with nested dicts as in limits18.
    witness runs inside the original domain on immutable bytes. Its only
    exports are independent administrative receipts through the coordinator.
    Never retry, reconstruct a live status or unlock on exception.
    """
    need(sys.platform == 'linux' and sys.executable == PY and sys.flags.isolated)
    need(sys.dont_write_bytecode and not sys.flags.optimize)
    need(os.getuid() == os.geteuid() == record.uid == 1000090)
    need(socket.gethostname() == record.host == 'newslab-server-241')
    need(record.authenticated is assessment.authenticated is True and callable(witness))
    bound = Bound(bundle)
    holder = Holder(registry, record, assessment)
    preflight(bound, record, assessment)
    v = bound.assets
    return handoff(bound, registry, holder, v['PLAN.tsv'], v['cl1312_hp_origin/code_only.zip'],
                   record, assessment, v['projection.json'], v['pins.tsv'], v['rhp21c.txt'], witness)


"""HP07-a01 one synchronous handoff, review source only.

Called on the original holder's release event, never on a clock. No command
entry, authority, signing, registry storage, transport, poll or retry here.
The coordinator controls the unique original registry and the exclusive P
commit. Its server-side agent must be the actual authorised custodian of that
record. Do not introduce a second issuer. No raw observations leave the holder.
"""
from hashlib import sha256
import json
import os

PROJECTION = '7027b09da82563bf7246594b09eb65698fadefdc3830e5f143e7bf1250dcb968'
REVIEW = '5b3ad61e5e20a34ad6e096e5641a62a6bd5c2a0ecc88bf5dd937b3de20dc8668'
PINS = 'e62935181eaba5c1e9b4b06685645e1c6c5beb44ae26f90c4f47b4a2b5378652'
RUN = 'HP07-a01'


def need(ok):
    if not ok:
        raise ValueError('HP07 HOLD before P, otherwise LOCK')


def digest(raw):
    need(type(raw) is bytes and len(raw) > 0)
    return sha256(raw).hexdigest()


def handoff(bound, registry, holder, plan, archive, record, assessment,
            projection_bytes, pin_bytes, review_bytes, witness):
    """Inject already authenticated original channels and original code bytes.

    bound.loaded(logical_path, sha256) resolves the operator's pinned, already
    loaded module, not a path search. registry is the coordinator's sole
    authoritative endpoint with the original Desk authentication methods.
    holder is the original in-domain endpoint. All calls are synchronous.
    """
    need(digest(projection_bytes) == PROJECTION and digest(review_bytes) == REVIEW)
    spec = json.loads(projection_bytes)
    need(digest(pin_bytes) == PINS == spec['pins'])
    need(digest(plan) == spec['plan'] and digest(archive) == spec['projected']['BUNDLE'])
    pins = {}
    for row in pin_bytes.decode('utf-8-sig').splitlines():
        h, path = row.split('\t')
        path = path.replace('\\', '/')
        need(path not in pins)
        pins[path] = h
    need(len(pins) == 11)
    modules = {}
    for role, ref in spec['modules'].items():
        name, h = ref['path'], ref['sha256']
        if name in pins:
            need(pins[name] == h)
        modules[role] = bound.loaded(name, h)

    def extra(name):
        return bound.loaded(name, pins[name])

    desktop = extra('cl1312_keyan10/hp/desktop.py')
    reconcile = extra('cl1312_keyan10/hp/pc_reconcile.py')
    combo = extra('cl1312_hp_combo/projection.py')
    o, pc = modules['o'], modules['pc']
    need(o.RUN == pc.RUN == RUN)
    need(o.MANIFEST == pc.MANIFEST == spec['projected']['MANIFEST'])
    need(o.BUNDLE == digest(archive) and o.GRANT == spec['grant'])
    need(o.LIFETIME_DECISION == spec['lifetime_decision'] and
         o.BYTES_DECISION == spec['bytes_decision'])
    need(record.executor == holder.identity)
    parent = os.getpid()
    # No P until actual original admission and all endpoints are available.
    # The release handler checks the real schedule and WF-O handback if due.
    desk = desktop.Desk(pc, modules['activation'], reconcile, combo, registry, plan)
    endpoints = (registry.commit_prefix, registry.commit_continuation,
                 registry.receipts, registry.finish, registry.authenticate_original,
                 registry.same_original_exchange, holder.activated, holder.attest)
    need(all(callable(f) for f in endpoints))
    need(registry.ready_for_original(RUN, PROJECTION, REVIEW, holder.identity) is True)
    order = ('limits18','phase','inputs','o','resources','activation','adapter','pc','observer')
    modules['observer'] = NS(origin=partial(witnessed, modules['observer'], witness))
    snapshot, _, _, after_p = modules['holder_call'].before_p(
        *(modules[k] for k in order), plan, record, assessment)
    need(os.getpid() == parent)
    # commit_prefix must durably consume the original number before returning
    # the committed bytes. Failure, uncertainty or process death stays locked.
    raw = registry.commit_prefix(RUN, pc.GRANT, pc.MANIFEST, pc.PLAN, desk.items)
    initial = desk.prefix(raw)
    need(initial.original_holder == holder.identity)
    verified = holder.activated(initial, snapshot)
    used = False

    def exchange(p, a):
        nonlocal used
        need(not used and os.getpid() == parent and p == initial.pc_prelog)
        used = True
        pa = registry.commit_continuation(RUN, p, a)
        return desk.continuation(p, a, pa)

    # The approved after_p performs the only compose / bind / stage / invoke
    # and consumes the bounded original administrative records after exit.
    origin, outer = after_p(initial, verified, archive, exchange)
    need(used and os.getpid() == parent and desk.phase == 'linked')
    need(outer.status == 'PENDING_PC' and outer.exit == 0)
    need(origin.pending_sha == outer.proof and origin.run == outer.run == RUN)
    p, a = initial.pc_prelog, desk.pa.admission_sha256
    # Separate attestations. No creation of CL253 or durable evidence here.
    signed_origin, signed_outer = holder.attest(p, a, origin, outer)
    independent_combo, durable = registry.receipts(RUN, p, a)
    result = desk.close(signed_origin, independent_combo, signed_outer, durable)
    need(result['pending'] == outer.proof and result['state'] == 'ACCOUNTED_ONLY')
    need(registry.finish(RUN, p, a, result) is True)
    return result


def witnessed(observer,witness,activation,o,adapter,initial,verified,archive,exchange):
    """Use the pinned CL1311 caller. The external original operator owns
    authentication, private isolation through exit and the original read-only scope.
    Do not supply a network payload or untrusted site as the verified object.
    """
    captured=[]
    need(o.MANIFEST==initial.manifest==observer.MANIFEST)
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
        outside,inside=observer.collect(o)
        obs=observer.observation(o,verified,a,outside,inside)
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
        need(obs.authenticated and not captured)
        captured.append((initial.pc_prelog,a,inside['H.events'],o.sha(inside['pending.pc']),
                         obs.cpu[0],bound[3][1]))
        return obs
    result=activation.origin_once(o,adapter,initial,verified,archive,linked,observe)
    evidence,=captured
    need(result[0].pending_sha==evidence[3]==result[1].proof)
    need(witness(*evidence) is True)
    return result
