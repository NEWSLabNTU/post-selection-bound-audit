"""Offline CL812 review only. No listener, credential, approval, spawn or event source.
Arguments are ordinary reviewed source bytes and inert local examples, never live inputs.
"""
import hashlib
from threading import Lock
from types import ModuleType

SEED = 20261006
PARENT = '630048c65ae5d76bf48e4a7df3536b280b91331622464e5e98435689d010633f'
POLICY = 'ae3f3b70f9c7c3e7dd23566eeddc1497a2aaa8bd1dbdcfd0b3dc95c37c4eeee8'
EVENTS = '3b2d0de94f107cf3e752c9b180b6682ede90cd7b5e1c9837939700f48bd2470e'
WORKER = '306d77ee1e4234a364ffaa7b3d70098dc53483d1570ced18dc208ad7db14916e'
MAIN = 'f9c9d0fe132a47ee517ed47372204886122d35319e5e18524a8a9e37c29e1fd7'
MANAGER = 'd076248ec3c65da8e38316acff337a0e21f79c0536b7d76403f128e09657d7ac'

# The seven wire values precede the local objects built by events.receive().
WIRE_INPUTS = 'plan parent_ids lifetime binding_bytes proof receive_seconds holder'
WIRE_TRANSFER = 'ready summary source_pid token key root source_ids'
LOCAL_INPUTS = WIRE_INPUTS + ' witness journal authority transfer'
# Describe the required producer and argument count without accepting any evidence.
PRODUCERS = {
    'packet': ('software', 0), 'attest_loaded': ('loader witness', 1),
    'attest_origins': ('origin witness', 1), 'inputs': ('independent controller', 1),
    'transfer': ('source publication and independent controller', 2),
    'consume': ('source witness', 1), 'received': ('source witness', 2),
    'confirm': ('authority', 3), 'projection': ('authority', 4),
    'same_shard': ('authority', 3), 'close_view': ('authority', 3),
    'reserved': ('holder witness', 1), 'delivered': ('holder witness', 2),
    'paired': ('holder witness', 3), 'admission': ('journal', 3),
    'same_store': ('journal', 1), 'whole_file': ('journal', 3),
    'mapping': ('journal', 3), 'same_reader': ('journal', 2),
    'begin': ('journal', 3), 'same_pair': ('journal', 5), 'complete': ('journal', 3),
    'key': ('journal', 2), 'closed': ('journal', 2), 'end': ('journal', 1),
    'journal': ('journal', 1)
}


def _need(ok):
    if not ok:
        raise ValueError('offline pair mismatch')


def _pin(raw, expected):
    _need(type(raw) is bytes and hashlib.sha256(raw).hexdigest() == expected)


def _ordinary_module(raw, pin, name):
    _pin(raw, pin)
    mod = ModuleType(name)
    exec(compile(raw, name + '.py', 'exec', dont_inherit=True), vars(mod))
    return mod


def review_pair(*, parent, policy, events, worker, main, manager, edge, attachment,
                pid, ppid, software_owner, independent, limits, runtime,
                protected, reads, spools):
    """Single local composition. The pinned worker and main are opaque, not executed."""
    for raw, pin in ((events, EVENTS), (worker, WORKER), (main, MAIN), (manager, MANAGER)):
        _pin(raw, pin)
    base = _ordinary_module(parent, PARENT, 'parent30k')
    codec = _ordinary_module(policy, POLICY, 'policy')
    desk = base.ReviewParent(edge=edge, attachment=attachment, pid=pid, ppid=ppid,
        software_owner=software_owner, independent=independent, limits=limits,
        runtime=runtime, protected=protected, reads=reads, spools=spools)
    desk.child_layout(LOCAL_INPUTS.split())
    return _Review(desk, codec, pid, ppid)


class _Review:
    """Only complete in-memory codec payloads. No transport and no successful event."""
    def __init__(self, desk, codec, pid, ppid):
        self._desk, self._codec = desk, codec
        self._ids = (pid, ppid)
        self._lock = Lock()
        self._stage = 'packet'

    def __reduce__(self):
        raise TypeError('local only')

    def parent_material(self):
        return self._desk.parent_material()

    def exchange(self, contact, payload):
        """0: software response then close. 1: route first event into Disabled.
        No method advances a refused session or emits a simulated authorisation.
        """
        with self._lock:
            prior, self._stage = self._stage, 'closed'
            _need(type(contact) is int and (prior, contact) in (('packet', 0), ('opener', 1)))
            _need(type(payload) is bytes and 0 < len(payload) <= self._codec.LIMIT)
            op, args = self._codec.parse_request(payload, *self._ids, contact)
            _need(op == ('packet' if contact == 0 else 'attest_loaded'))
            _need(len(args) == PRODUCERS[op][1])
            if contact == 0:
                packet = self._desk.packet(*self._ids, SEED)
                raw = self._codec.reply(payload, self._codec.software_only(packet))
                _need(len(raw) <= self._codec.LIMIT)
                self._stage = 'opener'
                return raw
            _need(type(args[0]) is bytes)
            ports = self._desk.open_events(*self._ids, SEED)
            ports['attest_loaded'](args[0])
            raise RuntimeError('events disabled')
