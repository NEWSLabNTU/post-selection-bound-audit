"""P09 read side only. No discovery, signing, issuing, occupation or replay.

The independent custodian injects one already-authenticated Activation, the
actual reader principal and its own live, zero-argument snapshot accessor.
These are trust inputs, never assembled from the writer or a stored object.
The custodian enforces one activation, stage progression, fresh revocation,
clock integrity and exclusive immutable storage through the entire lookup.
This adapter checks the projection, not the provenance of Python objects.
"""
from dataclasses import asdict, dataclass
from pathlib import Path
from time import time_ns

from file29 import KINDS, pack, require
from reader_edge29h import Permit
import service_link as service


@dataclass(frozen=True)
class Activation:
    reference: str
    binding: service.Binding
    directory: Path
    device: int
    inode: int
    start_ns: int
    end_ns: int


@dataclass(frozen=True)
class Snapshot:
    activation: Activation
    purpose: str
    authorized: bool
    revoked: bool


def _text(value):
    return type(value) is str and bool(value.strip())


def _pin(a, principal):
    require(type(a) is Activation and _text(a.reference), 'activation')
    require(type(a.start_ns) is int and type(a.end_ns) is int
            and a.start_ns < a.end_ns, 'interval')
    require(type(a.directory) is type(Path()) and a.directory.is_absolute()
            and type(a.device) is int and type(a.inode) is int
            and a.inode != 0, 'registered directory')
    b = a.binding
    require(type(b) is service.Binding and type(b.generation) is int, 'generation')
    require(all(_text(x) for x in (b.domain, b.batch, b.package, b.keys, b.day,
                                    b.writer_id, b.reader_id, principal))
            and b.domain == service.DOMAIN and b.reader_id == principal
            and b.writer_id != principal, 'identity')
    for rows in (b.systems, b.software, b.external):
        require(type(rows) is tuple and rows and all(
            type(r) is tuple and len(r) == 2 and _text(r[1]) for r in rows), 'versions')
    require(all(type(k) is int for k, _ in b.systems)
            and tuple(k for k, _ in b.systems) == service.SYSTEMS, 'systems')
    require(all(_text(k) for k, _ in b.software + b.external)
            and tuple(k for k, _ in b.external) == service.EXTERNAL, 'components')
    return (a.reference, pack(asdict(b)), str(a.directory), a.device, a.inode,
            a.start_ns, a.end_ns)


class Registry:
    """Per-activation, serial Reader.lookup adapter. Never caches authorization."""
    def __init__(self, principal, activation, source, *, clock=time_ns):
        require(callable(source) and callable(clock), 'independent source')
        self._pin = _pin(activation, principal)
        self._principal = principal
        self._source = source
        self._clock = clock
        self._purpose = None

    def _read(self):
        s = self._source()
        require(type(s) is Snapshot and s.authorized is True and s.revoked is False,
                'no live permission')
        require(type(s.purpose) is str and s.purpose in KINDS
                and s.purpose in service.PURPOSES, 'purpose')
        a = s.activation
        require(_pin(a, self._principal) == self._pin, 'activation changed')
        now = self._clock()
        require(type(now) is int and a.start_ns <= now < a.end_ns, 'inactive')
        return s

    def current(self):
        self._purpose = None
        s = self._read()
        a = s.activation
        self._purpose = s.purpose
        return Permit(a.binding, s.purpose, a.directory, a.device, a.inode, s.authorized)

    def locate(self):
        s = self._read()
        require(self._purpose == s.purpose, 'unbound location')
        return s.activation.directory
