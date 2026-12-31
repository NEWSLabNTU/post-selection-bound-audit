"""CL812 / 30L. One 06 exchange in the authenticated scheduling parent."""
import hashlib
import math
import json
import os
import secrets
import sys
from threading import Lock
from types import ModuleType

PAIR = '4308a04f9eafdbb7c3a6d86d2e4e05d0a0a1207527682f44846db7176397dce3'
SEED = 20261006
N = 2915
FIELDS = (('center_gt_trajs', 0, 30, 0, 2), ('center_gt_trajs_mask', 0, 30))


def _need(flag):
    if not flag:
        raise ValueError('independent record mismatch')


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
                pid, ppid, software_owner, independent, limits, runtime, protected, reads, spools,
                desk):
    """K supplies only its pinned codec and seven-field software projection."""
    _need(type(pair) is bytes and hashlib.sha256(pair).hexdigest() == PAIR)
    k = ModuleType('pair30k')
    exec(compile(pair, 'pair30k.py', 'exec', dont_inherit=True), vars(k))
    review = k.review_pair(parent=parent, policy=policy, events=events, worker=worker,
        main=main, manager=manager, edge=edge, attachment=attachment, pid=pid, ppid=ppid,
        software_owner=software_owner, independent=independent, limits=limits,
        runtime=runtime, protected=protected, reads=reads, spools=spools)
    return _Flow(k, review, desk, pid, ppid)


