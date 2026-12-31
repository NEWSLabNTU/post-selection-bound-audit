"""P09 30I. For the authenticated bootstrap only. No command-line entry.

Software-owner readback, source and holder are separate operations. No provider
or response is created on import. The trusted manager passes authenticated
current capabilities in memory. Keep the retained source process alive.
"""
import hashlib
import json
import os
from pathlib import Path
import stat
import sys
from threading import Lock
from types import ModuleType

BASE = '/home/thsxw/wf_cg_dev_29o_a01'
ORIGINS = (BASE+'/software', BASE+'/oversight')
NINE = {
    'release06.py': '7353cb447668d348270b340a0d7150d0fb1ecbf5c0265cef6d8da2c056453e32',
    'mount06.py': '26578f752db82c652fe10a24623586ce7d8303ac2c795e693119a2f796e96656',
    'p09_load06.py': '5fc838af2109bf27bfa0d5ecfbff74494dbe446ae0f3f33015fcd3b2ddb25a80',
    'program_q7.py': '4bcb21fae0382c2a85c4a49a2d05b6353f439628ee5ac495b9f6e74548dfc068',
    'link_q5.py': '4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a',
    'routes_q3.py': 'de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec',
    'CATALOG_Q7.json': 'ac1a31ad2e2ad63123b45f4d88a14ff19342ce468fd3915b2ac2dfb081bece55',
    'realbind.py': '4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48',
    'REVIEW.tsv': '3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0',
}
PROGRAM = '490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7'
INDEX = '47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542'
SW01 = '077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38'
SW02 = '193075c968d7e5adfbdfbfadd7d0078296e4d743494d2f5a9c9d54a3d4033d88'
LIMITS = 'cdb9efccbbfa5bee809f76470e4b25767daafc88ce53d0581b7e4d2edeaef5df'
ROUTE = '3903c4fbb5defb954898a18ae193d4129b8867dcb197c9498ce01f687506cff1'
SEEDS = (20261006, 20261007, 20261008)
_ENTERED = Lock()


def _need(ok):
    if not ok:
        raise ValueError('P09 original handover required')


def _sha(data):
    _need(type(data) is bytes)
    return hashlib.sha256(data).hexdigest()


def _load(name, data, pin, register=False):
    _need(_sha(data) == pin and name not in sys.modules)
    module = ModuleType(name)
    if register:
        sys.modules[name] = module
    exec(compile(data, name+'.py', 'exec', dont_inherit=True), vars(module))
    return module


def _nine(data):
    _need(type(data) is dict)
    view = data.copy()
    _need(view.keys() == NINE.keys())
    for leaf, pin in NINE.items():
        _need(_sha(view[leaf]) == pin)
    return view


def _directory(path, ino):
    p = Path(path)
    _need(p.resolve(strict=True) == p)
    st = p.lstat()
    triple = (st.st_dev, st.st_ino, st.st_uid)
    _need(stat.S_ISDIR(st.st_mode) and triple == (2065, ino, 1000090))
    return triple


def _delta():
    # Software owner's immutable directory, pinned by receipt 12885.
    path = Path(BASE)/'host06_30f'
    expected = _directory(path, 36448164)
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC)
    try:
        st = os.fstat(fd)
        _need((st.st_dev, st.st_ino, st.st_uid) == expected)
        data = {}
        for name in NINE:
            flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_NONBLOCK
            with os.fdopen(os.open(name, flags, dir_fd=fd), 'rb') as f:
                s = os.fstat(f.fileno())
                _need(stat.S_ISREG(s.st_mode) and s.st_nlink == 1 and
                      s.st_uid == st.st_uid and s.st_dev == st.st_dev and 0 < s.st_size <= 57279)
                data[name] = f.read(s.st_size+1)
                t = os.stat(name, dir_fd=fd, follow_symlinks=False)
                _need(os.path.samestat(s, t) and s.st_size == len(data[name]) == t.st_size
                      and (s.st_ctime_ns, s.st_mtime_ns) == (t.st_ctime_ns, t.st_mtime_ns))
        _need(_directory(path, 36448164) == expected)
        return _nine(data)
    finally:
        os.close(fd)


