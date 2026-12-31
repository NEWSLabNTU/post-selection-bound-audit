"""CL812 binding for schedule.py in the original admitting parent."""
from copy import deepcopy
from hashlib import sha256
import json
import os
from pathlib import Path, PurePosixPath
import stat
import sys
import threading
import time
from types import ModuleType

_RELEASE = Path('/home/thsxw/wf_cg_dev_29o_a02/n01')
_BATCH = None  # unissued
# The a02 release pins depend on its actual software receipts.
_SCHEDULE = 'c4ac02426a4307c035c37f67a51c32f108f2c579b275d77a37a83844f66d6d2e'
_GROUPS = '9ae0a23c54839b729e08079bafe1c0ab39cfb31bdf5c239377bf8e8a451f5791'
_BOOTSTRAP = 'c4931a4bf6e2fb0d610130ca948a708ab94f2ab0f05a7144eea8d4ffad7b23bc'
_LINKED_MANAGER = '5b3631762516b2d430f57a4017c0494af2b6a78aef19e46f1513116220564c12'
_INGRESS = '609a97e79bc56210473d924e4fb116dcb6691cab013f095e736260fafc5ee182'
_START = '3e2b2b04ed99e6247a9a736db919789d71a430f426d1a88376b1019c2c1d5ac7'
_WORKER = '306d77ee1e4234a364ffaa7b3d70098dc53483d1570ced18dc208ad7db14916e'
_MAIN = 'f9c9d0fe132a47ee517ed47372204886122d35319e5e18524a8a9e37c29e1fd7'
FLOW = '65726f82a418e8e857feb6e12198de5cde54154615839191e151c6cc056d6c18'


def _need(ok):
    if not ok:
        raise ValueError('independent binding unavailable')


def _load(raw, pin, name):
    _need(type(raw) is bytes and sha256(raw).hexdigest() == pin)
    unit = ModuleType(name)
    exec(compile(raw, name + '.py', 'exec', dont_inherit=True), vars(unit))
    return unit


def launch06(*, release, identity, bootstrap, software_owner, body_bytes, source_bytes, runtime, protected,
             reads, spools, source_reads, source_spools, observed_admin, root,
             signed_bodies, approved_bodies,
             holder, until, lifetime, grace, max_bytes, receive_seconds):
    """CL812 only, in the admitted interpreter. Keep the returned source here.
    release and cg06_main.py identity come from the immutable host installation.
    The holder supplies only its endpoint tuple. No unlock material enters here.
    """
    directory = Path(release)
    _need(directory == _RELEASE)
    _need(directory.is_absolute() and directory.resolve(strict=True) == directory)
    # Private parent only. Keep the original holder peer until it reports
    # the identity projection of the same, already verified group buffer.
    program = (directory / 'j/a/k/l/schedule.py').read_bytes()
    _need(sha256(program).hexdigest() ==
          _SCHEDULE)
    close = b"    if stage == 'groups':\n        run.holder_sock.close()"
    program = program.replace(close, b"    if stage == 'groups':\n"
        b"        run.desk.observer.group_identity(codec, line, identity, deadline)\n"
        b"        run.holder_sock.close()", 1)
    _need(sha256(program).hexdigest() ==
          _GROUPS)
    # Spawn reopens the real __main__ file. Use the same authenticated bootstrap
    # as the later members, retaining both original cg06_main stability checks.
    program = program.replace(b"    exec(compile(manager_bytes, 'manager30i.py',",
        b"    manager._bootstrap = _bootstrap\n"
        b"    exec(compile(_linked_manager, 'manager30i.py',", 1)
    schedule = _load(program,
        _BOOTSTRAP, 'schedule')
    manager = (directory / 'manager30i.py').read_bytes()
    manager30i = _load(manager, schedule.MANAGER, 'cl812_manager30i')
    path, ident, original = bootstrap
    _need(path == str(Path(__file__).resolve(strict=True)))
    stamp = manager30i._stable(path, ident, original)
    schedule._bootstrap = path
    schedule._linked_manager = manager.replace(
        b"result = runpy.run_path(path, run_name='__main__',",
        b"result = runpy.run_path(_bootstrap, run_name='__main__',", 1).replace(
        b"init_globals={'_cl812_parent': (material, open_events)}",
        b"init_globals={'_parent06': (path, main, material, open_events)}", 1)
    schedule.pinned(schedule._linked_manager,
        _LINKED_MANAGER)
    receive_bytes = (directory / 'receive06.py').read_bytes()
    ingress = _load(receive_bytes,
        _INGRESS, 'receive06')
    source = _load(source_bytes,
        '1b11aec83c4e67a98e02da9bb420a48edee3c83984a62aa20d328b777283ffc0', 'source30n01')
    body = _load(body_bytes,
        'd4fa42d98c5776d1da24713495f00ef856fa7dc37680a3362e18f5df6f1d3574', 'body30j')
    _need(_BATCH and _BATCH != 'P09_CG_30N01' and source.BATCH == _BATCH)
    image, base = software_owner
    routes = _load(ingress._nine(image)['routes_q3.py'],
                   ingress.NINE['routes_q3.py'], 'routes_q3')
    _need(base['approved'] == base['actual'] == ingress.ORIGINS)
    independent = routes.read_addition(approved=base['approved'], actual=base['actual'])
    receipt = json.loads(manager30i.RECEIPT)
    fd = os.open(receipt['path'], os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC)
    try:
        st = os.fstat(fd)
        _need([st.st_dev, st.st_ino] == receipt['identity'])
        limits = {}
        for name, pair in receipt['files'].items():
            st = os.stat(name, dir_fd=fd, follow_symlinks=False)
            _need([st.st_dev, st.st_ino] == pair)
            limits[name] = routes._read(fd, name)
    finally:
        os.close(fd)

    worker = (directory / 'worker.py').read_bytes()
    main = directory / 'cg06_main.py'
    policy = (directory / 'policy.py').read_bytes()
    attachment = (directory / 'attach30j.py').read_bytes()
    application = dict(path=str(main), identity=identity, main_sha=schedule.MAIN,
                       worker=worker, worker_sha=schedule.WORKER)
    witness = _Witness06(image, runtime, source_reads, approved_bodies, observed_admin)
    control = _Control06(witness, signed_bodies, until)
    observer = _Observer06(witness)
    custody = dict(control=control, observer=observer, accepted=witness.accepted,
                   child_ids=(os.geteuid(), os.getegid()), lifetime=lifetime,
                   grace=grace, max_bytes=max_bytes)
    args = schedule_args(
        flow=(directory / 'flow30l.py').read_bytes(), pair=(directory / 'pair30k.py').read_bytes(),
        parent=(directory / 'parent30k.py').read_bytes(), policy=policy,
        events=(directory / 'events.py').read_bytes(), worker=worker, main=main.read_bytes(),
        manager=manager, edge=(directory / 'edge.py').read_bytes(), attachment=attachment,
        software_owner=software_owner, independent=independent, limits=limits, runtime=runtime,
        protected=protected, reads=reads, spools=spools, source30n01=source,
        receive_bytes=receive_bytes, source_reads=source_reads, source_spools=source_spools,
        observed_admin=observed_admin, body30j=body, witness=witness,
        signed_bodies=signed_bodies, approved_bodies=approved_bodies, until=until,
        custody=custody, holder=holder, receive_seconds=receive_seconds, root=root)
    result = schedule.launch(manager, attachment=attachment, policy=policy,
                             application=application, **args)
    _need(stamp == manager30i._stable(path, ident, original))
    witness.bootstrap = bootstrap
    pending = custody.pop('source_pending')
    pending.launch_member = witness.launch_member
    return result, pending


