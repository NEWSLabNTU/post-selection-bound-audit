"""One P09 reader activation. Load only inside the independent custodian.

take_once() transfers an existing authenticated reader activation exactly once.
source() is the custodian's live Snapshot accessor. Grant each successor only
after the prior parent comparison. confirmed() is the custodian's projection
of the completed parent return: (activation reference, original receipt dict).
These zero-argument callbacks are bound to the same issue by the custodian.
Only expose identity and lookup to the caller. Keep finish on the trusted side.
"""
from dataclasses import dataclass
from threading import Lock
from time import time_ns
from typing import Callable

from file29 import KINDS, require
from reader_edge29h import Reader
from registry29i import Registry
import service_link


# This reader process keeps spent references, including failed attempts.
# The custodian owns the durable cross-process exclusion.
_spent = set()
_claim_lock = Lock()


@dataclass(frozen=True)
class ReaderPort:
    identity: str
    lookup: Callable


class _Session:
    def __init__(self, reader, reference, confirmed, receipt_type):
        self._reader = reader
        self._reference = reference
        self._confirmed = confirmed
        self._receipt_type = receipt_type
        self._observed = {}
        self._closed = False
        self._lock = Lock()

    def lookup(self, auth, kind):
        # Concurrent calls cannot queue up to consume a later purpose.
        require(self._lock.acquire(blocking=False), 'reader busy')
        try:
            require(not self._closed, 'reader closed')
            self._closed = True
            index = len(self._observed)
            require(index < len(KINDS) and type(kind) is str and kind == KINDS[index],
                    'purpose order')
            result = self._reader.lookup(auth, kind)
            binding, purpose, ref, measured, _ = result
            self._observed[kind] = (
                binding.batch, binding.generation, binding.package, binding.keys,
                purpose, ref, measured)
            self._closed = False
            return result
        finally:
            self._lock.release()

    def finish(self):
        """Reconcile the original parent receipts once. Never issue a receipt."""
        require(self._lock.acquire(blocking=False), 'reader busy')
        try:
            require(not self._closed, 'reader closed')
            self._closed = True
            require(tuple(self._observed) == KINDS, 'incomplete readback')
            evidence = self._confirmed()
            require(type(evidence) is tuple and len(evidence) == 2, 'missing confirmation')
            reference, receipts = evidence
            require(type(reference) is str and reference == self._reference,
                    'confirmation activation')
            require(type(receipts) is dict and tuple(receipts) == KINDS,
                    'confirmation order')
            for kind, measured in self._observed.items():
                actual = receipts[kind]
                require(type(actual) is self._receipt_type and type(actual.generation) is int,
                        'confirmation type')
                fields = (actual.batch, actual.generation, actual.package_sha, actual.key_sha,
                          actual.purpose, actual.reference, actual.digest)
                require(fields == measured, 'confirmation mismatch')
            return True
        finally:
            self._lock.release()


def load(*, principal, take_once, source, confirmed, receipt_type, clock=time_ns):
    """Return (reader port, private reconciliation callback) for a single issue.

    receipt_type is the parent module's exact Receipt class. The trusted loader
    supplies the four original modules under their canonical import names.
    Durable exclusivity across processes belongs to take_once, never this lock.
    """
    require(all(callable(f) for f in (take_once, source, confirmed, clock))
            and isinstance(receipt_type, type), 'custodian inputs')
    activation = take_once()
    registry = Registry(principal, activation, source, clock=clock)
    with _claim_lock:
        require(activation.reference not in _spent, 'activation already used')
        _spent.add(activation.reference)
    reader = Reader(service_link, registry, principal)
    session = _Session(reader, activation.reference, confirmed, receipt_type)
    return ReaderPort(reader.identity, session.lookup), session.finish
