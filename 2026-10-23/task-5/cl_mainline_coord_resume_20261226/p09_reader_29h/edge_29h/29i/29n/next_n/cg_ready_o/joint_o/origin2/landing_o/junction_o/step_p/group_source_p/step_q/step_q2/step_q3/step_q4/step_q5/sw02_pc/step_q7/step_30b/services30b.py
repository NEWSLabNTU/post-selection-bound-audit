"""P09 BOUND_DEV. Load only in a measured service process. No default authority."""
import hashlib
import json
import os
import select
import socket
import stat
import time
from contextlib import ExitStack
from dataclasses import asdict


class Stop(Exception):
    pass


def require(ok):
    if not ok:
        raise Stop("hold")


def wire(value):
    return (json.dumps(value, sort_keys=True, allow_nan=False, ensure_ascii=False,
                       separators=(',', ':')) + '\n').encode('utf8')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def same(left, right):
    require(wire(left) == wire(right))


def stamp(value):
    require(type(value) is str and len(value) == 64 and value != '0'*64
            and all(c in '0123456789abcdef' for c in value))
    return value


def events(role):
    # order2 calls control before observer. No child is required before reserve.
    require(role in ('control', 'observer', 'vault'))
    if role != 'vault':
        yield 'parent', 'source_history', 0
        yield 'parent', 'isolation', 0
        yield 'parent', ('reserve' if role == 'control' else 'projection'), 0
        yield 'child', 'isolation', 0
    if role == 'control':
        yield 'child', 'fit', 0
        yield 'child', 'open', 0
        for n in range(1, 2916):
            yield 'child', 'fetch', n
        for name in ('audit', 'put', 'seal'):
            yield 'child', name, 2915
        for name in ('close', 'account', 'commit'):
            yield 'parent', name, 0
    elif role == 'observer':
        yield 'child', 'one_transfer', 0
        for name in ('check_withdrawal', 'account', 'check_archive'):
            yield 'parent', name, 0
    else:
        yield 'child', 'one_write_readback', 0
        yield 'child', 'withdraw_first', 0
        yield 'parent', 'archive_once', 0


def decode(raw, role, op, pid, scope, spent):
    require(type(raw) is bytes and 0 < len(raw) <= 32768)
    require(type(pid) is int and pid > 0)
    packet = json.loads(raw)
    nonce = stamp(packet['nonce'])
    body = packet['body']
    require(type(body) is dict and nonce not in spent)
    require(raw == wire(dict(version='CG_DEV_ONLY_2', role=role, op=op, pid=pid,
                             scope=scope, nonce=nonce, body=body)))
    spent.add(nonce)
    return body


def append_sync(fd, data):
    # The launcher supplies an exclusive, protected private journal directory.
    before = os.fstat(fd).st_size
    require(os.write(fd, data) == len(data))
    os.fsync(fd)
    require(os.fstat(fd).st_size == before + len(data))
    require(os.lseek(fd, before, os.SEEK_SET) == before)
    require(os.read(fd, len(data)) == data)


class Ledger:
    def __init__(self, stack, root, scope, role):
        base = os.open(root.checked(), os.O_RDONLY | os.O_NOFOLLOW | os.O_DIRECTORY | os.O_CLOEXEC)
        stack.callback(os.close, base)
        st = os.fstat(base)
        require((st.st_dev, st.st_ino) == (root.device, root.inode))
        name = role + '-' + digest(wire(scope)) + '.once'
        self.fd = os.open(name, os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_EXCL |
                          os.O_CLOEXEC | os.O_NOFOLLOW, 0o600, dir_fd=base)
        stack.callback(os.close, self.fd)
        info = os.fstat(self.fd)
        require(info.st_nlink == 1 and stat.S_ISREG(info.st_mode) and
                stat.S_IMODE(info.st_mode) == 0o600 and info.st_uid == os.geteuid())
        os.fsync(base)
        self.last = None
        self.add('start', dict(role=role, scope=scope))

    def add(self, kind, value):
        raw = wire(dict(previous=self.last, at_ns=time.time_ns(), kind=kind, value=value))
        append_sync(self.fd, raw)
        self.last = digest(raw)
        return self.last