def schedule_args(*, flow, pair, parent, policy, events, worker, main, manager, edge,
                  attachment, software_owner, independent, limits, runtime, protected,
                  reads, spools, source30n01, receive_bytes, source_reads, source_spools,
                  observed_admin, body30j, witness, signed_bodies, approved_bodies, until,
                  custody, holder, receive_seconds, root):
    """The two keyword arguments of schedule.launch. Only software is projected here.
    Source and worker retain their own approved read and spool directories.
    Keep custody in CL812. The current independent reservation readback and
    witnessed projections supply prior_pins and approved during prepare_desk.
    """
    l = _load(flow, FLOW, 'flow30l')
    l._original = flow
    k = _load(pair, l.PAIR, 'pair30k')
    base = _load(parent, k.PARENT, 'parent30k')
    host = _load(edge, base.EDGE, 'edge')
    for raw, pin in ((policy, k.POLICY), (events, k.EVENTS), (worker, k.WORKER),
                     (main, k.MAIN), (manager, k.MANAGER), (attachment, base.ATTACH)):
        k._pin(raw, pin)
    row = dict(software_owner=software_owner, independent=independent, limits=limits,
               runtime=runtime, protected=protected, reads=reads, spools=spools)
    base._ordinary(row)
    for group in (protected, reads, spools):
        base._roots(group)
    frozen = deepcopy(row)
    # Same six-field projection as ReviewParent.parent_material, without a placeholder PID.
    material = host.material(deepcopy(dict(frozen, reads=(), spools=())))
    params = dict(pair=pair, parent=parent, policy=policy, events=events, worker=worker,
                  main=main, manager=manager, edge=edge, attachment=attachment, **frozen)

    def prepare_desk(*, manager30i, s, origin, transfer):
        # schedule.open_events supplies the actual linked graph, after dispatch.
        if isinstance(witness, _Witness06):
            witness.start(s, origin, transfer)
        packet = dict(frozen, reads=source_reads, spools=source_spools)
        pending = source30n01.prepare_source_parent(
            receive_bytes=receive_bytes, policy_bytes=policy, manager30i=manager30i,
            packet=packet, transfer=transfer, until=until, s=s, origin=origin,
            body30j=body30j, witness=witness, runtime=runtime, source_reads=source_reads,
            signed_bodies=signed_bodies, approved_bodies=approved_bodies,
            admin=s.Root(*protected[0]), observed_admin=s.Root(*observed_admin))
        try:
            # prepare_source_parent computed both expectations in this parent
            # from its own linked libraries and the two measured software roots.
            # Only the process fields differ. Do not use the candidate frame.
            if 'loaded' not in custody and 'origins' not in custody:
                pid = os.getpid()
                libraries = dict(json.loads(pending.loaded), role='parent',
                                 pid=pid, uid=os.getuid())
                loaded = (json.dumps(libraries, ensure_ascii=True, sort_keys=True,
                          separators=(',', ':'), allow_nan=False) + '\n').encode('ascii')
                origins = origin.canon(dict(json.loads(pending.origins), role='parent', pid=pid))
                custody.update(
                    loaded=lambda raw: os.getpid() == pid and type(raw) is bytes and raw == loaded,
                    origins=lambda raw: os.getpid() == pid and type(raw) is bytes and raw == origins)
            desk = prepare(module=l, params=params, material=material, custody=custody,
                           pending=pending, holder=holder, receive_seconds=receive_seconds, root=root)
            if isinstance(witness, _Witness06):
                witness.desk = desk
                custody['control'].attach(desk)
            return desk
        except BaseException:
            pending.close()
            raise

    return dict(parent_material=deepcopy(material), prepare_desk=prepare_desk)


def prepare(*, module, params, material, custody, pending, holder, receive_seconds, root):
    """Bind the retained source in this parent. Only return_review may accept it."""
    return _Desk(module, params, material, custody, pending, holder, receive_seconds, root)


class _Revoked(threading.Event):
    """Shared with Schedule and Run. Loss or withdrawal is terminal."""
    def clear(self):
        raise RuntimeError('withdrawal is final')


class _Local:
    def __reduce__(self):
        raise TypeError('local only')


