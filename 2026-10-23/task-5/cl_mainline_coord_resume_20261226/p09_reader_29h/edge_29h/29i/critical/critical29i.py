"""Custodian-only synchronization for claim29i. No lock or authority creation.

The independently authenticated holder supplies a fixed, non-reentrant mutex
shared by ALL mutations and all processes for this issue. It must remain held
until release, without lease expiry. Callbacks read under the existing lock
without reacquiring it or waiting for the writer. Revocation uses exclusive()
around the holder's own mutation, without any live permission prerequisite.
"""
from contextlib import contextmanager
from dataclasses import dataclass
from threading import Lock
from time import time_ns
from typing import Callable

import claim29i
from file29 import namespace, require
from registry29i import Activation


@dataclass(frozen=True)
class Custody:
    principal: str
    activation: Activation
    store: claim29i.Store
    mutex: object
    source: Callable
    confirmed: Callable


@contextmanager
def exclusive(custody):
    """Use the original trusted lock, never a writer lease or fallback."""
    require(type(custody) is Custody, 'missing custody')
    lock = custody.mutex
    require(callable(getattr(lock, 'acquire', None)) and
            callable(getattr(lock, 'release', None)), 'missing mutex')
    require(lock.acquire() is True, 'no custody lock')
    try:
        yield
    finally:
        lock.release()


def load(*, custody, receipt_type, clock=time_ns):
    """Same port and private finish as claim29i, with two short transactions."""
    with exclusive(custody):
        a, store = custody.activation, custody.store
        require(type(a) is Activation and type(store) is claim29i.Store,
                'missing registration')
        require(callable(custody.source) and callable(custody.confirmed),
                'custody sources')

        def checked_source():
            snapshot = custody.source()
            # Also cover the last poll after the parent return. No object reads.
            for entry in (a, store):
                meta = namespace(entry.directory).stat()
                require(meta.st_ino and (meta.st_dev, meta.st_ino) ==
                        (entry.device, entry.inode), 'directory identity')
            return snapshot

        port, reconcile = claim29i.load(
            store=store, principal=custody.principal, activation=a,
            source=checked_source, confirmed=custody.confirmed,
            receipt_type=receipt_type, clock=clock)

    # Local attempt fuse only. A failed final lock request is terminal too.
    unused = Lock()

    def finish():
        require(unused.acquire(blocking=False), 'finish spent')
        with exclusive(custody):
            return reconcile()

    return port, finish