def one_read(row, entry, pid, output):
    ident = row['identity']
    require(type(ident) is list and len(ident) == 5 and
            all(type(n) is int and n > 0 for n in ident))
    same(row, dict(entry=entry, pid=pid, identity=ident, creates=1, readbacks=1,
                   written=stamp(output), readback=output, handles_closed=True))
    return ident


def excluded(row, entry, pid, obj):
    same(row, dict(entry=entry, pid=pid, identity=obj, blocked=True,
                   handles_closed=True, no_regrant=True))


def closed_row(entry, pid, observed):
    same(observed, dict(entry=entry, pid=pid, exit=0))


def isolation(side, seed, row):
    same(row, dict(isolated=True, private_channels=True, prior_complete=True,
                   active=True, permitted=[] if side == 'parent' else [seed],
                   no_inheritance=True))
    return row


def stage_body(entry, n, body, archive=None):
    expected = dict(entry=stamp(entry), ordinal=n)
    if archive is not None:
        expected['archive'] = archive
    same(body, expected)


class Desk:
    """One active seed and one role. read() is a role-local independent event source."""
    def __init__(self, role, site, scope, binding):
        self.role, self.site, self.scope, self.binding = role, site, scope, binding
        self.plan, self.seed = site.plan, site.seed
        self.ids = {}
        self.entry = self.first = self.receipt = None

    def read(self, name):
        # Never send the caller's proposed body to an independent witness.
        return json.loads(wire(self.site.read(self.scope, name)))

    def entry_id(self):
        value = stamp(self.read('reservation'))
        require(self.entry is None or self.entry == value)
        self.entry = value
        return value

    def worker_pid(self):
        pid = self.read('worker_pid')
        require(type(pid) is int and pid > 0 and pid == self.ids['child'].pid)
        return pid

    def account(self, final):
        pid = self.worker_pid()
        if final:
            closed_row(self.entry_id(), pid, self.read('exit'))
        actual = self.read('access')
        same(actual, dict(seed=self.seed, binding_sha256=self.scope['ticket']['expected_sha256'],
                          activations=1, h5_checks=1, fetches=2915, unique=2915,
                          keys_sha256=self.site.proof['keys'], closed=True))
        record = dict(scope=self.scope, pid=pid, days=40, common=self.binding['common'],
                      system=self.binding['system'], audit=actual,
                      output_sha256=stamp(self.read('output_sha256')))
        if final:
            record['exit'] = 0
        return record

    def lock(self):
        row = self.read('first')
        receipt = self.account(False)
        obj = one_read(self.read('readback'), self.entry_id(), self.worker_pid(),
                       receipt['output_sha256'])
        same(row, dict(entry=self.entry, lock=stamp(row['lock']),
                       object=digest(wire(obj)), receipt=digest(wire(receipt))))
        same(self.read('withdrawal'), dict(lock=row['lock'], revoked=True,
                                         handles_closed=True, unchanged=True, no_regrant=True))
        return row

    def common(self, side, op, body):
        if op == 'source_history':
            same(body, dict(batch=self.plan.batch))
            history = self.read('source_history')
            same(history['batch'], self.plan.batch)
            same(history['bound']['plan'], self.scope['plan'])
            same(history['bound']['tickets'], [asdict(t) for t in self.plan.tickets])
            return dict(history=history)
        if op == 'isolation':
            same(body, dict(side=side))
            return isolation(side, self.seed, self.read('isolation_'+side))
        if op == 'account':
            same(body, dict(entry=self.entry_id()))
            self.lock()
            self.receipt = self.account(True)
            return dict(receipt=self.receipt, complete=True)
        raise Stop("unexpected stage")

    def control(self, side, op, n, body):
        if op in ('source_history', 'isolation', 'account'):
            return self.common(side, op, body)
        if op == 'reserve':
            ref = self.site.custody.origin
            prior = list(self.site.custody.s.SEEDS)
            same(body, dict(projection=stamp(self.read('projection_event')), owner=ref.DECISION,
                            order=ref.ORDER, registration=ref.PLAN, prior=prior[:prior.index(self.seed)]))
            # Original ledger consumes the already issued right. No ticket minting.
            self.entry = stamp(self.site.reserve(self.scope, body['projection']))
            self.entry_id()
            row = self.read('reserved')
            same(row, dict(exclusive=True, current=True, prior_closed=True))
            return row
        archive = None
        if op == 'commit':
            archive = self.read('archived')
            same(archive, dict(archive=stamp(archive['archive']),
                               confirmation=stamp(archive['confirmation']),
                               sha256=digest(wire(self.receipt))))
            self.lock()
        stage_body(self.entry_id(), n, body, archive)
        if op == 'close':
            closed_row(self.entry, self.worker_pid(), self.read('exit'))
            self.lock()
        if op == 'commit':
            require(self.site.commit(self.scope, self.entry, archive) is True)
        return dict(current=True, exclusive=True)

    def observer(self, side, op, n, body):
        if op in ('source_history', 'isolation', 'account'):
            return self.common(side, op, body)
        if op == 'projection':
            same(body, self.site.proof)
            row = self.read('projection')
            same(row, dict(commitment=digest(wire(self.site.proof)), no_labels=True))
            return row
        if op == 'one_transfer':
            same(body, dict(entry=self.entry_id(), commitment=digest(wire(self.site.proof))))
            row = self.read('transfer')
            same(row, dict(seed=self.seed, exclusive=True, retained=True, unspent=True))
            return row
        if op == 'check_withdrawal':
            first = self.lock()
            pid = self.worker_pid()
            same(body, dict(first=first, pid=pid))
            closed_row(self.entry, pid, self.read('exit'))
            return dict(first=first['lock'], revoked=True, exit=0, unchanged=True)
        require(op == 'check_archive')
        same(body, dict(archive=stamp(self.read('archive_event'))))
        row = self.read('archive')
        same(row, dict(sha256=digest(wire(self.receipt)), durable=True, immutable=True))
        return row

    def vault(self, side, op, n, body):
        entry = self.entry_id()
        pid = self.worker_pid()
        if op == 'one_write_readback':
            same(body, dict(entry=entry, permit=stamp(self.read('put_event'))))
            # External custody enforces expiration, exclusion and failure revocation.
            row = self.site.lease(self.scope, entry, pid, body['permit'])
            same(row, dict(exclusive=True, empty=True, bounded=True))
            return row
        if op == 'withdraw_first':
            receipt = self.account(False)
            obj = one_read(self.read('readback'), entry, pid, receipt['output_sha256'])
            evidence = dict(entry=entry, identity=obj, receipt=receipt)
            same(body, evidence)
            require(self.site.exclude(self.scope, entry, pid, list(obj)) is True)
            excluded(self.read('exclusion'), entry, pid, obj)
            marker = self.move(op, independent=evidence, entry=entry, vault=self.site.vault_root)
            require(self.site.confirm_move(self.scope, obj, marker) is True)
            self.first = dict(entry=entry, object=digest(wire(obj)), receipt=digest(wire(receipt)))
            return dict(first=True, durable=True, revoked=True, handles_closed=True,
                        object=self.first['object'], receipt=self.first['receipt'])
        require(op == 'archive_once')
        first = self.lock()
        same(first, self.first)
        receipt = self.account(True)
        same(receipt, body['receipt'])
        tag = self.move(op, archive_root=self.site.archive_root,
                        control=self.read('control_account'), observer=self.read('observer_account'),
                        observed=self.read('exit'), first=first,
                        confirmation=stamp(self.read('withdrawal_confirmation')))
        same(tag, digest(wire(receipt)))
        require(self.site.confirm_archive(self.scope, tag) is True)
        return dict(sha256=tag, readback=True, durable=True, first=True)

    def move(self, op, **kwargs):
        return stamp(self.site.peer.vault(self.plan, self.seed, raw=self.raw,
                     peer_pid=self.ids[self.side].pid, operation=op, **kwargs))