class _Witness06(_Local):
    """Only the CL812 end of the authenticated source conversation."""
    seed = 20261006
    index = 0
    batch = _BATCH

    def __init__(self, image, runtime, roots, originals, admin):
        self.image, self.runtime, self.roots = image, runtime, roots
        self.originals, self.admin_id = originals, admin
        self.captures, self.seen, self.points = [], {}, {}
        self.released = self.taken = False
        self.member = None
        self.settled = []

    def start(self, s, origin, transfer):
        self.s, self.ref, self.transfer = s, origin, transfer
        self.admin = s.Root(*self.admin_id)
        self.catalog = origin.references(self.image['realbind.py'], self.image['REVIEW.tsv'])
        self.pid = os.getpid()

    def point(self, kind, evidence):
        _need(os.getpid() == self.pid and kind not in self.points)
        now = time.time_ns()
        event = self.s.digest(self.s.wire([self.batch, self.pid, kind, now, evidence]))
        self.points[kind] = dict(at=now, event=event)

    def reserved(self, context, slots, claims, checked):
        # Called inside reservations after the exclusive write and independent
        # compare, before the confined source receives its first input scope.
        s = self.s
        _need(not self.seen and not self.captures and len(slots) == len(claims) == 3)
        for slot, claim, raw in zip(slots, claims, self.originals):
            seed, issue, auth, pin = claim
            _need(s.digest(raw) == auth and s.digest(slot) == pin and
                  slot == s.wire(dict(batch=self.batch, seed=seed, issue=issue,
                  context=s.digest(context), checked=s.digest(s.wire(checked)), authorization=auth)))
        self.slots, self.checked = list(slots), checked
        self.point('reserved', [s.digest(x) for x in slots])

    def same_document(self, claim, generation, name, pin):
        # _Claim calls this only after hashing the actual document. Compare it
        # with the independent issuer copy, immutable catalog and reopened slot.
        s = self.s
        pos = len(self.captures)
        seed = self.ref.SEEDS[pos]
        slot = self.slots[pos]
        issue = self.batch + '_' + str(seed)
        auth = s.digest(self.originals[pos])
        original = json.loads(self.originals[pos])
        basis = self.ref.basis(seed, self.catalog[seed])
        row = json.loads(slot)
        _need(claim == (seed, issue, auth, s.digest(slot)) and
              original['source_basis'] == basis and original['issue'] == issue and
              row['authorization'] == auth and row['issue'] == issue and row['seed'] == seed)
        token = s.digest(self.ref.canon([row['context'], claim, basis, self.roots]))
        seen = self.seen.setdefault(seed, {})
        _need(generation == token and name not in seen and
              pin == self.transfer.document_pins(self.catalog[seed])[name])
        seen[name] = pin
        return True

    def captured(self, context, claim, summary):
        s, seed = self.s, self.ref.SEEDS[len(self.captures)]
        row = json.loads(summary)
        basis = self.ref.basis(seed, self.catalog[seed])
        docs = self.transfer.document_pins(self.catalog[seed])
        pins = row['pins']
        _need(self.seen[seed] == docs and claim[0] == seed and
              s.digest(context) == json.loads(self.slots[len(self.captures)])['context'] and
              set(pins) == {'columns','roster','projection'} and
              all(s.valid_hash(x) for x in (*pins.values(), row['manifest'], row['keys_sha256'])) and
              pins['columns'] == s.digest(self.ref.canon(sys.modules['native_s0'].column_names())))
        generation = s.digest(self.ref.canon([s.digest(context), claim, basis, self.roots]))
        _need(summary == self.ref.canon(dict(seed=seed, source=basis, generation=generation,
              pins=pins, keys_sha256=row['keys_sha256'], windows=2915, manifest=row['manifest'])))
        self.point(seed, [claim, docs, s.digest(summary)])
        self.captures.append((claim, summary))
        return True

    def projections(self, context, entries):
        _need(len(entries) == 3 and entries == tuple(self.captures))
        rows = [json.loads(raw) for _, raw in entries]
        _need(len({(r['keys_sha256'], r['pins']['columns'], r['pins']['roster'])
                   for r in rows}) == 1)
        self.point('approved', [self.s.digest(context), [self.s.digest(b) for _, b in entries]])
        return True

    def bindings(self, context, entries, prepared, raw):
        s, desk = self.s, self.desk
        _need(entries == tuple(self.captures) and raw == desk.pending.approved and
              all(json.loads(slot)['context'] == s.digest(context) for slot in self.slots))
        rebuilt = tuple((seed, issue, self.transfer.binding(seed, self.catalog[seed],
                         summary, self.runtime, auth, slot))
                        for (seed, issue, auth, slot), summary in entries)
        _need(prepared == rebuilt)
        tickets = tuple(s.Ticket(seed, issue, s.digest(b)) for seed, issue, b in rebuilt)
        self.plan = s.Plan(self.batch, 'BOUND_DEV', self.runtime, tickets, self.admin,
                           s.Root(*desk._material['protected'][1]))
        _need(self.transfer.plan_bytes(self.plan) == raw)
        self.scope = s._scope(self.plan, tickets[0])
        self.point('bound', s.digest(raw))
        return True

    def accepted_transfer(self, approved, reviewed):
        # Called after Batch.accept returned and transfer(06) arrived on the
        # same authenticated connection, never at prepare or on a proposal.
        p = self.desk.pending
        _need(approved == reviewed == self.transfer.plan_bytes(self.plan) and
              p.process.poll() is None and p.process.pid == p.peer[0] and not p.delivered)
        self.point('accepted', [self.scope, p.peer, self.points['bound']])

    def manifest(self, raw):
        s = self.s
        summary = json.loads(self.captures[self.index][1])
        _need('bound' in self.points and not hasattr(self, 'shards')
              and s.digest(raw) == summary['manifest'])
        meta = json.loads(raw)
        rows = meta['rows']
        _need(s.wire(meta) == raw and len(rows) == 2915 and
              all(meta[k] == summary[k] for k in ('seed','source','generation','pins'))
              and meta['documents'] == self.seen[self.seed] and s.valid_hash(meta['s0_sha256']))
        keys = tuple(k for k, _, _ in rows)
        _need(all(s.valid_hash(k) and s.valid_hash(pin) and type(top) is int and 0 <= top < 6
                  for k, pin, top in rows) and tuple(sorted(set(keys))) == keys
              and s.digest(s.wire(keys)) == summary['keys_sha256'])
        self.shards = tuple((k, pin) for k, pin, _ in rows)

    def accepted(self, batch):
        self.desk._active()
        _need(not self.taken and batch == self.batch)
        self.taken = True
        self.no_targets_at_reservation = self.checked['protection'] and not self.desk.pending.delivered
        self.acceptance = dict(batch=batch, plan=self.scope['plan'], accepted=True,
                               event=self.points['accepted']['event'])
        return self.acceptance.copy()

    def member_inputs(self, seed):
        """Original junction_o inputs plus the member proof, never another Batch.accept."""
        d = self.desk
        d._active()
        index = self.ref.SEEDS.index(seed)
        _need(index == len(self.settled) > 0 and self.member is None)
        raw, prepared, prior = d.pending.handoff
        _need(raw == self.transfer.plan_bytes(self.plan) and
              self.acceptance['plan'] == self.s.digest(raw))
        def accepted(batch):
            d._active()
            _need(batch == self.batch and len(self.settled) == index
                  and d.pending.process.poll() is None and time.monotonic() < d.pending.until)
            return self.acceptance.copy()
        row = json.loads(self.captures[index][1])
        proof = dict(basis=row['source'], generation=row['generation'], pins=row['pins'],
                     keys=row['keys_sha256'], receipt=self.points[seed]['event'])
        return dict(plan=self.plan, prepared=prepared, prior=prior, accepted=accepted,
                    binding_bytes=prepared[index][2], proof=proof)

    def admission(self, seed, pid, ids, entry, proof, prior, address):
        # Called only from the current member's independently admitted
        # one_transfer. The original batch remains in its source process.
        d = self.desk
        d._active()
        s, plan = self.s, self.plan
        n = self.ref.SEEDS.index(seed)
        _need(self.taken and self.member is None and n == len(self.settled)
              and prior == tuple(self.settled) == tuple(d.pending.delivered))
        previous = s._previous(plan, seed)
        _need(tuple((t.seed, row['pid']) for t, row in zip(plan.tickets, previous)) == prior)
        scope = s._scope(plan, plan.tickets[n])
        reservation = s._record(plan, seed, 'custody2-reservation')
        _need(s._record(plan, seed, 'slot') == scope and reservation['scope'] == scope
              and reservation['value']['entry'] == entry and s.valid_hash(entry)
              and proof['receipt'] == self.points[seed]['event']
              and address == self.transfer.target(plan,seed,pid,d.pending.handoff[1][n][2]))
        _need(n == self.index and seed == self.seed and pid == d.worker_pid
              and ids == d.independent['child_ids'] and proof == d.proof and not self.released)
        self.member = (seed, pid, ids, scope, address)
        self.target = None

    def previous(self, target, prior_members):
        self.desk._active()
        _need(self.member is not None and self.target is None and
              prior_members == tuple(self.settled) and target == self.member[4])
        self.target = target
        return True

    def release(self, target, commitment, connected):
        d = self.desk
        d._active()
        seed, pid, ids, scope, address = self.member
        _need(target == self.target == address and connected == (pid, *ids)
              and commitment == self.captures[len(self.settled)][1]
              and seed in d.pending.published and d.pending.delivered == self.settled
              and self.s._record(self.plan, seed, 'launched') == dict(scope=scope,pid=pid))
        _need(seed == self.seed and hasattr(self, 'shards') and
              self.s._record(self.plan, seed, 'consumed') == dict(scope=scope,pid=pid))
        self.released = True
        self.target = None
        return True

    def accounted(self, seed, pid, holder_pid):
        self.desk._active()
        _need(self.member[:2] == (seed,pid) and self.target is None
              and self.desk.pending.delivered == self.settled + [(seed,pid)])
        _need(seed == self.seed and holder_pid == self.desk.holder[1][0] and self.released
              and self.desk.custody['control'].stage == ('committed',0))
        s, plan = self.s, self.plan
        closed = s._record(plan, seed, 'closed')
        _need(closed['scope'] == self.member[3] and closed['pid'] == pid
              and closed['accepted'] is True and closed['exit'] == 0)
        # finish() already reconciled these before returning ACCOUNTED.
        # Bind the retained handle to that member's actual archive and exit.
        _need(s._record(plan,seed,'archive') == dict(scope=self.member[3],
              receipt=s.digest(s.wire(dict(s._record(plan,seed,'sealed'),exit=0))))
              and s._record(plan,seed,'exit') == dict(scope=self.member[3],pid=pid,exit=0))
        self.settled.append((seed,pid))
        self.member = None
        del self.shards

    def prior_closed(self, seed=None):
        seed = self.seed if seed is None else seed
        rows = self.s._previous(self.plan, seed)
        return (len(rows) == len(self.settled) == self.ref.SEEDS.index(seed) and
                [(t.seed, row['pid']) for t, row in zip(self.plan.tickets, rows)] == self.settled)

    def launch_member(self, seed, *, start_bytes, private_fd, unlock_pin, until, maximum,
                      bootstrap, dev_store_parent):
        """One separately issued continuation. No loop and no new batch."""
        import runpy
        old = self.desk
        pending, params = old.pending, old._params
        old._active()
        index = self.ref.SEEDS.index(seed)
        _need(index == self.index + 1 == len(self.settled) and self.member is None
              and self.released and self.prior_closed(seed))
        start = _load(start_bytes,
            _START, 'holder_start06_r4')
        manager = _load(params['manager'], _MANAGER, 'cl812_manager30i')
        _need(bootstrap == self.bootstrap)
        path, ident, original = bootstrap
        stamp = manager._stable(path, ident, original)
        _need(path == str(Path(__file__).resolve(strict=True)))
        roots = params['protected']
        live, proc, inputs, Schedule, protocol = start.start06(
            start_bytes, private_fd=private_fd, unlock_pin=unlock_pin, protected=roots,
            limits=params['limits'], until=until, maximum=maximum,
            dev_store_parent=dev_store_parent, seed=seed, pending=pending)
        _need(live['runtime'] == self.runtime and live['software_owner'] == params['software_owner']
              and live['holder'][1][0] == proc.pid and protocol.SEED == seed)
        self.index, self.seed, self.released = index, seed, False
        self.scope = self.s._scope(self.plan, self.plan.tickets[index])
        control = _Control06(self, old.custody['control'].originals, pending.until)
        custody = {k:old.custody[k] for k in ('child_ids','lifetime','grace','max_bytes',
                                              'loaded','origins')}
        custody.update(control=control, observer=_Observer06(self), accepted=inputs['accepted'])
        flow = _member_module(old._module._original, FLOW, 'flow30l', seed)
        flow._original = old._module._original
        desk = prepare(module=flow, params=params, material=old._material, custody=custody,
                       pending=pending, holder=live['holder'], receive_seconds=old.receive_seconds,
                       root=old.root)
        self.desk = desk
        control.attach(desk)
        schedule = Schedule(desk.independent, protocol, desk.bind, desk.revoked, desk)
        try:
            schedule.guard()
            attach = _member_module(params['attachment'], _ATTACH, 'attach30j', seed)
            bound = attach._Control(pending.approved, schedule)
            observer = attach._Observer(pending.approved, desk, bound)
            guard = _member_module(params['limits']['parent30h_l.py'], _SUP, 'parent30h', seed)
            host, peer = sys.modules['live_q2'], sys.modules['cl812_live_q2']
            # The same parent has already consumed host._enter during 06.
            args = dict(plan=inputs['plan'], prepared=inputs['prepared'], prior=inputs['prior'],
                        accepted=inputs['accepted'], j=host.junction_o, peer=peer, engine=host.cg_single,
                        original_code=self.image['realbind.py'], review_bytes=self.image['REVIEW.tsv'],
                        control=bound, observer=observer, boot=sys.modules['cl812_host30h_l'].boot06,
                        watch=control.watch, archive=control.archive,
                        **{k:custody[k] for k in ('child_ids','lifetime','grace','max_bytes')})
            # Spawn must see the authenticated main file until the worker exits.
            result = runpy.run_path(path, run_name='__main__', init_globals={
                '_parent_member': (guard, args)})['_account']
            schedule.run.wait()
            _need(stamp == manager._stable(path, ident, original))
            pending.accounted(result, proc)
            return result
        except BaseException:
            desk.close()
            raise
        finally:
            schedule.close()


