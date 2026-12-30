"""No CLI, remote invocation, issuer, secrets, or real-channel default.
The desk is outside the worker. The worker gets only the authenticated RPC surface.
The desk and captured streams must remain in original custody.
"""
import hashlib
import hmac
import os
from pathlib import Path
import socket
import sys
from datetime import datetime

LIB = Path(__file__).resolve().parent.parent / 'speed_remaining_pc_1228'
FROZEN = {
    'admin27': '1ea1cfed1553013186a514fb47da45eed843fb59852907a2f2f57578fa3afc92',
    'custody28': '7deb979f16d0dc71e79026e59c5919255facd6f3d7a122bf3aef9e33609e1f4f',
    'peer28': '64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d',
    'office28': 'c60acf4c748a4835b95e4b062e8ce27beb94ba481d2987c9545b5df1c654c1f7',
}
for name, pin in FROZEN.items():
    f = LIB / (name + '.py')
    if (name in sys.modules or f.resolve(strict=True) != f
            or hashlib.sha256(f.read_bytes()).hexdigest() != pin):
        raise ImportError('origin')
sys.path.insert(0, str(LIB))
try:
    from admin27 import demand, digest, parse, zero, H, admin_bytes
    from custody28 import Holder, j, s, CODE, allowed, run
    from office28 import Office
    from peer28 import wire, ROLES, SEEDS, deposit
finally:
    sys.path.pop(0)
for name in FROZEN:
    if Path(sys.modules[name].__file__).resolve() != LIB / (name + '.py'):
        raise ImportError('binding')

ORIGINAL = '72a576520888561346af62fcd15aedd1173d05dcd0e6a58387ad3f96a18a0d62'
PORT = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
CHANNELS = ('schedule', 'ledger', 'ownership', 'review', 'primary', 'receiver')
PAIR = ('CHECK_20261006_01.json', 'HANDED_20261006.json')


class Channels:
    """Trusted supervisor only. Keys provisioned out-of-band by distinct issuers.
    A MAC protects an exchange. It does not attest who controls the endpoints.
    No worker-supplied configuration or unsigned fallback.
    """
    def __init__(self, anchors, exchange):
        demand(set(anchors) == set(CHANNELS) and
               all(type(b) is bytes and len(b) >= 32 for b in anchors.values()) and
               len(set(anchors.values())) == len(CHANNELS), 'isolation')
        self._keys = dict(anchors)
        self._exchange = exchange

    def ask(self, who, ticket, op, *items):
        query = wire(['front-v1', who, ticket, op, list(items), os.urandom(32).hex()])
        raw, tag = self._exchange(who, query)
        demand(type(raw) is bytes and type(tag) is bytes and
               hmac.compare_digest(tag, hmac.digest(self._keys[who], query+b'\0'+raw, 'sha256')),
               'channel')
        value = parse(raw)
        demand(wire(value) == raw, 'canonical')
        return value


