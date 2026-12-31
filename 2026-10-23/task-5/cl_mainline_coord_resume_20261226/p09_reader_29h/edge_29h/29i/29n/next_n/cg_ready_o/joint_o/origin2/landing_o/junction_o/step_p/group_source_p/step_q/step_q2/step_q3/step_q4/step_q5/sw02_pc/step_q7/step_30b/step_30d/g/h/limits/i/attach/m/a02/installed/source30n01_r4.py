"""Unissued a02 candidate. In-process increment to the original trusted intake.
No action on import. Use only inside the separately admitted transaction.
Keep this in the original control domain. The confined source may use only
the original trusted calls, never these local closures or protected roots.
"""
import json
from types import SimpleNamespace

BATCH = None  # awaiting separate issuance, never use the spent batch
_INGRESS_SHA = '609a97e79bc56210473d924e4fb116dcb6691cab013f095e736260fafc5ee182'
_DISPATCH_SHA = '36b5cfda66655931072ceff86d71358116f40fb58acb3359b65747d7afda0c1a'
_RUNTIME_SHA = '526b23053ed103a121ee585522e18432c77782de87b269859c86863f57622b50'
SEEDS = (20261006, 20261007, 20261008)
ISSUES = tuple(f'{BATCH}_{seed}' for seed in SEEDS) if BATCH else ()