def _history06(w, admin, originals, entries, checked):
    # Each side checks its own originals and the actual published slot bytes.
    # The event times are from the live transactions, never from a reconstruction.
    s, p = w.s, w.desk.pending
    slots = s._read(admin, w.batch).splitlines(keepends=True)
    _need(len(slots) == len(entries) == len(originals) == 3 and w.taken)
    issues, proofs = [], []
    for slot, raw, (claim, summary) in zip(slots, originals, entries):
        seed, issue, auth, reservation = claim
        item = json.loads(slot)
        _need(slot == s.wire(item) and item['checked'] == s.digest(s.wire(checked))
              and (item['seed'],item['issue'],item['authorization'],s.digest(slot)) == claim
              and item['batch'] == w.batch and auth == s.digest(raw))
        issues.append(dict(seed=seed, issue=issue, authorization=auth, reservation=reservation,
                           at=w.points['reserved']['at'], independent=slot in w.slots))
        r = json.loads(summary)
        # Native capture has a closed document list. Only these inputs and
        # the S0 projection went through the measured SourceInputs route.
        allowed = w.transfer.document_pins(w.catalog[seed])
        _need(w.seen[seed] == allowed and r['seed'] == seed and r['windows'] == 2915)
        proofs.append(dict(w.points[seed], seed=seed, basis=r['source'],
            generation=r['generation'], pins=r['pins'], keys=r['keys_sha256'],
            single_capture=sum(x[0][0] == seed for x in entries) == 1,
            targets='dev_store' in allowed, groups='group_map' in allowed,
            old_seals=w.catalog[seed]['historical_index'] in (auth, reservation)))
    return dict(batch=w.batch, checked=deepcopy(checked),
                reserved=dict(w.points['reserved'], exclusive=slots == w.slots,
                              no_targets=w.no_targets_at_reservation),
                proofs=proofs, approved=dict(w.points['approved'], independent=tuple(w.captures)==entries),
                preissue=issues, bound=dict(w.points['bound'], plan=s.digest(p.approved),
                                          tickets=json.loads(p.approved)['tickets']))


def _isolation06(w, scope, side):
    d, s = w.desk, w.s
    d._active()
    p = d.pending
    roots = d._material['protected']
    _need(scope == w.scope and w.taken and p.process.poll() is None
          and p.process.pid == p.peer[0] != os.getpid() and not p.channel.get_inheritable()
          and sys.modules['cl812_limits30h']._STATE == (os.getpid(), 'parent', roots))
    for triple in roots:
        st = s.Root(*triple).checked().lstat()
        _need(st.st_uid == os.geteuid() and stat.S_IMODE(st.st_mode) == 0o700)
    prior_closed = w.prior_closed()
    _need(prior_closed and p.delivered == w.settled and not w.released)
    permitted = []
    if side == 'child':
        # The kernel-identified channel and worker06 all-root denial precede
        # consumed. Neither a PID from the wire nor launched alone suffices.
        pid = d.observer.bound_pid
        _need(pid not in (os.getpid(), p.peer[0], d.holder[1][0]))
        for kind in ('launched','consumed'):
            _need(s._record(w.plan,w.seed,kind) == dict(scope=scope,pid=pid))
        permitted.append(w.seed)
    else:
        _need(side == 'parent' and not d._material['reads'] and not d._material['spools'])
    return dict(isolated=True, private_channels=True, prior_complete=prior_closed, active=True,
                permitted=permitted, no_inheritance=True)


