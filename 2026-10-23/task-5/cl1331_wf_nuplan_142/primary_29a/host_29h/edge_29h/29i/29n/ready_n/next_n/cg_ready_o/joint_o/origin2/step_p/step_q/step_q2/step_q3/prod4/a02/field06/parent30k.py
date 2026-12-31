"""CL812 / HOST_J. Local review of the two child ports and the separate parent port.

Only ordinary reviewed source bytes and offline software/policy examples belong
here. No service, transport, file reader, issuer, successful attestation or
launch path. The review handle belongs to this interpreter, never to spawn.
"""
from copy import deepcopy
from hashlib import sha256
from threading import Lock
from types import ModuleType

SEED = 20261006
EDGE = 'f14cf0bf434af11ed5b5391eeea7babef9ca853ede5dda5b241aa4eeaf900343'
LINK = '8543881d63c0d21531f94c3da3d2186025e26a555d429c686b6dddddb8b93002'
ATTACH = '45726123f524991cb93f6177a077436095ff00cea11cbca2f1f78158f13ad91c'
CHILD = 'plan parent_ids lifetime binding_bytes proof witness journal authority receive_seconds'
PARENT = ('loaded origins receive_offer approved prior_pins return_review '
          'accepted control observer child_ids lifetime grace max_bytes')


class Disabled(RuntimeError):
    """No real event is attached to this review object."""


def _need(ok):
    if not ok:
        raise ValueError('CL812 offline contract')


def _source(name, data, pin):
    # Only the three pinned, ordinary modules. The two submitted clients are
    # syntax inputs to link.prepare and are never imported by this module.
    _need(type(data) is bytes and sha256(data).hexdigest() == pin)
    mod = ModuleType(name)
    exec(compile(data, name + '.py', 'exec', dont_inherit=True), vars(mod))
    return mod


def prepare(*, link, edge, attachment, policy, events):
    """Use HOST_J directly. Both pairs are (ordinary_source_bytes, external_sha).
    Return a review candidate only. No render, auto-approval or dispatch.
    """
    assembler = _source('link', link, LINK)
    _need(type(edge) is bytes and type(attachment) is bytes)
    for pair in (policy, events):
        _need(type(pair) is tuple and len(pair) == 2 and
              type(pair[0]) is bytes and type(pair[1]) is str)
    return assembler.prepare(edge=edge, attachment=attachment, policy=policy, events=events)


def _ordinary(x):
    """Reject callbacks, descriptors and user-defined objects before copying."""
    if type(x) is dict:
        for k, value in x.items():
            _need(type(k) is str)
            _ordinary(value)
    elif type(x) is tuple:
        for value in x:
            _ordinary(value)
    else:
        _need(type(x) in (bytes, str, int))


def _roots(rows):
    _need(type(rows) is tuple)
    for row in rows:
        _need(type(row) is tuple and len(row) == 3 and type(row[0]) is str
              and all(type(x) is int and x > 0 for x in row[1:]))


def _disabled(port):
    def unavailable(*args, **kwargs):
        raise Disabled(port)
    return unavailable


class _Control:
    read = staticmethod(_disabled('control.read'))
    active = staticmethod(_disabled('control.active'))
    reserve = staticmethod(_disabled('control.reserve'))
    commit = staticmethod(_disabled('control.commit'))


class _Observer:
    read = staticmethod(_disabled('observer.read'))


class ReviewParent:
    """One local model of a child session. IDs are fixture values, never proof."""

    def __init__(self, *, edge, attachment, pid, ppid, software_owner, independent,
                 limits, runtime, protected, reads, spools):
        _need(type(pid) is int and type(ppid) is int and min(pid, ppid) > 1 and pid != ppid)
        self._who = (pid, ppid, SEED)
        self._host = _source('edge', edge, EDGE)
        self._attach = _source('attach30j', attachment, ATTACH)
        self._lock = Lock()
        self._stage = 'packet'
        self._parent_used = Lock()
        self._row = dict(software_owner=software_owner, independent=independent,
                         limits=limits, runtime=runtime, protected=protected,
                         reads=reads, spools=spools)
        _ordinary(self._row)
        for group in (protected, reads, spools):
            _roots(group)
        _need(len(protected) == 4)
        self._row = deepcopy(self._row)
        # Reuse the actual software and receipt checks. No operating system
        # policy checks or installed-tree reads are performed by edge.material.
        self._host.material(self._row)

    def __reduce__(self):
        raise TypeError('offline, no transfer')

    def _advance(self, expected, pid, ppid, seed):
        with self._lock:
            prior, self._stage = self._stage, 'closed'
            _need(prior == expected and all(type(n) is int for n in (pid, ppid, seed))
                  and (pid, ppid, seed) == self._who)
            if expected == 'packet':
                self._stage = 'opener'

    def packet(self, pid, ppid, seed):
        """Return the raw seven-field handoff for edge.enter -> edge.material."""
        self._advance('packet', pid, ppid, seed)
        return deepcopy(self._row)

    def open_events(self, pid, ppid, seed):
        """Counterpart of the delayed client, not a substitute for edge.guarded.
        edge.delayed owns the real guard and the sole child_events call.
        """
        self._advance('opener', pid, ppid, seed)
        return dict(attest_loaded=self.attest_loaded,
                    attest_origins=self.attest_origins, inputs=self.child_inputs)

    @staticmethod
    def attest_loaded(raw):
        raise Disabled('attest_loaded')

    @staticmethod
    def attest_origins(raw):
        raise Disabled('attest_origins')

    @staticmethod
    def child_inputs(seed):
        raise Disabled('child_inputs')

    def child_layout(self, names):
        """Check field names alone, never a live plan, stream, proof or client."""
        _need(type(names) in (tuple, list) and all(type(k) is str for k in names))
        _need(len(names) == len(set(names)))
        route = 'holder transfer' if 'holder' in names else 'provider take'
        self._host.fields(dict.fromkeys(names), CHILD + ' ' + route)
        return tuple((CHILD + ' ' + route).split())

    def parent_material(self):
        """Rebuild the six-field independent view without child read/spool grants."""
        packet = deepcopy(self._row)
        packet.update(reads=(), spools=())
        return self._host.material(packet)

    def parent_port(self, *, child_ids, lifetime, grace, max_bytes):
        """Bind the real parent_events factory to inert local slots only.
        No tickets, operator aliases, live callbacks or service can be injected.
        The returned opener is deliberately not invoked here.
        """
        _need(self._parent_used.acquire(False))
        _need(type(child_ids) is tuple and len(child_ids) == 2
              and all(type(v) is int and v > 0 for v in child_ids))
        _need(all(type(v) in (int, float) and 0 < v < float('inf')
                  for v in (lifetime, grace)) and type(max_bytes) is int and max_bytes > 0)
        # No fabricated plan or pins. An actual parent opener also requires
        # authenticated role state, an approved plan and three prior pins.
        params = dict(loaded=_disabled('parent.loaded'), origins=_disabled('parent.origins'),
                      receive_offer=_disabled('receive_offer'), approved=None, prior_pins=None,
                      return_review=_disabled('return_review'), accepted=_disabled('accepted'),
                      control=_Control(), observer=_Observer(), child_ids=child_ids,
                      lifetime=lifetime, grace=grace, max_bytes=max_bytes)
        return self._attach.parent_events(**self._host.fields(params, PARENT))