def software_owner(*, installation, peer_receipt, index, host_bytes, peer_origin, peer_identity):
    """Original installer only, under its approved readback. No oversight traversal.
    CL812 supplies the current measured peer origin and identity separately.
    host_bytes and index are the reviewed host_q2.py and MANIFEST_Q2.json.
    """
    _need(_ENTERED.acquire(False) and os.getuid() == os.geteuid() == 1000090)
    _need(_sha(installation) == SW01 and _sha(peer_receipt) == SW02 and
          _sha(index) == INDEX and _sha(host_bytes) == PROGRAM)
    approved = tuple(json.loads(peer_receipt)['roots'])
    actual = (str(Path(BASE+'/software').resolve(strict=True)), peer_origin)
    _need(approved == ORIGINS == actual and type(peer_identity) is tuple
          and peer_identity == tuple(json.loads(peer_receipt)['identity']))
    root = _directory(BASE, 36447877)
    code = _directory(actual[0], 36447878)
    image = _delta()
    entry = _load('p09_load06', image['p09_load06.py'], NINE['p09_load06.py'])
    files = entry.read_program(installation=installation, index=index,
                               host_bytes=host_bytes, link_bytes=image['link_q5.py'])
    _need(root == _directory(BASE, 36447877) and code == _directory(actual[0], 36447878))
    base = dict(installation=installation, peer_receipt=peer_receipt,
                identities=(root, code, peer_identity), approved=approved,
                actual=actual, index=index, files=files)
    # No peer bytes or live credential in this common software packet.
    return image, base


def _live(role, base, runtime, loaded, origins, independent):
    _need(type(base) is dict and set(base) == set(
        'installation peer_receipt identities approved actual index files'.split()))
    _need((role == 'source' and type(independent) is tuple and len(independent) == 2)
          or (role == 'holder' and independent is None))
    return dict(base, runtime=runtime, attest_loaded=loaded, attest_origins=origins,
                independent=independent, process=None)


class SourceInputs:
    """Source-owner operations inside the admitted source process, before accept.
    The control endpoint retains exclusive issue. Only Batch's real witness
    accepts the generation, the native capture and the three commitments.
    """
    def __init__(self, *, control, image, reads):
        self._reserve = control.reserve_batch
        self.catalog = json.loads(_nine(image)['CATALOG_Q7.json'])
        self.roots = tuple((Path(p), dev, ino) for p, dev, ino in reads)
        self.position = 0
        self.generation = self.shared = self.directory = self.pending = None
        self.captures = {}

    def reserve_batch(self, context):
        reserve, self._reserve = self._reserve, None
        rows = reserve(context)
        # The installed Batch validates these originals and obtains the independent
        # reservations acknowledgement before it can ask for a source generation.
        self.context = _sha(context)
        self.claims = tuple((s, issue, _sha(a), _sha(r)) for s, issue, a, r in rows)
        return rows

    def reserve_public_inputs(self, seed, source_id):
        ref = sys.modules['origin_ready']
        member = self.catalog['members'][self.position]
        claim = self.claims[self.position]
        _need(seed == claim[0] == member['seed'] and source_id == member['basis'])
        self.member = member
        self.keys = []
        self.docs = {k: member[k] for k in ('ledger_header', 'ledger_index')}
        if not self.position:
            self.docs.update(self.catalog['shared'])
        # Per-capture correlation only. The original witness must accept this
        # exact token via input_scope before the first directory is opened.
        roots = [[str(p), d, i] for p, d, i in self.roots]
        self.generation = _sha(ref.canon([self.context, claim, source_id, roots]))
        return self.generation

    def close(self):
        fd, self.directory = self.directory, None
        if fd is not None:
            os.close(fd)

    def lease(self, seed, event, key, path, pin):
        # Only the installed _Keeper requests a lease. It obtains each shard pin
        # from the authenticated per-member INDEX in the same capture.
        _need(self.generation is not None and (seed, event) ==
              (self.member['seed'], self.generation) and self.pending is None)
        document = key in self.docs
        if document:
            _need([path, pin] == self.docs.pop(key))
        else:
            _need(not self.docs and sys.modules['origin_ready'].is_sha(key)
                  and path == self.member['shard'].format(window_id=key))
        p = Path(path)
        (root, dev, ino), = (r for r in self.roots if r[0] in p.parents)
        # Borrow only inside this role's previously approved, measured read roots.
        # Keep the descriptor until _body has closed its own file.
        self.close()
        flags = os.O_DIRECTORY | os.O_CLOEXEC | os.O_NOFOLLOW | os.O_PATH
        _need(root.resolve(strict=True) == root)
        self.directory = os.open(root, flags)
        ds = os.fstat(self.directory)
        _need((ds.st_dev, ds.st_ino) == (dev, ino))
        for piece in p.parent.relative_to(root).parts:
            old = self.directory
            self.directory = os.open(piece, flags, dir_fd=old)
            os.close(old)
        ds = os.fstat(self.directory)
        st = os.stat(p.name, dir_fd=self.directory, follow_symlinks=False)
        ident = (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)
        if not document:
            self.pending = (event, key, pin, p.name, ident)
        return self.directory, (ds.st_dev, ds.st_ino), ident

    def verified(self, event, key, pin):
        # _body already authenticated the bytes; do not read the shard again.
        token, window, expected, name, ident = self.pending
        _need((event, key, pin) == (token, window, expected))
        st = os.stat(name, dir_fd=self.directory, follow_symlinks=False)
        _need((st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns) == ident)
        self.close()
        self.pending = None
        self.keys.append(key)
        return True

    def attest(self, event, seed, source_id, pins, keys):
        # Local source record only. The independently rebuilt native projection
        # still goes to witness.captured and witness.projections in Batch.prepare.
        ref = sys.modules['origin_ready']
        native = sys.modules['native_s0']
        _need((event, seed, source_id) ==
              (self.generation, self.member['seed'], self.member['basis']))
        _need(not self.docs and self.pending is None and len(self.keys) == 2915
              and _sha(ref.canon(self.keys)) == keys)
        fields = json.loads(pins)
        _need(ref.canon(fields) == pins and set(fields) == {'columns', 'roster', 'projection'}
              and all(ref.is_sha(v) for v in fields.values())
              and fields['columns'] == _sha(ref.canon(native.column_names())))
        common = keys, fields['columns'], fields['roster']
        if self.position:
            _need(common == self.shared)
        self.shared = common
        self.captures[seed] = (event, source_id, pins, keys)
        self.position += 1
        self.generation = None
        return True