class _Control06(_Local):
    def __init__(self, witness, originals, until):
        self.w, self.originals, self.until = witness, originals, until
        self.entry = self.stage = self.account = None

    def attach(self, desk):
        self.d = desk
        self.s = self.w.s
        self.admin = self.s.Root(*desk._material['protected'][0])
        self.watch, self.archive = (self.s.Root(*r) for r in desk._material['protected'][2:])
        self.calls = sys.modules.get('cl812_limits30h')
        _need(self.calls is not None and self.admin == self.w.admin)

    def current(self, scope):
        self.d._active()
        p = self.d.pending
        _need(self.w.taken and self.w.scope == scope and time.monotonic() < self.until
              and self.calls._STATE == (os.getpid(), 'parent', self.d._material['protected'])
              and p.process.pid == p.peer[0] and (p.process.poll() is None or
                  (self.w.seed == self.w.ref.SEEDS[-1] and self.w.released and
                   p.process.returncode == 0 and p.delivered == self.w.settled +
                   [(self.w.seed, self.d.worker_pid)])))

    def record(self, kind):
        return self.s._record(self.w.plan, self.w.seed, kind)

    def read(self, scope, name):
        self.current(scope)
        if name == 'source_history':
            p = self.d.pending
            return _history06(self.w, self.admin, self.originals,
                              tuple(zip(p.prior_pins, p.summaries)), p.checked)
        if name in ('isolation_parent','isolation_child'):
            return _isolation06(self.w, scope, name.split('_')[1])
        if name == 'control_account':
            _need(self.account is not None and self.stage == ('close',0))
            return deepcopy(self.account)
        _need(self.entry and self.record('slot') == scope and self.stage == ('reserve',0))
        if name == 'reservation':
            return self.entry
        _need(name == 'reserved' and self.d.pending.delivered == self.w.settled)
        return dict(exclusive=self.record('slot') == scope, current=not self.d.revoked.is_set(),
                    prior_closed=self.w.prior_closed())

    def reserve(self, scope, projection_ref):
        self.current(scope)
        _need(self.stage == ('reserve',0) and self.entry is None and
              self.record('slot') == scope and projection_ref == self.w.points[self.w.seed]['event'])
        self.entry = self.s.digest(self.s.wire([scope, projection_ref,
                     self.w.points['accepted'], self.d.pending.prior_pins[self.w.index]]))
        return self.entry

    def active(self, scope, side, stage, n, request_digest):
        # attach30j._Control has consumed the exact stage ordinal first.
        self.current(scope)
        w, d, s = self.w, self.d, self.s
        pid = w.pid if stage == 'reserve' else d.worker_pid
        _need(side == ('parent' if stage in ('reserve','close','commit') else 'child')
              and request_digest == s.digest(s.wire(dict(seed=w.seed, stage=stage, ordinal=n, pid=pid))))
        if stage == 'reserve':
            _need(self.stage is None and self.originals == w.originals)
        else:
            _need(self.entry and pid == d.observer.bound_pid)
        if stage == 'fit':
            _need(not w.released and self.record('consumed') == dict(scope=scope,pid=pid))
        elif stage == 'open':
            _need(w.released and d.pending.delivered == w.settled + [(w.seed,pid)])
        elif stage == 'fetch':
            _need(d.observer.rewound and len(d.observer.done) == n-1)
        elif stage in ('audit','put','seal'):
            _need(d.observer.audit is not None)
        elif stage == 'close':
            # Build the control account before the supervisor creates its
            # independent account. Never read independent-account as input.
            exit_row = self.record('exit')
            observed = json.loads(s._read(self.watch, str(w.seed)+'.observed'))
            _need(exit_row == dict(scope=scope,pid=pid,exit=0)
                  and observed == dict(pid=pid,entry=self.entry,exit=0))
            receipt = self.record('sealed')
            first = self.record('immutable-first')
            _need(first['entry'] == self.entry and first['receipt'] == s.digest(s.wire(receipt))
                  and receipt['audit'] == d.observer.audit and receipt['scope'] == scope
                  and receipt['pid'] == pid)
            s._verify_receipts(w.plan,w.plan.tickets[w.index],pid,receipt)
            self.account = dict(receipt=dict(receipt,exit=exit_row['exit']), complete=True,
                                event=s.digest(s.wire([scope, observed, first, exit_row])))
        self.stage = stage, n
        return True

    def commit(self, scope, entry, archived):
        self.current(scope)
        s, w = self.s, self.w
        _need(self.stage == ('commit',0) and self.entry == entry and
              self.record('custody2-archived') == dict(scope=scope,value=archived))
        body = s._exact(self.archive, str(w.seed)+'.account', s.wire(self.account['receipt']))
        tag = s.digest(body)
        _need(archived['archive'] == tag == archived['sha256'] and
              self.record('archive') == dict(scope=scope,receipt=tag))
        self.stage = 'committed', 0
        return True


