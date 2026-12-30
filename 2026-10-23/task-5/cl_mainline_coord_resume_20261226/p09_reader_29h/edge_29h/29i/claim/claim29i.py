"""Trusted independent custodian only. No issuance, discovery or retry.

One externally pinned, immutable, private admin directory across all processes.
Keep the activation and the current authority stable during each transition.
Keep the final purpose live until reconciliation. Never expose the journal,
callbacks or finish to the writer. Status is historical, never a permit.
"""
from dataclasses import asdict, dataclass
from pathlib import Path
from time import time_ns
import os

from file29 import KINDS, namespace, once, pack, require, sha, stable
from registry29i import Registry
import supply29i


@dataclass(frozen=True)
class Store:
    directory: Path
    device: int
    inode: int


def _paths(store, a):
    require(type(store) is Store and type(store.directory) is type(Path())
            and type(store.device) is int and type(store.inode) is int and store.inode,
            'admin store')
    base = namespace(store.directory)
    meta = base.stat()
    require((meta.st_dev, meta.st_ino) == (store.device, store.inode),
            'admin identity')
    objects = a.directory
    require(base != objects and base not in objects.parents and objects not in base.parents
            and (store.device, store.inode) != (a.device, a.inode), 'admin overlap')
    # Key only on reference. An altered binding cannot acquire a second slot.
    key = sha(pack(a.reference))
    pin = sha(pack([a.reference, asdict(a.binding), str(a.directory), a.device,
                    a.inode, a.start_ns, a.end_ns])).encode('ascii')
    return base / (key + '.taken'), base / (key + '.ok'), pin


def _read(path):
    try:
        path.lstat()
    except FileNotFoundError:
        return None
    return stable(path)


def status(*, store, principal, activation):
    """Inspect only administrative history. Errors are indeterminate, never free."""
    Registry(principal, activation, lambda: None)  # validate original pin only
    taken, ok, pin = _paths(store, activation)
    first = _read(taken)
    last = _read(ok)
    if first is None and last is None:
        return 'UNCLAIMED'
    require(first == b'T' + pin, 'claim indeterminate')
    if last is None:
        return 'UNCONFIRMED'
    require(last == b'C' + pin, 'confirmation indeterminate')
    return 'CONFIRMED'


def load(*, store, principal, activation, source, confirmed, receipt_type, clock=time_ns):
    """Return supply29i.ReaderPort and a private one-shot finish()."""
    registry = Registry(principal, activation, source, clock=clock)
    pid = os.getpid()

    def live(kind):
        require(os.getpid() == pid, 'different process')
        require(registry.current().purpose == kind, 'claim stage')

    def take_once():
        live(KINDS[0])
        namespace(activation.directory)
        taken, ok, pin = _paths(store, activation)
        require(_read(ok) is None, 'already confirmed')
        once(taken, b'T' + pin)
        live(KINDS[0])
        return activation

    def fresh():
        require(os.getpid() == pid, 'different process')
        return source()

    require(callable(confirmed), 'confirmation source')

    def witness():
        live(KINDS[-1])
        return confirmed()

    port, reconcile = supply29i.load(
        principal=principal, take_once=take_once, source=fresh,
        confirmed=witness, receipt_type=receipt_type, clock=clock)

    def finish():
        require(os.getpid() == pid, 'different process')
        require(reconcile() is True, 'unconfirmed')
        taken, ok, pin = _paths(store, activation)
        require(stable(taken) == b'T' + pin, 'claim indeterminate')
        # Re-sample after the parent witness, including withdrawal in that call.
        live(KINDS[-1])
        once(ok, b'C' + pin)
        return True

    return port, finish