class _Flow:
    def __init__(self, k, review, desk, pid, ppid):
        self.k, self.review = k, review
        self.codec, self.a = review._codec, review._desk._attach
        self.pid, self.ppid = pid, ppid
        self.serial, self.order, self.lock = 0, _order(), Lock()
        self.roots = review.parent_material()['protected']
        self.desk = desk
        self.control, self.observer = desk.independent['control'], desk.observer
        self.source = desk.pending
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
        # Schedule.identify has paired this kernel peer with the parent's
        # actual launch marker. Never obtain a PID from the packet payload.
        self.scope = self.a.keys(self.desk.scope, 'plan ticket')
        _pin(self.scope['plan'])
        ticket = self.a.keys(self.scope['ticket'], 'seed issue expected_sha256')
        self._same(ticket['seed'], SEED)
        _pin(ticket['expected_sha256'])
        self.child = _ids((self.pid, *self.desk.independent['child_ids']), 3)
        self._same(self.child[1:], (os.geteuid(), os.getegid()))
        self._same(self.ppid, os.getpid())
        self.sup = sys.modules['cg_supervisor_o']
        self.admin = self.sup.Root(*self.roots[0])
        self._same(self.sup._read(self.admin, str(SEED)+'.launched'),
                   self.a.wire(dict(scope=self.scope, pid=self.pid)))

    def _bound(self):
        # The second authenticated connection is opened by events.Channel
        # only after bound(). supervise06 separately checks isolation_child
        # on both original roles before fit and the release of the entry.
        self._same(sys.modules['cl812_limits30h']._STATE, (self.ppid, 'parent', self.roots))
        self.desk._active()

    def exchange(self, contact, payload):
        """0: software projection. 1: independent checks before any event.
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
            if name in self.openers:
                value = self.openers[name](*args)
            elif name == 'transfer':
                value = self._transfer(*args)
            elif name in ('consume', 'received'):
                # publish wakes the worker before the first frame. Only
                # received follows the source's advance to its next request.
                self._same(self.source.published[SEED], self.ready)
                if name == 'consume':
                    value = self._event(name, mark, args, self.summary)
                else:
                    value = self._event(name, mark, args,
                                        self.source.delivered == [(SEED, self.pid)])
            elif name == 'reserved':
                # holder witness/2928/reserved. Reopen the committed original
                # through CL812's admin root, never through the writer's buffer.
                self._same(args, [self.entry])
                value = self.sup._read(self.admin, str(SEED)+'.holder-reservation')
                record = self.a.decode(value)
                self.store = sys.modules['live_q2']._file_id(record['store'])
                self.event = self.a.sha(self.a.wire(dict(entry=self.entry,
                    request=self.holder_request_sha, store=self.store)))
                _need(value == self.a.wire(dict(request=self.holder_request_sha,
                    event=self.event, store=self.store, current=True, exclusive=True,
                    retained=True, prior_closed=True, single_use=True)))
            else:
                # Keep actual authority, holder and journal observations out of
                # the wire. Never derive a positive decision from its request.
                record = self.a.keys(self.observer.read(self.scope, f'{role}/{i}/{name}'), 'args value')
                self._same(record['args'], args)
                value = self._event(name, mark, args, record['value'])
            raw = self.codec.reply(payload, value)
            _need(len(raw) <= self.codec.LIMIT)
            if mark != 'RETURN':
                self.serial = i + 1
            return raw

    def _loaded(self, raw):
        expected = dict(json.loads(self.source.loaded), role='child', pid=self.pid, uid=self.child[1])
        return type(raw) is bytes and raw == (json.dumps(expected, ensure_ascii=True, sort_keys=True,
            separators=(',', ':'), allow_nan=False)+'\n').encode('ascii')

    def _origins(self, raw):
        expected = dict(json.loads(self.source.origins), role='child', pid=self.pid)
        return type(raw) is bytes and raw == self.a.wire(expected)

    def _inputs(self, seed):
        self._same(seed, SEED)
        approved, prepared, _ = self.source.handoff
        item = dict(plan=approved, binding_bytes=prepared[0][2], proof=self.desk.proof,
                    parent_ids=self.child[1:], lifetime=self.desk.independent['lifetime'],
                    receive_seconds=self.desk.receive_seconds, holder=self.desk.holder)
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

    def _transfer(self, address, entry):
        dest = self.a.keys(self.a.decode(address), 'batch seed issue pid plan_sha256 binding_sha256')
        target = dict(batch=self.batch, seed=SEED, issue=self.scope['ticket']['issue'],
                      pid=self.pid, plan_sha256=self.scope['plan'],
                      binding_sha256=self.receipt['binding_sha256'])
        self._same(dest, target)
        _need(_pin(entry) != '0'*64)
        # Schedule.relay already matched fit_entry. Use the actual durable
        # reservation and transfer observation from this same supervise06.
        reservation = self.a.decode(self.sup._read(self.admin, str(SEED)+'.custody2-reservation'))
        self._same(reservation['scope'], self.scope)
        self._same(reservation['value']['entry'], entry)
        self._same(self.desk.transfer_grant,
                   dict(seed=SEED, exclusive=True, retained=True, unspent=True))
        self._same(self.desk.worker_pid, self.pid)
        source = self.source
        _need(source.process.poll() is None and source.process.pid == source.peer[0])
        summary = source.summaries[0]
        self.ready = sys.modules['cl812_live_q2'].message(address, entry, summary,
                                                         self.proof, source.process.pid)
        root = self.desk.root
        _need(root in source.spools and root in self.review._desk._row['spools'])
        self.sup.Root(*root).checked()
        self.desk._active()
        # Only the admitted 06 exchange reaches this point. These are
        # per-delivery IPC secrets, never a development unlock.
        row = dict(ready=self.ready, summary=summary, source_pid=source.process.pid,
                   source_ids=source.peer[1:], root=root, token=secrets.token_hex(32),
                   key=secrets.token_bytes(32))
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
        # CL812's own view for the original holder. No unlock in this process.
        live = sys.modules['live_q2']
        request = live._request(
            self.a.wire(target), reservation['value']['entry'], self.desk.proof,
            self.binding, live._IMAGE[1])
        self.holder_request_sha = self.a.sha(request)
        self.desk.custody['holder_request'] = request
        return row

    def _event(self, name, mark, args, value):
        if name == 'consume':
            self._same(args, [self.address])
            _need(type(value) is bytes and value == self.summary)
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
            # journal/2932/whole_file is the original rewind witness. Only
            # its matched positive reply goes to schedule's groups handoff.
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