class _Observer06(_Local):
    """The independent side. Build expectations before _Flow compares the request."""
    def __init__(self, witness):
        self.w = self.witness = witness
        self.attempts, self.done = [], []
        self.activations = self.checks = 0
        self.closed = self.rewound = False
        self.current_op = None
        self.audit = self.mapping = None

    def read(self, scope, name):
        w, d = self.w, self.w.desk
        s = w.s
        d._active()
        _need(scope == w.scope and w.taken)
        if name == 'source_history':
            return _history06(w, w.admin, w.originals, tuple(w.captures), w.checked)
        if name == 'projection':
            p = d.proof
            _need(p['receipt'] == w.points[w.seed]['event'] and
                  p['keys'] == json.loads(w.captures[w.index][1])['keys_sha256'])
            if not w.index:
                _need(p['keys'] == s.digest(s.wire([k for k, _ in w.shards])))
            return dict(commitment=s.digest(s.wire(p)), no_labels='dev_store' not in w.seen[w.seed])
        if name == 'projection_event':
            return w.points[w.seed]['event']
        if name in ('isolation_parent','isolation_child'):
            return _isolation06(w, scope, name.split('_')[1])
        if name == 'worker_pid':
            _need(s._record(w.plan,w.seed,'launched') == dict(scope=scope,pid=self.bound_pid))
            return self.bound_pid
        if name == 'transfer':
            p = d.pending
            _need(d.worker_pid == self.bound_pid and s._record(w.plan,w.seed,'consumed') ==
                  dict(scope=scope,pid=self.bound_pid))
            self.order = enumerate(d._module._order(), 1)
            self.binding = json.loads(p.handoff[1][w.index][2])
            self.receipt = dict(seed=w.seed, generation=d.proof['generation'],
                                binding_sha256=scope['ticket']['expected_sha256'])
            return dict(seed=w.seed, exclusive=s._record(w.plan,w.seed,'slot') == scope,
                        retained=p.process.poll() is None, unspent=p.delivered == w.settled and not w.released)
        if name == 'access':
            _need(self.audit is not None)
            return deepcopy(self.audit)
        _need(w.released and d.pending.delivered == w.settled + [(w.seed, self.bound_pid)])
        for i, (op, mark) in self.order:
            if op not in ('attest_loaded','attest_origins','inputs','transfer','consume',
                          'received','reserved'):
                break
        else:
            raise ValueError('observation exhausted')
        role = ('authority' if op in ('confirm','projection','same_shard','close_view')
                else 'holder witness' if op in ('delivered','paired') else 'journal')
        _need(name == f'{role}/{i}/{op}')
        args = self.expected(op, mark)
        self.current_op = op
        return dict(args=args, value=self.journal if op == 'journal' else True)

    def group_identity(self, codec, line, identity, deadline):
        # Only from the separately authenticated holder after the original rewind.
        w, s = self.w, self.w.s
        w.desk._active()
        _need(identity == w.desk.holder[1] and self.rewound and self.mapping is None)
        event, generation, group_pin, keys_pin, table_pin, refs = codec.decode(
            codec.recv_frame(line, identity, deadline))
        w.desk._active()
        _need(self.rewound and self.mapping is None and event == self.event
              and generation == self.store and group_pin == self.binding['common']['group_map']
              and keys_pin == w.desk.proof['keys'] and s.valid_hash(table_pin)
              and type(refs) is tuple and len(refs) == len(set(refs)) == len(w.shards)
              and all(s.valid_hash(x) for x in refs))
        self.mapping, self.refs = [group_pin, table_pin, keys_pin], refs

    def expected(self, op, mark):
        w, d = self.w, self.w.desk
        s, ref, p = w.s, w.ref, d.proof
        c, system = self.binding['common'], self.binding['system']
        fields = d._module.FIELDS
        stage, n = d.custody['control'].stage
        if op == 'confirm':
            if mark == 'FETCH':
                _need(stage == 'fetch' and n == len(self.done)+1)
            if mark == 'RESERVED_BEFORE_DEV':
                _need(stage == 'open')
            envelope = ref.canon(dict(arm=ref.ARM,owner=ref.DECISION,order=ref.ORDER,
                registration=ref.PLAN,seed=w.seed,profile=w.plan.profile,
                binding_sha256=self.receipt['binding_sha256'],basis=p['basis'],program=ref.ENGINE,
                runtime=w.runtime,reservation=system['reservation'],authorization=system['authorization'],
                prior=list(ref.SEEDS[:w.index]),projection_rule=ref.POLICY))
            return [mark, envelope, p['generation']]
        if op == 'projection':
            return [self.receipt, p['basis'], s.wire(p['pins']), p['keys']]
        if op == 'same_shard':
            return [p['generation'], *w.shards[mark]]
        if op == 'close_view':
            return [p['generation'], len(w.shards), w.released]
        if op == 'admission':
            _need(stage == 'open' and d.worker_pid == self.bound_pid)
            raw = s._read(w.admin, str(w.seed)+'.holder-reservation')
            self.event, self.store = sys.modules['live_q2']._approval(raw, d.custody['holder_request'])
            # The measured holder reserves only after its original registration gate.
            return [self.receipt, dict(split='dev', purpose='scoring', unlocked=True,
                                       registration_sha256=ref.PLAN), fields]
        if op == 'delivered':
            return [self.event,self.store]
        if op == 'same_store':
            return [self.store]
        if op == 'whole_file':
            _need(self.activations == 1 and not self.rewound)
            return [self.store,self.store[2],c['dev_store']]
        if op == 'paired':
            _need(self.rewound)
            return [self.event,self.store,c['group_map']]
        if op == 'mapping':
            if self.mapping is None:
                raise ValueError('independent holder mapping projection unavailable')
            return self.mapping
        if op == 'same_reader':
            return [self.store,fields]
        if op in ('begin','same_pair','complete','key'):
            _need(stage == 'fetch' and n == mark and not self.closed)
            key = w.shards[n-1][0]
            if op == 'same_pair':
                return [n,key,self.refs[n-1],self.store,fields]
            if op == 'key':
                return [n,key]
            return [n,key,fields]
        if op == 'closed':
            _need(self.attempts == self.done and len(self.done) == len(w.shards))
            return [len(self.done), self.done == [k for k, _ in w.shards]]
        if op == 'end':
            _need(self.closed)
            return [self.receipt]
        _need(op == 'journal' and self.closed and self.rewound and self.audit is None)
        self.journal = dict(scope=self.receipt,activations=self.activations,h5_checks=self.checks,
                            attempts=tuple(self.attempts),completed=tuple(self.done),
                            closed=self.closed,generation=self.store)
        self.audit = dict(seed=w.seed,binding_sha256=self.receipt['binding_sha256'],
                          activations=self.activations,h5_checks=self.checks,
                          fetches=len(self.done),unique=len(set(self.done)),closed=self.closed,
                          keys_sha256=s.digest(s.wire(self.done)))
        return [self.receipt]

    def matched(self):
        # Count only successfully compared calls, not queries for expectations.
        op, self.current_op = self.current_op, None
        if op == 'delivered':
            self.activations += 1
        elif op == 'whole_file':
            self.checks += 1
            self.rewound = True
        elif op == 'begin':
            self.attempts.append(self.w.shards[len(self.attempts)][0])
        elif op == 'complete':
            _need(len(self.done)+1 == len(self.attempts))
            self.done.append(self.attempts[-1])
        elif op == 'closed':
            self.closed = True