def source_roles(*, s, origin, body30j, witness, runtime, source_reads,
                 signed_bodies, approved_bodies, admin, observed_admin, read_checked):
    """Bind inside CL812, not the host. s is the original cg_supervisor_o.
    signed_bodies: coordinator originals. approved_bodies: CL812's separate r3 copy.
    admin: original custody journal with BATCH as the admitted single key.
    observed_admin: the same journal identity from independent custody, not
    a second journal. Matching Root values do not authenticate a role.
    read_checked: CL812's in-process observation at preflight for this context.
    source_reads: CL812's own ordered tuple of the current approved source
    directory identities. Never derive this from a generation or a client claim.
    No site permission is granted by this function.
    """
    need = s.need
    need(callable(read_checked), 'independent preflight source')
    need(type(admin) is type(observed_admin) is s.Root and admin == observed_admin,
         'journal identity')
    need(BATCH and BATCH != 'P09_CG_30N01', 'unissued or spent batch')
    need(admin.path == '/home/thsxw/wf_cg_dev_29o_a02/admin', 'original admin')
    need(type(source_reads) is tuple and source_reads, 'source read roots')
    roots = []
    for row in source_reads:
        need(type(row) is tuple and len(row) == 3 and type(row[0]) is str
             and all(type(x) is int and x > 0 for x in row[1:]), 'directory identity')
        # Existing _policy guarantees the same canonical POSIX path spelling.
        roots.append(list(row))
    need(s.valid_hash(runtime) and tuple(origin.SEEDS) == SEEDS, 'runtime or order')
    for bodies in (signed_bodies, approved_bodies):
        need(type(bodies) is tuple and len(bodies) == 3 and
             all(type(raw) is bytes and raw for raw in bodies), 'originals')
    need(signed_bodies == approved_bodies, 'different issue')
    # The original Batch holds its own lock through all three calls.
    stage = 'new'
    checked = None
    expected = None
    bases = None
    claims = []
    captures = []
    independent = SimpleNamespace()
    generation = None

    def preflight(context):
        nonlocal stage, checked, expected, bases
        need(stage == 'new', 'preflight spent')
        stage = 'stop'
        receipts = tuple(json.loads(raw) for raw in approved_bodies)
        bases = [row['source_basis'] for row in receipts]
        need(all(s.valid_hash(pin) for pin in bases), 'source commitment')
        all_sources = [list(row) for row in zip(SEEDS, ISSUES, bases)]
        for seed, issue, row in zip(SEEDS, ISSUES, receipts):
            need((row['batch'], row['seed'], row['issue']) == (BATCH, seed, issue)
                 and row['all_sources'] == all_sources and row['profile'] == 'BOUND_DEV'
                 and row['owner_decision'] == origin.DECISION and row['application'] == origin.ORDER
                 and row['registration'] == origin.PLAN and row['program'] == origin.ENGINE
                 and row['page'] == origin.FROZEN_PAGE and row['arm'] == origin.ARM, 'issued scope')
        expected = origin.canon(dict(batch=BATCH, owner=origin.DECISION, scope=origin.ORDER,
            page=origin.FROZEN_PAGE, program=origin.ENGINE, registration=origin.PLAN,
            policy=origin.POLICY, runtime=runtime, sources=[list(x) for x in zip(SEEDS, bases)]))
        need(type(context) is bytes and context == expected, 'batch context')
        need(observed_admin.checked() == admin.checked(), 'different journals')
        # Only the checked prefix exists now. No later proof, ticket or worker ID.
        record = read_checked(expected)
        need(type(record) is dict and set(record) == {'at','event','sources','software','protection'}
             and type(record['at']) is int and record['at'] > 0 and s.valid_hash(record['event'])
             and all(record[k] is True for k in ('sources','software','protection')),
             'independent preflight')
        checked = s.wire(record)
        stage = 'checked'
        return True

    def reserve_batch(context):
        nonlocal stage
        need(stage == 'checked', 'batch not ready')
        stage = 'stop'
        need(type(context) is bytes and context == expected, 'reservation context')
        # One authoritative batch key, not three independent creations.
        # The lines become originals only on exclusive creation and durable readback.
        slots = tuple(s.wire(dict(batch=BATCH, seed=seed, issue=issue,
                      context=s.digest(context), checked=s.digest(checked),
                      authorization=s.digest(raw)))
                      for seed, issue, raw in zip(SEEDS, ISSUES, signed_bodies))
        contents = b''.join(slots)
        s._once(admin, BATCH, contents)
        original = s._exact(admin, BATCH, contents)
        rows = body30j.attach(BATCH, ISSUES, signed_bodies,
                              tuple(original.splitlines(keepends=True)))
        stage = 'written'
        return rows

    def reservations(context, rows):
        nonlocal stage
        need(stage == 'written', 'no unobserved reservation')
        stage = 'stop'
        need(type(context) is bytes and context == expected, 'witness context')
        # Reopen through independent custody. No writer's buffer, claimed hash
        # or reconstructed slot is used as the readback.
        original = s._read(observed_admin, BATCH)
        slots = original.splitlines(keepends=True)
        need(len(slots) == 3 and type(rows) is tuple and len(rows) == 3, 'batch coverage')
        seen = set()
        for seed, issue, approved, slot, row in zip(SEEDS, ISSUES, approved_bodies, slots, rows):
            need(type(row) is tuple and len(row) == 4 and type(row[0]) is int and
                 type(row[1]) is str and type(row[2]) is bytes and type(row[3]) is bytes and
                 row == (seed, issue, approved, slot), 'original pair')
            need(slot == s.wire(dict(batch=BATCH, seed=seed, issue=issue,
                 context=s.digest(expected), checked=s.digest(checked),
                 authorization=s.digest(approved))), 'independent slot binding')
            claim = (seed, issue, s.digest(approved), s.digest(slot))
            seen.update(claim[2:])
            claims.append(claim)
        need(len(seen) == 6, 'nonunique originals')
        independent.prior_pins = tuple(claims)
        witness.reserved(context, tuple(slots), independent.prior_pins, json.loads(checked))
        stage = 'verified'
        return True

    def input_scope(context, claim, token):
        """Original _Claim invokes this before the first document of each member."""
        nonlocal stage, generation
        index = len(captures)
        need(stage == 'verified' and index < len(SEEDS), 'member order')
        stage = 'stop'
        need(type(context) is bytes and context == expected and
             type(claim) is tuple and claim == claims[index], 'independent claim')
        # Use only the independent readback and source commitment, in signed order.
        generation = origin.digest(origin.canon(
            [origin.digest(expected), claims[index], bases[index], roots]))
        need(type(token) is str and token == generation, 'source generation')
        stage = 'capturing'
        return True

    def captured(context, claim, summary):
        nonlocal stage
        index = len(captures)
        need(stage == 'capturing' and index < len(SEEDS), 'capture order')
        stage = 'stop'
        need(type(context) is bytes and context == expected and type(claim) is tuple
             and claim == claims[index] and type(summary) is bytes, 'capture scope')
        row = json.loads(summary)
        need(origin.canon(row) == summary and row['seed'] == SEEDS[index]
             and row['source'] == bases[index] and row['generation'] == generation,
             'capture generation')
        # Token equality cannot attest the native projection or its observations.
        need(witness.captured(context, claim, summary) is True, 'independent capture')
        captures.append((claims[index], summary))
        stage = 'verified'
        return True

    def projections(context, entries):
        nonlocal stage
        need(stage == 'verified' and len(captures) == len(SEEDS), 'capture coverage')
        stage = 'stop'
        need(type(context) is bytes and context == expected and type(entries) is tuple
             and entries == tuple(captures), 'same commitments')
        need(witness.projections(context, entries) is True, 'independent projections')
        independent.entries = tuple(captures)
        return True

    # The control call is the sole upstream input to SourceInputs.reserve_batch.
    # SourceInputs itself supplies custody and lease to the host. No cycle.
    return dict(batch=BATCH, independent=independent,
        control=SimpleNamespace(reserve_batch=reserve_batch),
        witness=SimpleNamespace(preflight=preflight, reservations=reservations,
            input_scope=input_scope, same_document=witness.same_document,
            captured=captured, projections=projections, bindings=witness.bindings,
            previous=witness.previous, release=witness.release))



