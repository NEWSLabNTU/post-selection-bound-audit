"""Research 11, CL1329 r2. CANDIDATE, not installed, not registered, issues nothing.
Seam between the authenticated parent of the MTR formal-F main read and mtr_parent29.close.

It holds no read right, opens no stream and starts no process. The authenticated parent
(the original MTR executor's, not this file) calls three.collect once and passes here:
  result   the object three.collect returned
  origin   its own authenticated object, offering the two calls that the reviewed WF main
           chain already names (cl1316_wf_main INTERFACE.txt lines 12-16):
           verified_private_aggregate_root() -> Path, bind_aggregate_member(name, pin) -> True
  store    put(path, bytes) -> pin (exclusive create), sync(directory), checked(path, pin),
           as pair_store offers them in that chain
  clock    a callable returning nanoseconds

Order: the main table is written, synced, checked and bound first, then the supplement, then
the exit record. The exit record is written last in every case, also after an exception, and
each of the three names is created at most once. Nothing here asks for a second read.
"""
import hashlib
import json

NAMES = dict(primary='MTR_F_MAIN_PRIVATE.tsv', supplement='MTR_F_SUPPLEMENT_PRIVATE.tsv', exit='MTR_F_EXIT.json')
EXIT_FAILED = 6


def need(ok, why):
    if not ok:
        raise ValueError(why)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def wire(x):
    return (json.dumps(x, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()


class Sink:
    """The receiver mtr_parent29.close expects. A table counts as received only after the
    authenticated origin has bound the bytes that were read back from the private folder."""

    def __init__(self, origin, store):
        self.origin, self.store = origin, store
        self.pins, self.offered = {}, []

    def _once(self, key, text):
        need(key not in self.offered, 'offered twice')
        self.offered.append(key)
        need(type(text) is str and text != '', 'empty table')
        data = text.encode('utf-8')
        root = self.origin.verified_private_aggregate_root()
        pin = self.store.put(root / NAMES[key], data)
        self.store.sync(root)
        self.store.checked(root / NAMES[key], pin)
        need(pin == sha(data), 'stored bytes differ')
        if self.origin.bind_aggregate_member(NAMES[key], pin) is not True:
            return False
        self.pins[key] = pin
        return True

    def receive_primary_once(self, text):
        return self._once('primary', text)

    def receive_supplement_once(self, text):
        return self._once('supplement', text)


def finish(result, columns, paper29, parent29, origin, store, clock):
    """Returns (exit status, note, pins). pins holds the bound members, the exit record included."""
    sink = Sink(origin, store)
    pending = None
    try:
        status, note = parent29.close(result, columns, paper29, sink)
    except BaseException as e:
        status, note = EXIT_FAILED, 'close raised ' + type(e).__name__
        if not isinstance(e, Exception):
            pending = e
    try:
        passers = [int(s) for s in result.internal['passers']]
    except Exception:
        passers = None
    record = dict(line='MTR-F', status=status, note=note, passers=passers, offered=list(sink.offered),
                  primary=sink.pins.get('primary'), supplement=sink.pins.get('supplement'),
                  second_read_requested=False, at_ns=int(clock()))
    data = wire(record)
    root = origin.verified_private_aggregate_root()
    pin = store.put(root / NAMES['exit'], data)
    store.sync(root)
    store.checked(root / NAMES['exit'], pin)
    need(pin == sha(data), 'exit record bytes differ')
    need(origin.bind_aggregate_member(NAMES['exit'], pin) is True, 'exit record not bound')
    if pending is not None:
        raise pending
    return status, note, dict(sink.pins, exit=pin)
