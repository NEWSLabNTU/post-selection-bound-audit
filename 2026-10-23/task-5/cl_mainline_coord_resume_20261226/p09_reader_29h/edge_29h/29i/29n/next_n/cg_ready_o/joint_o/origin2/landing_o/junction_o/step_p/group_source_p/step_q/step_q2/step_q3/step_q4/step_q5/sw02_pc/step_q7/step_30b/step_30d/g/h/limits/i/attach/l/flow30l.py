"""CL812 / 30L. Offline review of HOST_K payloads. No endpoint or positive evidence source."""
import hashlib
import math
import json
from threading import Lock
from types import ModuleType

PAIR = 'e2c29720738810a85851a500c59e35b7c2a41217b2d6044ef5d4ef1a0f62e1e5'
SEED = 20261006
N = 2915
FIELDS = (('center_gt_trajs', 0, 30, 0, 2), ('center_gt_trajs_mask', 0, 30))


def _need(flag):
    if not flag:
        raise ValueError('offline record mismatch')


def _pin(s):
    _need(type(s) is str and len(s) == 64 and all(c in '0123456789abcdef' for c in s))
    return s


def _ids(row, size):
    _need(type(row) is tuple and len(row) == size and all(type(i) is int and i > 0 for i in row))
    return row


def _request(codec, payload, pid, ppid, serial, name, arity):
    _need(type(payload) is bytes and 0 < len(payload) <= codec.LIMIT)
    op, args = codec.parse_request(payload, pid, ppid, serial)
    _need(op == name and len(args) == arity)
    return args


def _order():
    """Contact 1. Transfer follows the parent reservation, not the later DEV admit."""
    yield 'attest_loaded', None
    yield 'attest_origins', None
    yield 'inputs', None
    yield 'transfer', None
    yield 'consume', None
    yield 'received', None
    yield 'confirm', 'RESERVED_BEFORE_INPUTS'
    yield 'projection', None
    for pos in range(N):
        yield 'same_shard', pos
    yield 'close_view', None
    yield 'confirm', 'PROJECTION_VERIFIED'
    yield 'confirm', 'START'
    yield 'confirm', 'RESERVED_BEFORE_DEV'
    for op in ('reserved', 'admission', 'delivered', 'same_store', 'whole_file', 'paired', 'mapping'):
        yield op, None
    yield 'confirm', 'OPEN_ONCE'
    yield 'same_reader', None
    for n in range(1, N + 1):
        yield 'confirm', 'FETCH'
        for op in ('begin', 'same_pair', 'complete', 'key'):
            yield op, n
    yield 'closed', None
    yield 'same_store', None
    yield 'confirm', 'CLOSED'
    yield 'end', None
    yield 'journal', None
    yield 'confirm', 'BEFORE_PRIVATE_WRITE'
    yield 'confirm', 'RETURN'


def review_flow(*, pair, parent, policy, events, worker, main, manager, edge, attachment,
                pid, ppid, software_owner, independent, limits, runtime, protected, reads, spools):
    """Same pinned software and inert fixture arguments as review_pair, plus its source bytes."""
    _need(type(pair) is bytes and hashlib.sha256(pair).hexdigest() == PAIR)
    k = ModuleType('pair30k')
    exec(compile(pair, 'pair30k.py', 'exec', dont_inherit=True), vars(k))
    review = k.review_pair(parent=parent, policy=policy, events=events, worker=worker,
        main=main, manager=manager, edge=edge, attachment=attachment, pid=pid, ppid=ppid,
        software_owner=software_owner, independent=independent, limits=limits,
        runtime=runtime, protected=protected, reads=reads, spools=spools)
    base = k._ordinary_module(parent, k.PARENT, 'parent30k')
    return _Flow(k, review, base, pid, ppid)