class _Intake:
    """Forward the existing custody calls. Observe the SINGLE original reservation."""
    def __init__(self, custody):
        self._reserve = custody.reserve_batch
        self.reserve_public_inputs = custody.reserve_public_inputs
        self.verified = custody.verified
        self.attest = custody.attest
        self.prior = None

    def reserve_batch(self, context):
        reserve, self._reserve = self._reserve, None
        _need(reserve is not None)
        rows = reserve(context)
        # The installed Batch validates order, scope, distinctness and witnesses.
        # No raw authorization or reservation goes into the parent handoff.
        _need(type(rows) is tuple and len(rows) == 3)
        self.prior = tuple((s, issue, _sha(auth), _sha(slot)) for s, issue, auth, slot in rows)
        return rows


def _pair(prepared, prior):
    _need(type(prepared) is tuple and type(prior) is tuple and len(prepared) == len(prior) == 3)
    for seed, (s, issue, raw), (k, other, auth, slot) in zip(SEEDS, prepared, prior):
        body = json.loads(raw)
        _need((s, issue) == (k, other) and seed == s == body['seed']
              and body['system']['authorization'] == auth and body['system']['reservation'] == slot)
    return prepared, prior


def _proposal(sup, protected, batch, runtime, prepared):
    # Unsigned candidate derived only AFTER real capture. No ticket is issued here.
    tickets = tuple(sup.Ticket(seed, issue, _sha(raw)) for seed, issue, raw in prepared)
    return sup.Plan(batch, 'BOUND_DEV', runtime, tickets,
                    sup.Root(*protected[0]), sup.Root(*protected[1]))


def _once(fn):
    pid, lock = os.getpid(), Lock()
    def call(*args, **kwargs):
        _need(os.getpid() == pid and lock.acquire(False))
        return fn(*args, **kwargs)
    return call


def _continuation(result, intake, batch, runtime, protected, spools, transfer):
    prepare, commit = result

    @_once
    def offer():
        prepared, prior = _pair(prepare(), intake.prior)
        plan = _proposal(transfer.sup, protected, batch, runtime, prepared)
        proposal = transfer.plan_bytes(plan)

        @_once
        def accept(approved_plan, reviewed):
            _need(type(approved_plan) is bytes and approved_plan == proposal)
            deliver = commit(approved_plan, reviewed)

            @_once
            def dispatch(request, publish):
                # A pending request is not a grant. Each reply belongs to the
                # matching worker's independently admitted one_transfer event.
                for seed in SEEDS:
                    fields = request(seed)
                    root = fields.pop('root')
                    _need(type(root) is tuple and root in spools)
                    spool = transfer.sup.Root(*root)
                    if seed == SEEDS[0]:
                        deliver(root=spool, publish=publish, **fields)
                    else:
                        # release06.source bound the original program_q7 source
                        # to deliver06. Retain its ordered Batch, never reprepare.
                        source, = deliver.args
                        source.transfer(seed, root=spool, publish=publish, **fields)
            return dispatch
        # Only the first three items travel to CL812 via the original protected channel.
        return (proposal, prepared, prior), accept
    return offer


def _holder(role, desk):
    _need(role == 'holder')
    return dict(admit=desk.admit, acquire=desk.acquire, groups=desk.groups)