class Desk(Office):
    """No worker can call finish, inspect reference replies, or supply trust anchors.
    Hold the lease and one exclusive sink for the entire operation, including failure.
    """
    def __init__(self, base, chan, ticket, request_pin, *, test_check=None):
        demand(digest(ticket) and digest(request_pin), 'assignment')
        self.chan, self.request = chan, request_pin
        self.test = test_check is not None
        self.check = test_check if self.test else ORIGINAL
        demand(digest(self.check), 'planted-source')
        a = chan.ask('schedule', ticket, 'assignment', j.SCOPE, request_pin, PORT)
        demand(a['ticket'] == ticket and a['request_pin'] == request_pin and
               a['wrapper'] == PORT and a['lab_only'] is self.test and
               a['host'] == ('PC-only' if self.test else '10.4.42.241') and
               a['scope'] == j.SCOPE and a['code'] == list(CODE), 'assignment')
        demand(len(set(a['review_pins'])) == len(ROLES) == len(a['review_pins'])
               and all(map(digest, a['review_pins'])) and digest(a['primary_pin']), 'reviewers')
        self.bind = H(wire(a))
        super().__init__(base, a, self.fresh, self.evidence, self.reference)

    def fresh(self, ticket):
        demand(ticket == self.t, 'wrong-slot')
        return self.chan.ask('schedule', ticket, 'status', self.bind)

    def evidence(self, role):
        if role == 'main-reference':
            point = self.chan.ask('primary', self.t, 'joint-S', self.bind, self.a['primary_pin'])
            demand(H(wire(point)) == self.a['primary_pin'], 'main-binding')
            return point
        k = ROLES.index(role)
        # The ledger and custodian must already have separate records. The second
        # endpoint never receives proposed paths, handoff contents, or a new pin.
        body = self.chan.ask('ledger', self.t, 'batch', self.bind, role)
        demand(body['role'] == role and body['root'] == s.ROOTS[k] and
               H(wire(body)) == self.a['body_pins'][k], 'batch-identity')
        if k == 0:
            demand(body['admin'][PAIR[0]] == self.check, 'historical-check')
        owner = self.chan.ask('ownership', self.t, 'members', self.bind, role)
        seeds = SEEDS if k == 2 else SEEDS[:1]
        hands = {str(n):body['admin']['HANDED_%d.json' % n] for n in seeds}
        identity = [role, body['root'], body['release'], body['parent']['index'], hands]
        demand(wire(owner['identity']) == wire(identity) and
               owner['members'] == self.a['location_pins'][role] and
               set(owner['locations']) == set(owner['members']) <= set(hands), 'custodian')
        return body, owner['locations']

    def reference(self, role, ticket, case):
        demand(ticket == self.t and case == self.a['case_pins'][ROLES.index(role)], 'review-key')
        # Independent expected values cannot be filled from a submitted summary.
        return self.chan.ask('review', ticket, 'contrast', self.bind, role, case)

    def _finish(self, wrapper_rc, meta_raw, index_row, stdout, stderr, echo, errors, script):
        """Called once by the protected receiver after blocking return. Input is the
        actual unique appended row and the original port metadata, never exit claims
        from the producer. Receiver evidence comes from an independent observer.
        """
        demand(self.phase != 'closed' and hasattr(self, 'place'), 'terminal')
        # Role changes and retries are terminal even if the observer is unavailable.
        prior = self.phase
        self.phase = 'closed'
        for name, data in [('port.meta', meta_raw), ('port.index', index_row)]:
            deposit(self.place/name, data)
        m = {}
        ok, peak, evidence = False, 0, None
        reason = 'unverified'
        try:
            m0, idx = parse(meta_raw), parse(index_row)
            demand(type(m0) is dict, 'meta')
            m = m0
            evidence = self.chan.ask('receiver', self.t, 'completion', self.bind)
            n = m['n']
            demand((n == 'PC-slot' if self.test else type(n) is int and n > 0), 'slot')
            demand(set(m) == {'n','host','start','end','rc','request_sha256',
                              'stdout_sha256','stderr_sha256'} and wire(m) == wire(idx) and
                   m['request_sha256'] == self.request and m['host'] == self.a['host'], 'port')
            start, end = (datetime.fromisoformat(m[q]) for q in ('start','end'))
            demand(start.utcoffset() is not None and end.utcoffset() is not None
                   and start <= end, 'clock')
            peak = evidence['peak']
            demand(type(peak) is int and peak > 0 and
                   wire(evidence['binding']) == wire([self.t, self.request, PORT, n, H(meta_raw),
                       H(index_row), len(stdout), H(stdout), len(stderr), H(stderr), wrapper_rc,
                       self.peer.done]), 'receipt')
            live = allowed(self.t, self)
            demand(live['begin'] <= start.timestamp() <= end.timestamp() < live['end'], 'interval')
            demand(H(script.replace(b'\r\n', b'\n')) == self.request and errors == ''
                   and echo == stdout.decode('utf8', 'replace') +
                   '\n[ssh_log] #%s host=%s rc=%s\n' % (n, m['host'], m['rc']), 'echo')
            demand(zero(wrapper_rc), 'wrapper')
            ok, reason = True, 'bound' if zero(m['rc']) else 'downstream'
        except Exception as exc:
            if isinstance(exc, ValueError) and str(exc) in {
                    'receipt', 'revoked', 'slot', 'clock', 'port', 'interval', 'channel',
                    'echo', 'wrapper', 'capacity', 'meta'}:
                reason = str(exc)
            # Raw streams must be retained on a missing proof, timeout or truncation.
            ok = False
        proof = dict(ticket=self.t, rc=m.get('rc'), wrapper_rc=wrapper_rc,
                     out=m.get('stdout_sha256'), err=m.get('stderr_sha256'),
                     completed=ok, peak_recorded=ok, peak_bytes=peak, reason=reason,
                     observer=H(wire(evidence)), original=H(meta_raw), index=H(index_row))
        self.phase = prior
        return super().close(m.get('rc'), stdout, stderr, proof)

    def close(self, *args, **kwargs):
        raise ValueError('use-protected-receiver')


