"""Coordinator-side adapter only. Python 3.12 -IB, no CLI, writes or issue.

Verify this module's original bytes BEFORE loading. Use this module's B for the
subsequent Q.open_plan(B,frame,...), or pass that exact verified module as book.
The caller verifies current independent scope, receipt pins, separate end time in
ns, CPU/task ownership and the allocation ledger under its original lock.
No file lookup for the new receipt. No call to the authority, issuer or worker.
"""
from hashlib import sha256
from pathlib import Path
from types import ModuleType
import json
import time

BOOK_PIN = '49a69a6997a6510f2b97de9d6b79e258b749fcc73b43cd7b689144a54b7d5181'
BOOK = Path(__file__).resolve().with_name('nd_book_29q5_12866_live.py')


def _need(ok, what):
    if not ok:
        raise ValueError(what)


def _hash(b):
    _need(type(b) is bytes, 'bytes')
    return sha256(b).hexdigest()


def _load():
    b = BOOK.read_bytes()
    _need(BOOK.resolve(strict=True) == BOOK and _hash(b) == BOOK_PIN, 'book')
    m = ModuleType('nd_book_29q')
    m.__file__ = str(BOOK)
    exec(compile(b, str(BOOK), 'exec', dont_inherit=True), m.__dict__)
    return m


B = _load()


def _unique(pairs):
    result = dict(pairs)
    _need(len(result) == len(pairs), 'repeated field')
    return result


def receive(*, number, stdout, stderr, meta_raw, wrapper_rc, stdout_pin,
            meta_pin, end, scope_evidence, limits, book=B):
    """Return (original B.Frame, administrative comparison). No reservation.

    stdout, stderr, meta_raw are the three original byte strings from the
    independently checked combined request. The last two pins are separately
    supplied, lower-case SHA256s of stdout and meta_raw. Require explicit limits
    by 'user','group','project','policy': (gross_bytes, gross_inodes) or None
    per unknown quantity. Unknown is never a claim of unlimited space.
    end is the separately approved exclusive epoch-ns admission deadline.
    Do not log inputs, retained frame or return objects outside custody.
    """
    _need(Path(book.__file__) == BOOK and _hash(BOOK.read_bytes()) == BOOK_PIN, 'book identity')
    _need(type(number) is int and number > 12860 and type(wrapper_rc) is int
          and wrapper_rc == 0 and type(stderr) is bytes and not stderr, 'transport')
    _need(_hash(stdout) == stdout_pin and _hash(meta_raw) == meta_pin, 'receipt pins')
    meta = json.loads(meta_raw, object_pairs_hook=_unique)
    _need(type(meta) is dict and type(end) is int and book.desk.p.pin(scope_evidence),
          'control')
    _need(type(limits) is dict and set(limits) == set(book.finite.ROLES), 'limit names')
    for pair in limits.values():
        _need(type(pair) is tuple and len(pair) == 2 and
              all(v is None or (type(v) is int and v >= 0) for v in pair), 'limit pair')
    # The collector's original receiver checks both streams, request pin, host,
    # number, canonical raw frame, intervals, device, quotas and units.
    rx = book.receiver.receive(book.desk.resource, book.dt.raw('ma'), stdout, stderr,
                               meta, wrapper_rc, number)
    f, q = rx['frame'], rx['quota_observation']
    s = f['sample']
    stamp = s['end_ns']
    prior = book.frame12860()
    old, _ = book._receipt(prior)
    _need(prior.sampled_ns < stamp and stamp < end and time.time_ns() < end,
          'stale or closed')
    for i, role in enumerate(book.finite.ROLES[:3]):
        if q['status'][i] == 'active':
            _need(all(m is not None or n is not None
                      for m,n in zip(q['account_candidate'], limits[role])), 'masked active limit')
    frame = book.next_frame(number=number, stdout=stdout, stderr=stderr,
        meta_raw=meta_raw, wrapper_rc=wrapper_rc, stdout_pin=stdout_pin,
        meta_pin=meta_pin, projection=rx['projection_sha256'], sampled_ns=stamp,
        end=end, scope_evidence=scope_evidence, unit=rx['unit'], limits=limits)
    # Only compare measurements. No attempt, timestamp, grant or echo is made.
    # The original book still performs the authoritative full allocation check.
    comparison = dict(prior_number=prior.number, number=number, sampled_ns=stamp,
        admission_end_ns=end, unit=frame.unit, unit_changed=frame.unit != prior.unit,
        usable_bytes=s['usable_bytes'], free_bytes=f['home']['free_bytes'],
        free_inodes=f['home']['free_inodes'], cpu23_visible=23 in f['affinity'],
        quota_microcores=s['quota_microcores'], pid_headroom=s['pid_headroom'],
        delta_usable_bytes=s['usable_bytes']-old['sample']['usable_bytes'],
        delta_free_bytes=f['home']['free_bytes']-old['home']['free_bytes'],
        delta_free_inodes=f['home']['free_inodes']-old['home']['free_inodes'],
        external='UNKNOWN')
    return frame, comparison