def receive(main_name, *, role, software, limit_bytes, route_bytes, protected,
            reads, spools, runtime, attest_loaded, attest_origins, lease,
            independent=None, **own):
    """Original source OR holder top level. Call exactly once in that interpreter.
    The external trusted service authenticates this module and the role before entry.
    Supply only the original current capabilities. Exceptions terminate the attempt.
    """
    _need(_ENTERED.acquire(False) and main_name == '__main__' and role in ('source', 'holder'))
    _need(_sha(route_bytes) == ROUTE)
    image, base = software
    live = _live(role, base, runtime, attest_loaded, attest_origins, independent)
    image = _nine(image)
    if role == 'source':
        _need(set(own) == {'batch', 'custody', 'witness'} and own['custody'] is not own['witness'])
        intake = _Intake(own['custody'])
        own['custody'] = intake
    else:
        _need(set(own) == {'control'})
    api = _load('cl812_limits30h', limit_bytes, LIMITS, register=True)
    result = api.run06(main_name, role=role, protected=protected, reads=reads, spools=spools,
                       route_bytes=route_bytes, image=image, live=live, lease=lease, **own)
    if role == 'holder':
        return _holder(role, result)
    return _continuation(result, intake, own['batch'], runtime, protected, spools,
                         sys.modules['transfer_o'])


def launch_source(receive_bytes, policy_bytes, route_bytes):
    """CL812 parent, after it binds policy.address(os.getpid()) for this source.
    Only the three authenticated ordinary programs cross stdin. No parent state.
    """
    import subprocess
    _need(_sha(policy_bytes) == 'ae3f3b70f9c7c3e7dd23566eeddc1497a2aaa8bd1dbdcfd0b3dc95c37c4eeee8'
          and _sha(route_bytes) == ROUTE)
    program = (receive_bytes + b'\n_source_return = prepare_source(' +
               repr(policy_bytes).encode('ascii') + b', ' +
               repr(route_bytes).encode('ascii') + b')\n')
    process = subprocess.Popen(
        ['/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python',
         '-IBS', '-X', 'utf8', '-'],
        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        close_fds=True, env={})
    with process.stdin:
        process.stdin.write(program)
    return process


def prepare_source(policy_bytes, route_bytes):
    """Fresh source interpreter only. No admin, signing or observation objects."""
    import socket
    import struct
    from functools import partial
    from types import SimpleNamespace
    codec = _load('p09_source_codec', policy_bytes,
                  'ae3f3b70f9c7c3e7dd23566eeddc1497a2aaa8bd1dbdcfd0b3dc95c37c4eeee8')
    pid, parent = os.getpid(), os.getppid()
    peer = (parent, os.geteuid(), os.getegid())
    packet = codec.packet(pid, parent, SEEDS[0])
    roots = packet['protected']
    channel = None
    serial = 0

    def ask(name, *args):
        nonlocal channel, serial
        if channel is None:
            _need(name == 'attest_loaded' and
                  sys.modules['cl812_limits30h']._STATE == (pid, 'source', roots))
            codec.here(pid, parent, SEEDS[0])
            channel = codec.dial(codec.address(parent), peer, None)
        serial += 1
        raw = codec.wire(codec.pack([SEEDS[0], pid, parent, serial, name, list(args)]))
        codec.send_frame(channel, peer, raw, None)
        return codec.response(codec.recv_frame(channel, peer, None), raw)

    def release(address, summary, sender):
        # The authenticated Transfer and its descriptor stay in this source.
        # CL812 compares the connected peer with its own current worker record.
        with socket.fromfd(sender.conn.fileno(), socket.AF_UNIX, socket.SOCK_STREAM) as sock:
            raw = sock.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, struct.calcsize('3i'))
        return ask('release', address, summary, struct.unpack('3i', raw))

    owner = SourceInputs(control=SimpleNamespace(reserve_batch=partial(ask, 'reserve_batch')),
                         image=packet['software_owner'][0], reads=packet['reads'])
    witness = SimpleNamespace(**{k: partial(ask, k) for k in (
        'preflight', 'reservations', 'input_scope', 'same_document', 'captured', 'projections',
        'bindings', 'previous')}, release=release)
    try:
        offer = receive(__name__, role='source', software=packet['software_owner'],
                        limit_bytes=packet['limits']['cl812_limits30h.py'],
                        route_bytes=route_bytes, protected=roots, reads=packet['reads'],
                        spools=packet['spools'], runtime=packet['runtime'],
                        independent=packet['independent'], batch='P09_CG_30N01',
                        custody=owner, lease=owner.lease, witness=witness,
                        attest_loaded=partial(ask, 'attest_loaded'),
                        attest_origins=partial(ask, 'attest_origins'))
        handoff, accept = offer()
        approved_plan, reviewed = ask('prepared', *handoff)
        dispatch = accept(approved_plan, reviewed)
        dispatch(partial(ask, 'transfer'), partial(ask, 'publish'))
    finally:
        owner.close()
        if channel is not None:
            channel.close()