def check_peer(desk, side, sock):
    site = desk.site
    pin = desk.ids[side]
    site.custody._peer(sock, pin)
    require(site.alive(desk.scope, side, pin) is True)


def packet_ok(raw, ancillary, flags):
    require(type(raw) is bytes and 0 < len(raw) <= 32768 and not ancillary and not flags)


def receive(desk, side, sockets):
    sock = sockets[side]
    check_peer(desk, side, sock)
    # A parent must remain reachable while a child is in service. A child can
    # finish after its last packet. The parent later proves the real exit.
    watched = [sock] if side == 'parent' else [sock, sockets['parent']]
    ready, _, bad = select.select(watched, [], watched, sock.gettimeout())
    require(ready == [sock] and not bad)
    raw, ancillary, flags, _ = sock.recvmsg(32769)
    packet_ok(raw, ancillary, flags)
    check_peer(desk, side, sock)
    return raw


def bind_side(stack, desk, side, sockets):
    site = desk.site
    pin, sock = site.attach(desk.scope, side)
    require(type(sock) is socket.socket)
    stack.callback(sock.close)
    require(type(pin) is site.custody.Peer and pin.uid == site.supervisor and
            all(type(v) is int and v > 0 for v in (pin.pid, pin.uid, pin.gid)))
    require(pin.pid not in {p.pid for p in site.peers.values()} and
            pin.pid not in {p.pid for p in desk.ids.values()})
    desk.ids[side] = pin
    sockets[side] = sock
    check_peer(desk, side, sock)