class HolderControl06(_Local):
    """Holder process only. Pass control=self, lease=self.lease to holder06.
    No documents or open directories before confinement. The original
    reservation service owns durable consumption, current status and rewind.
    """
    def __init__(self, *, software_owner, protected, reads, reservation):
        self.pid = os.getpid()
        self.protected, self.reads = protected, reads
        self.reservation = reservation
        catalog = software_owner[0]['CATALOG_Q7.json']
        _need(sha256(catalog).hexdigest() ==
              '8d33364cbc553ba9e7b408b49133f13c0b0061352dc6382feea8c12e1e782f02')
        self.locations = json.loads(catalog)['per_release']
        self.directory = self._body = None
        self.stage = 'receive'

    def _take(self, stage):
        previous, self.stage = self.stage, None
        _need(previous == stage and self.pid == os.getpid() and
              sys.modules['cl812_limits30h']._STATE == (self.pid, 'holder', self.protected))
        return sys.modules['live_q2']

    def receive(self, *, request, batch, issue, unlock_pin, original, registration_path):
        """After holder06, before serve_worker. Only the trusted holder receives
        the coordinator's original and the separately authenticated issue pin.
        request is CL812's custody['holder_request'], never the worker's incoming frame.
        """
        live = self._take('receive')
        _need(type(request) is bytes and type(original) is bytes and
              live.stamp(unlock_pin) and live.sha(original) == unlock_pin)
        row = json.loads(request)
        dest = row['address']
        _need(live.canon(row) == request and _BATCH and batch == dest['batch'] == _BATCH
              and issue == dest['issue'] == _BATCH + '_20261006'
              and type(dest['seed']) is int and dest['seed'] == 20261006 and
              live.stamp(row['entry']) and row['registration'] == live.ref.PLAN and
              row['profile'] == 'BOUND_DEV' and
              live._IMAGE == ('holder', row['software'], row['runtime'], self.pid))
        doc = json.loads(original.decode('utf-8'))
        # The independent pin covers the exact 06 release. Its source pin
        # covers the separate r3 member used in this worker's binding.
        _need(doc['batch'] == batch and doc['issue'] == issue and
              type(doc['seed']) is int and doc['seed'] == dest['seed'] and
              doc['source_sha256'] == row['authorization'] and
              doc['owner_decision'] == row['owner'] == live.ref.DECISION and
              doc['application'] == row['order'] == live.ref.ORDER and
              doc['program'] == row['program'] == live.ref.ENGINE and
              doc['arm'] == row['arm'] == live.ref.ARM and doc['profile'] == row['profile'] and
              doc['draft'] is False and doc['purpose'] == 'scoring' and
              doc['registration_sha256'] == live.ref.PLAN and
              doc['registration_path'] == registration_path and
              PurePosixPath(registration_path).is_absolute())
        if 'entry' in doc:
            _need(doc['entry'] == row['entry'])
        self.address, self.entry = live.canon(dest), row['entry']
        self.request, self.pin, self._body = request, unlock_pin, original
        self.stage = 'granted'

    def granted(self, address, entry):
        self._take('granted')
        _need(type(address) is bytes and address == self.address and entry == self.entry)
        self.stage = 'unlock'
        return self.request, self.pin

    def unlock(self, entry):
        live = self._take('unlock')
        data, self._body = self._body, None
        _need(entry == self.entry and live.sha(data) == self.pin)
        # HolderDesk.admit still runs the original registration file and split gate.
        self.stage = 'reserve'
        return data

    def reserve(self, request):
        live = self._take('reserve')
        _need(request == self.request)
        raw = self.reservation.reserve(self.request)
        self.event, self.store = live._approval(raw, self.request)
        self.stage = 'acquire'
        return raw

    def current(self, event, stage):
        _need(stage in ('acquire', 'groups'))
        live = self._take(stage)
        _need(event == self.event)
        raw = self.reservation.current(event, stage)
        live._live(raw, event, stage)
        self.stage = 'dev_store' if stage == 'acquire' else 'rewind'
        return raw

    def whole_file_witnessed(self, event):
        self._take('rewind')
        _need(event == self.event and self.reservation.whole_file_witnessed(event) is True)
        self.stage = 'group_map'
        return True

    def lease(self, seed, event, key, path, pin):
        # program_q7._file owns the only file open. Lend its parent directory
        # until the next lease or holder shutdown, never a pathname fallback.
        _need(key in ('dev_store', 'group_map'))
        self._take(key)
        _need(type(seed) is int and seed == 20261006 and event == self.event and
              [path, pin] == self.locations[key])
        self._close_directory()
        p = PurePosixPath(path)
        anchor, = (row for row in self.reads if PurePosixPath(row[0]) in p.parents)
        self.directory = sys.modules['cl812_limits30h']._open(anchor)
        try:
            for component in p.parent.relative_to(anchor[0]).parts:
                old = self.directory
                self.directory = os.open(component, os.O_PATH | os.O_DIRECTORY |
                                         os.O_NOFOLLOW | os.O_CLOEXEC, dir_fd=old)
                os.close(old)
            parent = os.fstat(self.directory)
            st = os.stat(p.name, dir_fd=self.directory, follow_symlinks=False)
            generation = (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)
            _need(stat.S_ISREG(st.st_mode) and st.st_size > 0)
            if key == 'dev_store':
                _need(generation == self.store)
                self.stage = 'groups'
            else:
                self.stage = 'group_identity'
            return self.directory, (parent.st_dev, parent.st_ino), generation
        except BaseException:
            self._close_directory()
            raise

    def group_identity(self, event, groups):
        """Holder only. Use the existing groups return buffer, before sending it
        on to the reader. Only identity digests go to the CL812 control peer.
        """
        live = self._take('group_identity')
        r = self.reservation
        request = json.loads(self.request)
        _need(event == self.event == r.event and self.store == r.generation
              and type(groups) is bytes and live.sha(groups) == request['group_map'])
        native = sys.modules['native_dev_q']
        table = native._decode(groups)
        # The source commitment fixes the order, not object insertion order.
        keys = tuple(sorted(table))
        pairs = native._ordered(table, keys, request['keys'])
        refs = tuple(live.sha(name.encode('utf-8')) for _, name in pairs)
        identity = (event, self.store, live.sha(groups), live.sha(live.canon(keys)),
                    live.sha(live.canon(pairs)), refs)
        r.codec.send_frame(r.link, r.peer, r.codec.wire(r.codec.pack(identity)), r.deadline)

    def _close_directory(self):
        fd, self.directory = self.directory, None
        if fd is not None:
            os.close(fd)

    def close(self):
        self.stage = self._body = None
        self._close_directory()


class _Desk(_Local):
    def __init__(self, module, params, material, custody, pending, holder, receive_seconds, root):
        self._module, self._params, self._material = module, params, material
        self._owner = os.getpid()
        self._once = threading.Lock()
        self._stop = _Revoked()
        self.pending, self.holder = pending, holder
        self.receive_seconds, self.root = receive_seconds, root
        self.custody = custody
        self.observer = custody['observer']
        _need(self.observer is not custody['control'] and
              pending.approved == pending.handoff[0] and
              pending.prior_pins == pending.handoff[2])
        # Retain any separately supplied constraints. Never replace a conflict.
        for field, value in (('approved', pending.approved), ('prior_pins', pending.prior_pins)):
            if field in custody:
                _need(type(custody[field]) is type(value) and custody[field] == value)
        self.independent = dict(custody, observer=self, approved=pending.approved,
                                prior_pins=pending.prior_pins,
                                receive_offer=lambda: pending.handoff,
                                return_review=self._accept)

    def _accept(self, approved, reviewed):
        self._active()
        _need(self.pending.accept(approved, reviewed) == 20261006)
        if isinstance(self.observer, _Observer06):
            self.observer.witness.accepted_transfer(approved, reviewed)

    def read(self, scope, name):
        # Keep the very observations consumed by supervise06. No second
        # read of a spent source_history, worker identity or transfer grant.
        self._active()
        value = self.observer.read(scope, name)
        if name == 'source_history':
            _need(value['checked'] == self.pending.checked)
            self.scope = deepcopy(scope)
            row = value['proofs'][self.observer.w.index]
            self.proof = dict(generation=row['generation'], basis=row['basis'],
                              pins=deepcopy(row['pins']), keys=row['keys'], receipt=row['event'])
        elif name == 'worker_pid':
            self.worker_pid = value
        elif name == 'transfer':
            self.transfer_grant = deepcopy(value)
        return value

    @property
    def revoked(self):
        return self._stop

    def close(self):
        # Never join, acquire a host lock or wait for an exchange from the parent thread.
        self._stop.set()

    def _active(self):
        _need(not self._stop.is_set() and os.getpid() == self._owner)

    def parent_material(self):
        self._active()
        result = deepcopy(self._material)
        self._active()
        return result

    def bind(self, *, pid, ppid):
        """Called by serve only after identify. These arguments do not attest the peer."""
        try:
            self._active()
            _need(self._once.acquire(False))
            _identity(pid, ppid, self._owner)
            flow = self._module.review_flow(pid=pid, ppid=ppid, desk=self, **self._params)
            _need(flow.parent_material() == self._material)
            if isinstance(self.observer, _Observer06):
                self.observer.bound_pid = pid
            self._active()
            return _Session(self, flow)
        except BaseException:
            self.close()
            raise


