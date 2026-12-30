"""Independent custodian adapter. No issuer, authority discovery or transport.

All inputs come from the verified local loader or authenticated custodian.
The live accessor binds the actual peer of the current call, not a process
identifier supplied in a request. Return evidence comes from the authenticated
parent channel after the holder's release. All writers of this state use the
same short mutex. No callback waits for a peer or reacquires the mutex.
"""
from dataclasses import dataclass
import os
from pathlib import Path
from threading import local
from time import time_ns

import critical29i
from claim29i import Store
from file29 import require
from mutex29j import Mutex
from registry29i import Activation, Snapshot


@dataclass(frozen=True)
class LockFile:
    host: str
    directory: Store
    path: Path
    device: int
    inode: int

    def open_mutex(self):
        require(type(self.host) is str and self.host.strip(), 'lock host')
        return Mutex(self.directory, self.path, self.device, self.inode)


@dataclass(frozen=True)
class Process:
    pid: int
    incarnation: str  # independent non-reused launch identity, not PID alone


@dataclass(frozen=True)
class Issue:
    activation: Activation
    lock: LockFile
    reservation: str  # independent reference of the unique source grant
    writer: Process
    reader: Process


@dataclass(frozen=True)
class View:
    issue: Issue
    phase: str
    snapshot: Snapshot


def _check(issue):
    require(type(issue) is Issue and type(issue.activation) is Activation
            and type(issue.lock) is LockFile and type(issue.lock.directory) is Store
            and type(issue.reservation) is str and issue.reservation.strip(),
            'issue')
    for process in (issue.writer, issue.reader):
        require(type(process) is Process and type(process.pid) is int and process.pid > 0
                and type(process.incarnation) is str and process.incarnation.strip(),
                'process identity')
    require(issue.reader.pid == os.getpid() != issue.writer.pid, 'reader process')
    for number in (issue.lock.device, issue.lock.inode, issue.lock.directory.device,
                   issue.lock.directory.inode, issue.activation.binding.generation):
        require(type(number) is int, 'registration type')


def _match(value, issued):
    _check(value)
    require(value.lock == issued.lock, 'different lock')
    require(value.writer == issued.writer and value.reader == issued.reader, 'stale process')
    require(value.reservation == issued.reservation, 'different reservation')
    require(value.activation == issued.activation, 'different registration')


def load(*, issued, principal, store, live, returned, receipt_type, clock=time_ns):
    """Return the original reader port and private finish. Never trust a marker.

    live() provides View with actual lock, process incarnations and registration.
    ISSUED before reservation, HELD for the authenticated peer during lookup,
    RETURNED after both releases. Snapshot remains subject to the original
    permission, purpose, identity, directory and interval checks throughout.
    returned() -> (Issue, ordered original receipt dict), from trusted custody.
    """
    _check(issued)
    require(callable(live) and callable(returned), 'independent sources')
    phase = local()
    phase.name = 'ISSUED'

    def source():
        view = live()
        require(type(view) is View and type(view.snapshot) is Snapshot, 'missing live view')
        _match(view.issue, issued)
        require(view.phase == getattr(phase, 'name', 'HELD'), 'reservation phase')
        return view.snapshot

    def witness():
        evidence = returned()
        require(type(evidence) is tuple and len(evidence) == 2, 'missing return')
        sender, receipts = evidence
        _match(sender, issued)
        return issued.activation.reference, receipts

    custody = critical29i.Custody(principal, issued.activation, store,
                                  issued.lock.open_mutex(), source, witness)
    port, close = critical29i.load(custody=custody, receipt_type=receipt_type, clock=clock)
    del phase.name

    def finish():
        phase.name = 'RETURNED'
        try:
            return close()
        finally:
            del phase.name

    return port, finish