def session(stack, role, site, scope, ledger, binding):
    desk = Desk(role, site, scope, binding)
    dispatch = {'control': desk.control, 'observer': desk.observer, 'vault': desk.vault}[role]
    sockets, spent = {}, set()
    bind_side(stack, desk, 'parent', sockets)
    for side, op, n in events(role):
        if side not in sockets:
            bind_side(stack, desk, side, sockets)
        if side == 'child':
            check_peer(desk, 'parent', sockets['parent'])
        raw = receive(desk, side, sockets)
        key = digest(raw)
        ledger.add('received', dict(side=side, operation=op, request=key))
        body = decode(raw, role, op, desk.ids[side].pid, scope, spent)
        packet = json.loads(raw)
        # Consume before authorizing a file operation or dispatching vault().
        ledger.add('spent', packet['nonce'])
        require(site.active(scope, side, op, n, key) is True)
        check_peer(desk, side, sockets[side])
        desk.raw, desk.side = raw, side
        data = dispatch(side, op, n, body)
        event = ledger.add('observed', dict(request=key, result=data))
        if op == 'reserve':
            event = desk.entry
        result = dict(data, event=stamp(event))
        if op == 'withdraw_first':
            desk.first['lock'] = event
        reply = wire(dict(request=key, accepted=True, result=result))
        require(len(reply) <= 32768)
        ledger.add('bound', digest(reply))
        # The independent event collector binds the durable row before ACK.
        require(site.publish(scope, side, op, n, raw, reply, ledger.last) is True)
        check_peer(desk, side, sockets[side])
        if side == 'child':
            check_peer(desk, 'parent', sockets['parent'])
        require(sockets[side].send(reply) == len(reply))
    # Never treat EOF or sending the last packet as business acceptance.
    require(site.closed(scope) is True)
    ledger.add('closed', scope)


def serve(role, site):
    """Dedicated measured Linux process. No caller-supplied role credentials."""
    c = site.custody
    site.peer.run._linux()
    require(site.peer.s is c.s and site.role == role)
    c.check_roles(site.operator, site.supervisor, site.peers)
    me = site.peers[role]
    require(os.getuid() == os.geteuid() == me.uid and os.getgid() == os.getegid() == me.gid
            and os.getpid() == me.pid)
    plan, seed = site.plan, site.seed
    require(plan.profile == 'BOUND_DEV' and type(seed) is int and seed in c.s.SEEDS)
    ticket = plan.tickets[c.s.SEEDS.index(seed)]
    require(ticket.seed == seed)
    scope = c.s._scope(plan, ticket)
    binding = c._projection(seed, site.binding_bytes, ticket, plan.runtime, site.proof)
    # Before any connection the original authority authenticates this process,
    # pins images, roots and credentials, and arms an independent loss monitor.
    ledger = None
    try:
        require(site.arm(scope, me) is True)
        with ExitStack() as stack:
            ledger = Ledger(stack, site.journal_root, scope, role)
            try:
                session(stack, role, site, scope, ledger, binding)
            except BaseException as exc:
                ledger.add('hold', type(exc).__name__)
                raise
        require(site.finish(scope, ledger.last) is True)
    except BaseException:
        site.hold(scope)
        raise


def control(site):
    serve('control', site)


def observer(site):
    serve('observer', site)


def vault(site):
    serve('vault', site)


if __name__ == '__main__':
    # Only the original launcher can provide this in-process activation object.
    # No CLI, environment, local module search or credential-file fallback.
    try:
        activation = globals()['trusted_activation']
        {'control': control, 'observer': observer, 'vault': vault}[activation.role](activation)
    except BaseException:
        raise SystemExit(1) from None