class PairStorage:
    """Read CHECK then HANDED once, under the original consume guard. Only the two
    pending byte objects are available to the pending projection. Never reopen them.
    """
    def __init__(self, holder, backend):
        self.h = holder
        self.backend = backend
        self.pending = {}
        self.retired = False

    def first(self, body):
        h = self.h
        demand(not self.retired and not self.pending and not h.q and h.k == 0, 'pair-order')
        self.retired = True
        demand(body['root'] == s.ROOTS[0] and body['role'] == ROLES[0] and
               H(wire(body)) == h.a['body_pins'][0], 'pair-role')
        for fn in PAIR:
            path = s.ROOTS[0] + '/admin/' + fn
            key = ('admin', ROLES[0], fn)
            pin = body['admin'][fn]
            demand(digest(pin), 'pair-pin')
            if fn == PAIR[0] and not h.is_test:
                demand(pin == ORIGINAL, 'historical-check')
            item = (key, path, pin)
            h.q.append(item)
            if h.is_test:
                b = self.backend.take(h.ticket, key, path, pin)
            else:
                uid = h.consume(h.ticket, key, path, pin)
                b = admin_bytes(path, uid)
            demand(type(b) is bytes and 0 < len(b) <= 2097152 and H(b) == pin,
                   'first-check' if fn == PAIR[0] else 'first-hand')
            self.pending[item] = b

    def take(self, ticket, key, path, pin):
        if key[0:2] == ('admin', 'planted') and key[2] in PAIR:
            h = self.h
            item = (key, path, pin)
            demand(ticket == h.ticket and h.phase == 'identity' and path in h.used and
                   item in self.pending and h.q and h.q.popleft() == item, 'buffer')
            allowed(ticket, h.auth)
            return self.pending.pop(item)
        demand(not (key[0] != 'admin' and self.pending), 'unfinished-pair')
        return self.backend.take(ticket, key, path, pin)


class BatchLink:
    """Wrap exactly the admitted role opening, inside the worker."""
    def __init__(self, authority, worker):
        self.authority, self.worker = authority, worker

    def claim(self, scope, code):
        return self.authority.claim(scope, code)

    def status(self, ticket):
        return self.authority.status(ticket)

    def open_role(self, ticket, role, acks):
        body, loc = self.authority.open_role(ticket, role, acks)
        if role == ROLES[0]:
            self.worker.io.first(body)
        return body, loc

    def primary(self, ticket, acks):
        return self.authority.primary(ticket, acks)


class FrontHolder(Holder):
    def __init__(self, authority, reviewer, storage=None):
        self.is_test = storage is not None
        super().__init__(BatchLink(authority, self), reviewer, storage)

    def acquire(self, scope, code):
        if not self.is_test:
            demand(os.name == 'posix' and socket.gethostname() == 'newslab-server-241'
                   and os.getuid() == 1000090, 'origin-host')
        lease = super().acquire(scope, code)
        demand(self.a['lab_only'] is self.is_test, 'mode')
        self.io = PairStorage(self, self.io)
        return lease

    def admin(self, ticket, role):
        try:
            raw = super().admin(ticket, role)
            demand(not self.io.pending, 'unconsumed')
            return raw
        except Exception:
            self.phase = 'retired'
            raise
        finally:
            self.io.pending.clear()


def in_domain(authority_proxy, review_proxy):
    """Candidate function for a separately admitted original-domain foreground.
    No terminal authority or local signing key is given to the producer.
    """
    return run(FrontHolder(authority_proxy, review_proxy))


class Capture:
    """One original Route.write_bytes sink. No console or ordinary log copy."""
    def __init__(self):
        self.value = None

    def write_bytes(self, raw):
        demand(self.value is None and type(raw) is bytes, 'stream')
        self.value = raw
        return len(raw)


class Foreground:
    """The protected side passes streams to the original Route and captures echo
    privately. No command, log search, reserved number, or authority is issued here.
    """
    def __init__(self, desk):
        self.desk = desk
        self.streams = {'stdout.txt': Capture(), 'stderr.txt': Capture()}
        self.used = False

    def returned(self, wrapper_rc, meta, index_row, echo, errors, request):
        demand(not self.used, 'terminal')
        self.used = True
        out, err = [s.value for s in self.streams.values()]
        if out is None or err is None:
            errors = 'missing-stream'
        return self.desk._finish(wrapper_rc, meta, index_row, out or b'', err or b'',
                                 echo, errors, request)