def prepare_source_parent(*, receive_bytes, policy_bytes, manager30i, packet, transfer,
                          until, **role_inputs):
    """Original CL812 parent, once inside the admitted source transaction.
    until is the outer monotonic deadline. Retain the handle in this parent.
    Only accept answers prepared. Each transfer needs a fresh one_transfer.
    CL812 retains its own checked prefix for the later order2 history.
    """
    import os
    import socket
    import time
    import math
    import stat
    import sys
    from pathlib import Path
    from types import ModuleType

    s = role_inputs['s']
    need = s.need
    origin = role_inputs['origin']
    need(type(receive_bytes) is bytes and s.digest(receive_bytes) ==
         _INGRESS_SHA,
         'source ingress')
    # Link the private source side only. Keep the installed host image and
    # the Batch encoder unchanged. The only additional frame field is the
    # already encoded identity buffer, never docs or S0 arrays. Later members
    # send it only after their own transfer reply, never while queued.
    old = b'                    fields = request(seed)\n'
    new = b"""                    if seed == SEEDS[0]:
                        source, = deliver.args
                        summary, frames = source.batch._queue[seed]
                        meta = frames[0]
                        _need(type(meta) is bytes and _sha(meta) == json.loads(summary)['manifest'])
                        fields = request(seed, meta)
                        del meta, frames, summary
                    else:
                        fields = request(seed)
                        source, = deliver.args
                        summary, frames = source.batch._queue[seed]
                        meta = frames[0]
                        _need(type(meta) is bytes and _sha(meta) == json.loads(summary)['manifest'])
                        _need(request(seed, meta) is True)
                        del meta, frames, summary
"""
    need(receive_bytes.count(old) == 1, 'source dispatch')
    receive_bytes = receive_bytes.replace(old, new, 1)
    need(s.digest(receive_bytes) ==
         _DISPATCH_SHA,
         'independent source dispatch')
    # This executes inside prepare_source in the fresh source interpreter only.
    # Keep the handle through dispatch. The loader still imports NumPy after confinement.
    call = b"        offer = receive(__name__, role='source',"
    receive_bytes = receive_bytes.replace(call,
        b"        import ctypes\n"
        b"        _libstdcpp = ctypes.CDLL('libstdc++.so.6', mode=os.RTLD_NOW | os.RTLD_LOCAL)\n"
        + call, 1)
    need(s.digest(receive_bytes) ==
         _RUNTIME_SHA,
         'source runtime dependency')
    ingress = ModuleType('receive06_30n01')
    exec(compile(receive_bytes, 'receive06_30n01.py', 'exec', dont_inherit=True), vars(ingress))
    codec = ingress._load('cl812_source_policy', policy_bytes,
        'ae3f3b70f9c7c3e7dd23566eeddc1497a2aaa8bd1dbdcfd0b3dc95c37c4eeee8')
    need(type(until) in (int, float) and math.isfinite(until) and until > time.monotonic(),
         'source intake')
    parent = os.getpid()
    uid, gid = os.geteuid(), os.getegid()
    need(os.getuid() == uid > 0 and os.getgid() == gid > 0, 'parent identity')

    # Freeze just the seven software fields. Nothing from role_inputs goes over stdin.
    software = codec.decode(codec.wire(codec.pack(codec.software_only(packet))))
    protected = software['protected']
    runtime = role_inputs['runtime']
    need(software['runtime'] == runtime and software['reads'] == role_inputs['source_reads']
         and s.Root(*protected[0]) == role_inputs['admin'], 'source policy')
    need(protected[1][0] == '/home/thsxw/wf_cg_dev_29o_a02/private', 'original private')
    image = ingress._nine(software['software_owner'][0])
    catalog = origin.references(image['realbind.py'], image['REVIEW.tsv'])
    members = json.loads(image['CATALOG_Q7.json'])['members']
    sources = [[seed, origin.basis(seed, catalog[seed])] for seed in SEEDS]
    need(sources == [[m['seed'], m['basis']] for m in members], 'original catalog')
    context_bytes = origin.canon(dict(batch=BATCH, owner=origin.DECISION,
        scope=origin.ORDER, page=origin.FROZEN_PAGE, program=origin.ENGINE,
        registration=origin.PLAN, policy=origin.POLICY, runtime=runtime, sources=sources))

    # Reuse the two measured software-owner returns. Validate both origins
    # against their own manifests, not the child's report about either tree.
    base = software['software_owner'][1]
    need(s.digest(base['installation']) == ingress.SW01 ==
         '86470b8bc607e1ba74c756ab6f56c550a17f45bb165cab5881ddb0d64d7ba82b' and
         s.digest(base['peer_receipt']) == ingress.SW02 ==
         '780303bdf619cdd8c17d4d7a77f8e63acc613d1103a07357eba2c3638d1631da', 'installation records')
    install, peer_install = map(json.loads, (base['installation'], base['peer_receipt']))
    identities = tuple(tuple(install[k]) + (install['uid'],) for k in ('root','code'))
    need(base['identities'] == identities + (tuple(peer_install['identity']),) and
         base['approved'] == base['actual'] == tuple(peer_install['roots']) == ingress.ORIGINS,
         'software identities')
    routes = ingress._load('cl812_source_routes', image['routes_q3.py'], ingress.NINE['routes_q3.py'])
    host, sup = routes.roots(base['approved'], base['actual'])
    manifest, addition = software['independent']
    shared = routes.concordance(base['index'], base['files'], manifest,
                                {k: addition[k] for k in routes.EXTRA})
    for name in addition.keys() - set(routes.EXTRA):
        need(name in shared and addition[name] == base['files'][name], 'shared image')
    need(install['manifest'] == routes.HOST_INDEX and
         s.digest(base['files']['host_q2.py']) == ingress.PROGRAM, 'installed loader')

    loader = ingress._load('cl812_source_loader', base['files']['host_q2.py'], ingress.PROGRAM)
    limits = s.digest(software['limits']['cl812_limits30h.py'])
    need(limits == ingress.LIMITS, 'source limits')
    loaded = origins = checked = None

    def attest_loaded(raw):
        nonlocal loaded
        # Use the trusted parent's already loaded numerical stack. Never
        # resolve a path or choose a module from an incoming list.
        need(Path(sys.executable) == loader.EXE == Path(process.args[0]) and
             s.digest(sys.version.encode('utf8')) == loader.VERSION == install['version'] and
             s.digest(loader.EXE.resolve(strict=True).read_bytes()) == loader.PYTHON ==
             install['python'] and loader.TABLE == install['catalog'],
             'source interpreter')
        numpy, h5py = sys.modules.get('numpy'), sys.modules.get('h5py')
        need(numpy is not None and h5py is not None and numpy.__version__ == '2.2.6',
             'independent numerical runtime')
        libraries = [[name, str(Path(m.__file__).resolve(strict=True))]
                     for name, m in sorted(list(sys.modules.items()))
                     if name.split('.')[0] in ('numpy', 'h5py') and getattr(m, '__file__', None)]
        need({'numpy', 'h5py'} <= {name for name, _ in libraries} and
             all(Path(path).is_relative_to(loader.LIB) for _, path in libraries),
             'independent library origins')
        expected = loader.wire(dict(role='source', pid=process.pid, uid=uid, runtime=runtime,
            install=ingress.SW01, manifest=routes.HOST_INDEX, python=loader.PYTHON,
            catalog=loader.TABLE, numpy=numpy.__version__, h5py=h5py.__version__,
            hdf5=h5py.version.hdf5_version, libraries=libraries))
        if raw != expected:
            return False
        loaded = expected
        return True

    def attest_origins(raw):
        nonlocal origins
        # The installer supplied the host image. CL812 owns the other root.
        dev, ino, owner = base['identities'][2]
        current = s.Root(str(sup), dev, ino).checked().lstat()
        need(current.st_uid == owner and
             s.digest(base['files'][routes.LIVE]) == routes.HOST_LIVE and
             s.digest(addition[routes.LIVE]) == routes.SUP_LIVE, 'source software roots')
        expected = origin.canon(dict(role='source', pid=process.pid, runtime=runtime,
            host=routes.HOST_INDEX, holder_file=str(host/routes.LIVE),
            holder_sha256=routes.HOST_LIVE, supervisor=routes.SUP_INDEX,
            peer_file=str(sup/routes.LIVE), peer_sha256=routes.SUP_LIVE,
            peer_name=routes.PEER, shared=shared))
        if raw != expected:
            return False
        origins = expected
        return True

    def read_checked(signed_context):
        nonlocal checked
        # source_roles has matched all three originals and their signed scope.
        reads = role_inputs['source_reads']
        issued = role_inputs['approved_bodies']
        source_ok = (signed_context == context_bytes and issued == role_inputs['signed_bodies']
                     and all(str(s.Root(*r).checked()) == r[0] for r in reads))
        software_ok = loaded is not None and origins is not None
        # The pinned ingress can make its second connection only after
        # _enter has confined this source and verified denial on protected roots.
        codec.check_peer(channel, peer)
        private = [s.Root(*r).checked().lstat() for r in protected[:2]]
        protected_ok = (process.poll() is None and peer == (process.pid, uid, gid)
                        and limits == ingress.LIMITS and
                        all(st.st_uid == uid and stat.S_IMODE(st.st_mode) == 0o700
                            for st in private))
        need(source_ok and software_ok and protected_ok, 'source preflight evidence')
        at = time.time_ns()
        event = s.digest(s.wire(dict(batch=BATCH, at=at, parent=parent, peer=peer,
            context=s.digest(context_bytes), issued=[s.digest(b) for b in issued],
            reads=reads, identities=base['identities'], loaded=s.digest(loaded), origins=s.digest(origins),
            ingress=s.digest(receive_bytes), limits=limits, protected=protected)))
        checked = dict(at=at, event=event, sources=source_ok, software=software_ok,
                       protection=protected_ok)
        return checked

    independent_witness = role_inputs['witness']
    roles = source_roles(read_checked=read_checked, **role_inputs)
    witness = roles['witness']
    serial = 0
    channel = process = None

    def receive(name, arity):
        nonlocal serial
        need(process.poll() is None, 'source exited')
        raw = codec.recv_frame(channel, peer, until)
        op, args = codec.parse_request(raw, process.pid, parent, serial)
        need(op == name and len(args) == arity, 'source request order')
        serial += 1
        return raw, args

    def answer(raw, value):
        need(process.poll() is None, 'source exited')
        codec.send_frame(channel, peer, codec.reply(raw, value), until)

    def confirm(name, arity, fn):
        raw, args = receive(name, arity)
        if name == 'bindings':
            need(args == [context, entries, prepared, expected[0]], 'source binding continuity')
        result = fn(*args)
        need(result is True, 'source observation missing')
        answer(raw, result)
        return args

    def close_source():
        if channel is not None:
            channel.close()
        if process is not None and process.poll() is None:
            try:
                process.terminate()
                process.wait(timeout=max(0, until - time.monotonic()))
            except Exception as cleanup:
                raise RuntimeError('source exit unconfirmed') from cleanup

    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_SEQPACKET) as listener:
            listener.setsockopt(socket.SOL_SOCKET, socket.SO_PASSCRED, 1)
            listener.bind(codec.address(parent))
            listener.listen(1)
            process = ingress.launch_source(receive_bytes, policy_bytes, manager30i.ROUTE)
            peer = (process.pid, uid, gid)
            for contact in (0, 1):
                codec.budget(listener, until)
                channel, _ = listener.accept()
                channel.setsockopt(socket.SOL_SOCKET, socket.SO_PASSCRED, 1)
                codec.check_peer(channel, peer)
                if contact == 0:
                    raw, _ = receive('packet', 0)
                    answer(raw, software)
                    codec.budget(channel, until)
                    need(channel.recv(1) == b'', 'source software EOF')
                    channel.close()
                    channel = None

        # The second connection survives listener close. Loading and origin
        # evidence are adjudicated independently, never by a matching PID alone.
        for name, attest in (('attest_loaded', attest_loaded), ('attest_origins', attest_origins)):
            raw, (data,) = receive(name, 1)
            need(type(data) is bytes, 'source attestation bytes')
            record = json.loads(data)
            need(record['role'] == 'source' and type(record['pid']) is int
                 and record['pid'] == process.pid and record['runtime'] == runtime,
                 'source attestation identity')
            status = attest(data)
            need(status is True, 'independent source attestation')
            answer(raw, status)

        context, = confirm('preflight', 1, witness.preflight)
        raw, (current,) = receive('reserve_batch', 1)
        rows = roles['control'].reserve_batch(current)
        answer(raw, rows)
        confirm('reservations', 2, witness.reservations)
        # Only the independent readback supplies the prior pins.
        prior = roles['independent'].prior_pins
        for claim in prior:
            seed = claim[0]
            _, _, generation = confirm('input_scope', 3, witness.input_scope)
            docs = transfer.document_pins(catalog[seed])
            while docs:
                raw, args = receive('same_document', 4)
                member, token, name, pin = args
                need(member == claim and token == generation and name in docs
                     and docs.pop(name) == pin, 'source document scope')
                status = witness.same_document(*args)
                need(status is True, 'independent document observation')
                answer(raw, status)
            confirm('captured', 3, witness.captured)
        confirm('projections', 2, witness.projections)
        # CL812's expected plan is fixed before receiving the source proposal.
        # No acceptance event or development permission is created here.
        entries = roles['independent'].entries
        summaries = tuple(summary for _, summary in entries)
        prepared = tuple((seed, issue, transfer.binding(
            seed, catalog[seed], summary, runtime, auth, slot))
            for (seed, issue, auth, slot), summary in entries)
        tickets = tuple(s.Ticket(seed, issue, s.digest(binding))
                        for seed, issue, binding in prepared)
        plan = s.Plan(BATCH, 'BOUND_DEV', runtime, tickets,
                      role_inputs['observed_admin'], s.Root(*protected[1]))
        approved = transfer.plan_bytes(plan)
        expected = (approved, prepared, prior)
        request, handoff = receive('prepared', 3)
        need(codec.wire(codec.pack(handoff)) == codec.wire(codec.pack(list(expected)))
             and process.poll() is None, 'source proposal or prior mismatch')
        delivered = []
        published = {}
        pending = None
        settled = []

        def member_inputs(seed):
            """Read the retained batch only on a separate member dispatch.
            No grant, transfer reply, new acceptance or process creation here.
            """
            index = len(settled)
            need(os.getpid() == parent and time.monotonic() < until and
                 0 < index < len(SEEDS) and type(seed) is int and seed == SEEDS[index]
                 and pending is not None and pending[1] == seed and settled == delivered
                 and process.poll() is None, 'no retained member')
            codec.check_peer(channel, peer)
            return independent_witness.member_inputs(seed)

        def accounted(result, holder_proc):
            """Called by the original private owner after the member returned.
            Do not service the queued request here, even on successful closure.
            """
            index = len(settled)
            need(os.getpid() == parent and index < len(SEEDS) and len(delivered) == index+1,
                 'retained member')
            seed, pid = delivered[index]
            need(seed == SEEDS[index] and result == dict(seed=seed,status='ACCOUNTED'),
                 'member result')
            need(holder_proc.wait(timeout=max(0, until-time.monotonic())) == 0, 'holder exit')
            independent_witness.accounted(seed, pid, holder_proc.pid)
            if index+1 < len(SEEDS):
                need(pending is not None and pending[1] == SEEDS[index+1] and
                     time.monotonic() < until and process.poll() is None, 'retained source')
                codec.check_peer(channel, peer)
            else:
                need(pending is None and process.returncode == 0, 'final source exit')
            settled.append((seed, pid))

        def next_request():
            nonlocal pending
            raw, args = receive('transfer', 1 if delivered else 2)
            seed = args[0]
            need(type(seed) is int and seed == SEEDS[len(delivered)], 'source member')
            if not delivered:
                meta = args[1]
                need(type(meta) is bytes and s.digest(meta) == json.loads(summaries[0])['manifest'],
                     'same source buffer')
                independent_witness.manifest(meta)
            pending = (raw, seed)
            return seed

        @ingress._once
        def accept(approved_plan, reviewed):
            # Both originals must come from the existing independent handoff.
            try:
                need(type(approved_plan) is bytes and type(reviewed) is bytes and
                     approved_plan == expected[0] == reviewed, 'source plan approval')
                answer(request, (approved_plan, reviewed))
                confirm('bindings', 4, witness.bindings)
                return next_request()
            except BaseException:
                close_source()
                raise

        def transfer_one(seed, *, one_transfer, publish):
            """Called for this seed only after its real admission, on the retained connection."""
            nonlocal pending
            # Reject an early or out-of-order call without spending the queued frame.
            need(os.getpid() == parent and time.monotonic() < until and
                 pending is not None and type(seed) is int and pending[1] == seed
                 and settled == delivered and callable(one_transfer) and callable(publish),
                 'no admitted member')
            try:
                need(process.poll() is None, 'source exit')
                codec.check_peer(channel, peer)
                raw, pending = pending[0], None
                fields = one_transfer(seed)
                need(type(fields) is dict and set(fields) == set(
                    'pid proof entry token key root child_ids seconds'.split()), 'transfer fields')
                fields = codec.decode(codec.wire(codec.pack(fields)))
                pid, ids = fields['pid'], fields['child_ids']
                need(type(pid) is int and pid > 1 and pid not in (parent, process.pid)
                     and all(pid != old for _, old in delivered)
                     and type(ids) is tuple and len(ids) == 2
                     and all(type(n) is int and n > 0 for n in ids)
                     and type(fields['root']) is tuple and fields['root'] in software['spools'],
                     'current worker')
                index = len(delivered)
                address = transfer.target(plan, seed, pid, prepared[index][2])
                summary = summaries[index]
                view = json.loads(summary)
                proof = fields['proof']
                need(type(proof) is dict and s.valid_hash(proof['receipt']) and
                     proof == dict(basis=view['source'], generation=view['generation'],
                                   pins=view['pins'], keys=view['keys_sha256'], receipt=proof['receipt']),
                     'source proof')
                independent_witness.admission(seed, pid, ids, fields['entry'], proof,
                                              tuple(settled), address)
                answer(raw, fields)
                if index:
                    message, (member, meta) = receive('transfer', 2)
                    need(member == seed and type(meta) is bytes and
                         s.digest(meta) == view['manifest'], 'same member buffer')
                    independent_witness.manifest(meta)
                    answer(message, True)
                    del message, meta

                def publication(ready):
                    need(type(ready) is bytes and ready == s.wire(dict(
                        address=json.loads(address), entry=fields['entry'], source_pid=process.pid,
                        summary_sha256=s.digest(summary), proof_sha256=s.digest(s.wire(proof)))),
                        'source publication')
                    published[seed] = ready
                    return publish(ready)

                def previous(target, prior_members):
                    need(target == address and prior_members == tuple(delivered), 'predecessor scope')
                    return witness.previous(target, prior_members)

                def release(target, commitment, connected):
                    need(target == address and commitment == summary and
                         type(connected) is tuple and all(type(n) is int for n in connected)
                         and connected == (pid, *ids), 'connected worker')
                    return witness.release(target, commitment, connected)

                confirm('publish', 1, publication)
                confirm('previous', 2, previous)
                confirm('release', 3, release)
                if index + 1 < len(SEEDS):
                    # A following request proves no entitlement to the next reply.
                    delivered.append((seed, pid))
                    return next_request()
                codec.budget(channel, until)
                need(channel.recv(1) == b'', 'source EOF')
                channel.close()
                need(process.wait(timeout=max(0, until - time.monotonic())) == 0, 'source exit')
                delivered.append((seed, pid))
                return None
            except BaseException:
                close_source()
                raise

        # Retain these source-side observations only in the admitting parent.
        return SimpleNamespace(process=process, channel=channel, peer=peer,
                               loaded=loaded, origins=origins, summaries=tuple(summaries),
                               published=published, delivered=delivered, spools=software['spools'],
                               request=request, handoff=tuple(handoff), until=until, checked=checked.copy(),
                               approved=approved, prior_pins=prior,
                               accept=accept, transfer=transfer_one, accounted=accounted,
                               member_inputs=member_inputs,
                               close=close_source)
    except BaseException:
        close_source()
        raise