def _identity(pid, ppid, owner):
    _need(type(pid) is int and type(ppid) is int and min(pid, ppid) > 1
          and pid != ppid and ppid == owner)


class _Session(_Local):
    def __init__(self, desk, flow):
        self._desk, self._flow = desk, flow
        self._thread = threading.current_thread()
        self._busy = threading.Lock()

    def close(self):
        self._desk.close()

    def exchange(self, contact, payload):
        """relay passes the untouched request. 30L owns serials and both evidence gates."""
        try:
            self._desk._active()
            _need(threading.current_thread() is self._thread and self._busy.acquire(False))
            try:
                raw = self._flow.exchange(contact, payload)
                self._desk._active()
                if isinstance(self._desk.observer, _Observer06):
                    self._desk.observer.matched()
                return raw
            finally:
                self._busy.release()
        except BaseException:
            self.close()
            raise


_MANAGER = 'd076248ec3c65da8e38316acff337a0e21f79c0536b7d76403f128e09657d7ac'
_ATTACH = '324734b1e8009dbdee74f3b85e56583cda30b35a75fb48698e3f3255a04761c1'
_SUP = '9f7ef2f266922fbf747468a231a24527cc9c1356cbe716e44c2023932a01fa7f'
_MEMBERS = (20261006, 20261007, 20261008)


def _member_bytes(raw, seed, name):
    """Select only the current ticket in fresh copies of the measured 06 programs.
    Each original loader authenticates its own bytes before linking the next module.
    """
    index = _MEMBERS.index(seed)
    _need(index in (1, 2))
    n = str(seed).encode('ascii')
    slot = b'[' + str(index).encode('ascii') + b']'
    def select(data):
        data = data.replace(b'SEED = 20261006', b'SEED = ' + n)
        data = data.replace(b'(SEED, SEED+1, SEED+2)', b'(20261006, 20261007, 20261008)')
        for key in (b"['tickets']", b'plan.tickets', b'prepared', b'proofs',
                    b'bindings', b'source.summaries'):
            data = data.replace(key + b'[0]', key + slot)
        return data

    if name == 'flow30l':
        raw = select(raw).replace(b'exec(compile(pair,', b"exec(compile(_link(pair,'pair30k'),")
        raw = raw.replace(b'return _Flow(k, review, desk, pid, ppid)',
            b'review._desk._attach.SEED = SEED\n    return _Flow(k, review, desk, pid, ppid)')
        raw = raw.replace(b'self.source.delivered == [(SEED, self.pid)]',
            b'self.source.delivered == self.observer.w.settled + [(SEED, self.pid)]')
        return raw.replace(b"self.binding['system']['reservation'], []",
                           b"self.binding['system']['reservation'], " +
                           repr(list(_MEMBERS[:index])).encode('ascii'))
    if name == 'pair30k':
        # Both the packet reviewer and its private policy instance use the
        # current identity. The original 06 graph is never rebound.
        return select(raw).replace(b'    return mod\n', b'    mod.SEED = SEED\n    return mod\n')
    if name == 'parent30h':
        # Spawn publishes the ordinary member name before unpickling Member.
        # This selects code only. The authenticated packet still binds the real PID.
        return select(raw).replace(b'Member(target=boot,args=(SEED,))',
            b"Member(name='P09-'+str(SEED),target=boot,args=(SEED,))")
    if name == 'main':
        # Do not rewrite embedded constants. Only link the validated BODY.
        raw = select(raw).replace(b'p09i_context=context)', b'p09i_context=context, _link=_link)')
        raw = raw.replace(b'exec(compile(BLOCK,', b"exec(compile(_link(BLOCK,'activation'),")
        raw = raw.replace(b"space = {'__name__': 'cl812_worker_origin'}",
                          b"space = {'__name__': 'cl812_worker_origin', '_link': _link}")
        return raw.replace(b'exec(compile(WORKER,', b"exec(compile(_link(WORKER,'worker'),")
    if name == 'worker':
        return raw.replace(b'exec(compile(raw,"edge.py"', b'host._link = _link\n    exec(compile(_link(raw,"edge"),"edge.py"')
    if name == 'edge':
        return select(raw).replace(b'exec(compile(raw, name+', b'exec(compile(_link(raw,name), name+')
    if name == 'activation':
        return raw.replace(b"exec(compile(software['cl812_limits30h.py'],",
            b"limits._link = _link\n    exec(compile(_link(software['cl812_limits30h.py'],'limits'),")
    if name == 'limits':
        raw = raw.replace(b'seed==20261006', b'seed==' + n)
        return raw.replace(b'exec(compile(data,name+',
            b'u._link = _link\n    exec(compile(_link(data,name),name+')
    if name == 'cl812_host30h_l':
        return select(raw).replace(b'exec(compile(raw, name +',
                                   b'exec(compile(_link(raw,name), name +')
    if name in ('attach30j', 'p09_child_policy', 'p09_child_events'):
        return select(raw)
    return raw  # Original route, package loader and library graph.


def _member_module(raw, pin, name, seed):
    _need(type(raw) is bytes and sha256(raw).hexdigest() == pin)
    module = ModuleType(name)
    module._link = lambda data, unit: _member_bytes(data, seed, unit)
    exec(compile(module._link(raw, name), name+'.py', 'exec', dont_inherit=True), vars(module))
    return module


def _spawn_member():
    """Only in the original restricted SpawnProcess bootstrap, before target lookup."""
    import ctypes
    from multiprocessing import current_process
    name = current_process().name
    release = _RELEASE
    manager = _load((release/'manager30i.py').read_bytes(), _MANAGER, 'cl812_manager30i')
    worker = (release/'worker.py').read_bytes()
    original = manager.render(worker=worker,
        worker_sha=_WORKER)
    manager.pin(original, _MAIN)
    # Only an ordinary local library handle. No inherited fd or change to
    # protected roots. The original child guard still precedes host.activate.
    _libstdcpp = ctypes.CDLL('libstdc++.so.6', mode=os.RTLD_NOW | os.RTLD_LOCAL)
    if name.startswith('Member-'):
        # 06 uses bounded_q.Member's default name. The original application
        # selects 06 itself and authenticates both contacts with the parent.
        exec(compile(original, str(release/'cg06_main.py'), 'exec', dont_inherit=True),
             {'__name__':'__mp_main__'})
        return
    seed = {f'P09-{s}':s for s in _MEMBERS[1:]}[name]
    env = dict(__name__='__mp_main__', ROUTE=manager.ROUTE, RECEIPT=manager.RECEIPT,
               WORKER=worker, BLOCK=manager.BLOCK,
               _link=lambda data, name: _member_bytes(data, seed, name))
    exec(compile(_member_bytes(manager.BODY, seed, 'main'),
                 'cg06_main.py', 'exec', dont_inherit=True), env)


if __name__ == '__mp_main__':
    _spawn_member()
elif __name__ == '__main__' and '_parent06' in globals():
    _path06, _main06, _material06, _open06 = globals().pop('_parent06')
    _env06 = dict(__name__='__main__', _cl812_parent=(_material06, _open06))
    exec(compile(_main06, _path06, 'exec', dont_inherit=True), _env06)
    _cl812_result = _env06['_cl812_result']
elif __name__ == '__main__' and '_parent_member' in globals():
    _guard, _fields = globals().pop('_parent_member')
    _account = _guard.supervise06(**_fields)
