"""Verify three already authenticated custodian channels, producing relay29n inputs.

See SOURCES_29N2.txt for the trust boundary. No issuer, service, cached permit,
peer discovery or signing here. Bind the three readers at the trusted loader.
"""
from contextlib import contextmanager
from dataclasses import dataclass
from threading import local
from time import time_ns
from typing import Optional

import relay29n as relay
from claim29i import Store
from file29 import KINDS, require, token
from registry29i import Snapshot
from service_link import Binding
from supply29i import ReaderPort


@dataclass(frozen=True)
class Registration:
    issue: relay.Issue
    store: Store
    epoch: str
    purpose: str
    authorized: bool
    revoked: bool


@dataclass(frozen=True)
class Stamp:
    reference: str
    binding: Binding
    reservation: str
    epoch: str
    writer: relay.Process
    lock: relay.LockFile


@dataclass(frozen=True)
class Holding:
    stamp: Stamp
    source: str
    physical: str


@dataclass(frozen=True)
class Reception:
    stamp: Stamp
    reader: relay.Process
    compared: tuple
    receipts: Optional[dict]


def project_parent(outcome):
    """Run at the authenticated parent boundary. Retain only the original dictionary."""
    require(type(outcome) is tuple and len(outcome) == 3 and type(outcome[2]) is dict,
            'missing parent output')
    return outcome[2]


def _one(read, reference, expected):
    rows = read(reference)
    require(type(rows) is tuple and len(rows) == 1 and type(rows[0]) is expected,
            'missing or ambiguous ' + expected.__name__)
    return rows[0]


@contextmanager
def _locked(pin):
    m = pin.open_mutex()
    require(m.acquire() is True, 'custody lock')
    try:
        yield
    finally:
        m.release()


def _registration(read, reference, pin, principal):
    r = _one(read, reference, Registration)
    relay._check(r.issue)
    a = r.issue.activation
    require(a.reference == reference and a.binding.reader_id == principal
            and r.issue.lock == pin, 'registration target')
    require(type(r.store) is Store and type(r.epoch) is str and r.epoch.strip(),
            'registration scope')
    require(r.authorized is True and r.revoked is False, 'inactive registration')
    return r


def _stamp(s, r):
    a, issue = r.issue.activation, r.issue
    require(type(s) is Stamp and type(s.binding) is Binding
            and type(s.binding.generation) is int and s.binding == a.binding
            and token(s.binding) == token(a.binding) and s.reference == a.reference
            and s.reservation == issue.reservation and s.epoch == r.epoch, 'holding scope')
    require(type(s.writer) is relay.Process and type(s.writer.pid) is int
            and s.writer == issue.writer, 'writer incarnation')
    require(type(s.lock) is relay.LockFile and s.lock == issue.lock, 'holding lock')


def _read_return(rows, receipt_type, binding):
    require(type(rows) is dict and tuple(rows) == KINDS, 'incomplete parent output')
    result = {}
    for kind in KINDS:
        row = rows[kind]
        require(type(row) is receipt_type and type(row.generation) is int
                and (row.batch, row.generation, row.package_sha, row.key_sha, row.purpose) ==
                (binding.batch, binding.generation, binding.package, binding.keys, kind)
                and type(row.reference) is str and type(row.digest) is str, 'parent scope')
        result[kind] = row
    return result


def load(*, reference, principal, pin, issuer, holder, receiver, parent, clock=time_ns):
    """Return only a reader port and its custodian-only finish callback.

    The trusted origin ports return tuples, never a best candidate. Sampling in
    load/finish runs inside critical29i.exclusive. Ordinary lookup acquires the
    same physical lock for each sample only, never across the object read.
    """
    require(type(reference) is str and reference.strip() and type(pin) is relay.LockFile
            and type(principal) is str and principal.strip(), 'reader target')
    require(all(callable(x) for x in (issuer, holder, receiver, clock))
            and isinstance(getattr(parent, 'Receipt', None), type), 'trusted ports')
    with _locked(pin):
        original = _registration(issuer, reference, pin, principal)
    issued = original.issue
    receipt_type = parent.Receipt
    local_call = local()
    final = None

    def sample():
        nonlocal final
        r = _registration(issuer, reference, pin, principal)
        relay._match(r.issue, issued)
        require(r.epoch == original.epoch and r.store == original.store, 'changed registration')
        h = _one(holder, reference, Holding)
        _stamp(h.stamp, r)
        rx = _one(receiver, reference, Reception)
        _stamp(rx.stamp, r)
        require(type(rx.reader) is relay.Process and type(rx.reader.pid) is int
                and rx.reader == issued.reader, 'reader incarnation')
        phase = {('NOT_ACQUIRED', 'NOT_ENTERED'): 'ISSUED',
                 ('HELD', 'HELD'): 'HELD',
                 ('RELEASED', 'RELEASED'): 'RETURNED'}.get((h.source, h.physical))
        require(phase is not None, 'unresolved lease')
        prefix = rx.compared
        require(type(prefix) is tuple and prefix == KINDS[:len(prefix)], 'comparison order')
        if phase == 'RETURNED':
            require(prefix == KINDS, 'missing comparisons')
            rows = _read_return(rx.receipts, receipt_type, issued.activation.binding)
            require(final is None or rows == final, 'parent return changed')
            final = rows
            kind = KINDS[-1]
        else:
            require(rx.receipts is None and final is None and len(prefix) < len(KINDS)
                    and (phase != 'ISSUED' or not prefix), 'premature return')
            kind = KINDS[len(prefix)]
        require(type(r.purpose) is str and r.purpose == kind, 'unconfirmed purpose')
        return relay.View(r.issue, phase, Snapshot(r.issue.activation, kind,
                                                   r.authorized, r.revoked))

    def live():
        if getattr(local_call, 'lookup', False):
            with _locked(pin):
                return sample()
        return sample()

    def returned():
        # Re-read all three original channels under the final registration lock.
        view = sample()
        require(view.phase == 'RETURNED' and final is not None, 'missing release')
        return view.issue, final.copy()

    port, finish = relay.load(issued=issued, principal=principal, store=original.store,
                              live=live, returned=returned, receipt_type=receipt_type, clock=clock)

    def lookup(auth, kind):
        require(not getattr(local_call, 'lookup', False), 'recursive lookup')
        local_call.lookup = True
        try:
            return port.lookup(auth, kind)
        finally:
            del local_call.lookup

    return ReaderPort(port.identity, lookup), finish