class _Flow:
    def __init__(self, k, review, base, pid, ppid):
        self.k, self.review = k, review
        self.codec, self.a = review._codec, review._desk._attach
        self.pid, self.ppid = pid, ppid
        self.serial, self.order, self.lock = 0, _order(), Lock()
        self.roots = review.parent_material()['protected']
        # Both are ORIGINAL closed review ports. No injected reader, fixture grant or switch.
        self.control, self.observer = base._Control(), base._Observer()
        self.scope = None
        self.keys = []
        self.openers = self.a._events(self._loaded, self._origins, self._inputs)

    def __reduce__(self):
        raise TypeError('local only')

    def parent_material(self):
        return self.review.parent_material()

    def close(self):
        with self.lock:
            self.serial = None

    def _same(self, left, right):
        pack = self.codec.pack
        _need(self.codec.wire(pack(left)) == self.codec.wire(pack(right)))

    def _spawn(self):
        # The launch read has no client-supplied lookup key. It must be bound
        # to this review by the independent supervisor outside the wire codec.
        launch = self.a.keys(self.observer.read(None, 'spawn'), 'scope child parent')
        self.scope = self.a.keys(launch['scope'], 'plan ticket')
        _pin(self.scope['plan'])
        ticket = self.a.keys(self.scope['ticket'], 'seed issue expected_sha256')
        self._same(ticket['seed'], SEED)
        _pin(ticket['expected_sha256'])
        self.child = _ids(launch['child'], 3)
        self._same(self.child[0], self.pid)
        self._same(launch['parent'], (self.ppid, *self.child[1:]))

    def _bound(self):
        # Requires a separate pre-handshake observation. Never consume the later
        # worker_pid or the original one-shot parent isolation records here.
        row = self.a.keys(self.observer.read(self.scope, 'pre_handshake'),
                          'child parent protected confined active')
        child = _ids(row['child'], 3)
        self._same(child[0], self.pid)
        self._same(row['parent'], (self.ppid, *child[1:]))
        self._same(row['protected'], self.roots)
        _need(row['confined'] is True and row['active'] is True)
        self._same(child, self.child)
        expected = dict(isolated=True, private_channels=True, prior_complete=True,
                        active=True, permitted=[SEED], no_inheritance=True)
        for source in (self.control, self.observer):
            self._same(source.read(self.scope, 'pre_handshake_isolation'), expected)

    def exchange(self, contact, payload):
        """0: offline software projection. 1: independent checks before any event.
        No contact proves peer identity. A host must authenticate separately.
        """
        with self.lock:
            i, self.serial = self.serial, None
            _need(i is not None and type(contact) is int and contact == int(i != 0))
            if not i:
                # K rechecks the bound IDs, software_only, edge.material and frame limit.
                reply = self.review.exchange(0, payload)
                self._spawn()  # never release even software on self-reported identity
                self.serial = 1
                return reply
            if i == 1:
                self._bound()
            name, mark = next(self.order)
            role, arity = self.k.PRODUCERS[name]
            args = _request(self.codec, payload, self.pid, self.ppid, i, name, arity)
            # Original read(scope, name) convention. A separate observation per
            # serial is required, never query by child arguments or copy a child claim.
            record = self.a.keys(self.observer.read(self.scope, f'{role}/{i}/{name}'), 'args value')
            self._same(record['args'], args)
            self.observed = record['value']
            try:
                if name in self.openers:
                    value = self.openers[name](*args)
                else:
                    value = self._event(name, mark, args, self.observed)
            finally:
                del self.observed
            raw = self.codec.reply(payload, value)
            _need(len(raw) <= self.codec.LIMIT)
            if mark != 'RETURN':
                self.serial = i + 1
            return raw

    def _loaded(self, raw):
        _need(type(raw) is bytes and raw and self.observed is True)
        return self.observed

    def _origins(self, raw):
        _need(type(raw) is bytes and raw and self.observed is True)
        return self.observed

    def _inputs(self, seed):
        self._same(seed, SEED)
        item = self.a.keys(self.observed, self.k.WIRE_INPUTS)
        plan = self.a.decode(item['plan'])
        ticket = plan['tickets'][0]
        self._same(tuple(t['seed'] for t in plan['tickets']), (SEED, SEED+1, SEED+2))
        _need(plan['profile'] == 'BOUND_DEV' and plan['runtime'] == self.review._desk._row['runtime'])
        _need(self.a.sha(item['binding_bytes']) == ticket['expected_sha256'])
        self._same(item['parent_ids'], self.child[1:])
        endpoint, peer, deadline, cap = item['holder']
        _need(type(item['holder']) is tuple and type(endpoint) is bytes and endpoint.startswith(b'\0'))
        _need(_ids(peer, 3)[0] not in (self.pid, self.ppid) and type(cap) is int and cap > 0)
        for x in (deadline, item['receive_seconds'], item['lifetime']):
            _need(type(x) in (int, float) and math.isfinite(x) and x > 0)
        self._same(self.scope, dict(plan=self.a.sha(item['plan']), ticket=ticket))
        self.proof = self.a.keys(item['proof'], 'generation basis keys pins receipt')
        for field in ('generation', 'basis', 'keys', 'receipt'):
            _pin(self.proof[field])
        for pin in self.a.keys(self.proof['pins'], 'roster columns projection').values():
            _pin(pin)
        self.receipt = dict(seed=seed, generation=self.proof['generation'],
                            binding_sha256=ticket['expected_sha256'])
        self.binding = json.loads(item['binding_bytes'])
        self._same([self.binding['seed'], self.binding['windows'], self.binding['profile'],
                    self.binding['common']['runtime']], [SEED, N, 'BOUND_DEV', plan['runtime']])
        for name, root in zip(('admin','private'), self.roots):
            self._same(plan[name], dict(path=root[0], device=root[1], inode=root[2]))
        self.batch = plan['batch']
        return item

    def _transfer(self, address, entry, value):
        dest = self.a.keys(self.a.decode(address), 'batch seed issue pid plan_sha256 binding_sha256')
        self._same(dest, dict(batch=self.batch, seed=SEED, issue=self.scope['ticket']['issue'],
            pid=self.pid, plan_sha256=self.scope['plan'], binding_sha256=self.receipt['binding_sha256']))
        _need(_pin(entry) != '0'*64)
        row = self.a.keys(value, self.k.WIRE_TRANSFER)
        pid = row['source_pid']
        _need(type(pid) is int and pid > 0 and pid not in (self.pid, self.ppid))
        _ids(row['source_ids'], 2)
        _need(type(row['key']) is bytes and row['key'] and type(row['root']) is tuple)
        _need(row['root'] in self.review._desk._row['spools'] and row['root'] not in self.roots)
        summary = self.a.decode(row['summary'])
        p = self.proof
        self._same(summary, dict(seed=SEED, source=p['basis'], generation=p['generation'],
            pins=p['pins'], keys_sha256=p['keys'], windows=N, manifest=_pin(summary['manifest'])))
        _need(row['ready'] == self.a.wire(dict(address=dest, entry=entry, source_pid=pid,
            summary_sha256=self.a.sha(row['summary']), proof_sha256=self.a.sha(self.a.wire(p)))))
        self.address, self.summary, self.entry = address, row['summary'], entry
        return row

    def _event(self, name, mark, args, value):
        if name == 'transfer':
            return self._transfer(*args, value)
        if name == 'consume':
            self._same(args, [self.address])
            _need(type(value) is bytes and value == self.summary)
            return value
        if name == 'reserved':
            self._same(args, [self.entry])
            _need(type(value) is bytes)
            record = self.a.decode(value)
            self.event = _pin(record['event'])
            self.store = tuple(record['store'])
            _need(len(self.store) == 5 and all(type(n) is int for n in self.store)
                  and self.store[0] >= 0 and min(self.store[1:3]) > 0)
            _need(value == self.a.wire(dict(request=_pin(record['request']), event=self.event,
                store=self.store, current=True, exclusive=True, retained=True,
                prior_closed=True, single_use=True)))
            return value
        if name == 'journal':
            self._same(args, [self.receipt])
            row = self.a.keys(value, 'scope activations h5_checks attempts completed closed generation')
            self._same(row['scope'], self.receipt)
            self._same([row['activations'], row['h5_checks'], row['closed']], [1, 1, True])
            for k, expected in (('attempts', self.keys), ('completed', self.keys),
                                ('generation', self.store)):
                _need(type(row[k]) in (tuple, list))
                self._same(tuple(row[k]), tuple(expected))
            return row
        _need(value is True)
        if name == 'received':
            self._same(args, [self.address, self.summary])
        elif name == 'confirm':
            phase, envelope, generation = args
            _need(phase == mark and generation == self.receipt['generation'])
            if phase == 'RESERVED_BEFORE_INPUTS':
                _need(type(envelope) is bytes and envelope)
                env = json.loads(envelope)
                self._same([env[k] for k in ('seed','profile','binding_sha256','basis','runtime',
                                              'authorization','reservation','prior')],
                           [SEED, 'BOUND_DEV', self.receipt['binding_sha256'], self.proof['basis'],
                            self.binding['common']['runtime'], self.binding['system']['authorization'],
                            self.binding['system']['reservation'], []])
                self.registration = _pin(env['registration'])
                self.envelope = envelope
            _need(envelope == self.envelope)
        elif name == 'projection':
            self._same(args, [self.receipt, self.proof['basis'], self.a.wire(self.proof['pins']),
                              self.proof['keys']])
        elif name == 'same_shard':
            generation, key, seal = args
            _need(generation == self.receipt['generation'] and type(key) is str and key
                  and mark == len(self.keys) and key not in self.keys)
            _pin(seal)
            self.keys.append(key)
        elif name == 'close_view':
            self._same(args, [self.receipt['generation'], N, True])
            _need(len(self.keys) == N and self.a.sha(self.a.wire(self.keys)) == self.proof['keys'])
        elif name == 'admission':
            self._same(args, [self.receipt, dict(split='dev', purpose='scoring', unlocked=True,
                        registration_sha256=self.registration), FIELDS])
        elif name == 'delivered':
            self._same(args, [self.event, self.store])
        elif name == 'same_store':
            self._same(args, [self.store])
        elif name == 'whole_file':
            self._same(args, [self.store, self.store[2], self.binding['common']['dev_store']])
        elif name == 'paired':
            self._same(args, [self.event, self.store, self.binding['common']['group_map']])
            self.group = args[2]
        elif name == 'mapping':
            self._same(args, [self.group, _pin(args[1]), self.proof['keys']])
        elif name == 'same_reader':
            self._same(args, [self.store, FIELDS])
        elif name in ('begin', 'complete', 'same_pair', 'key'):
            expected = [mark, self.keys[mark-1]]
            if name == 'same_pair':
                expected.extend((_pin(args[2]), self.store))
            if name != 'key':
                expected.append(FIELDS)
            self._same(args, expected)
        elif name == 'closed':
            self._same(args, [N, True])
        elif name == 'end':
            self._same(args, [self.receipt])
        else:
            raise ValueError('unknown operation')
        return value
