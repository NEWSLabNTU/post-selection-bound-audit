"""MTR WOMD (241), CL1334. CANDIDATE, not installed, not registered, issues nothing.
Supersedes mtr_sink39.py and mtr_sink34.py (this text only), mtr_sink32.py, mtr_sink31.py, mtr_sink30.py and mtr_sink29_r2.py (db8c0dec), all kept. New: the whole statistics table of each seed is written to the
private folder as MTR_F_STATISTICS_PRIVATE.json, after the tables and the C status and before the exit record,
in every status. A failure there changes only statistics and statistics_note in the exit record.
The same holds for MTR_F_PROJECTION_PRIVATE.json and MTR_F_ENDPOINT_PRIVATE.json (registration supplement MTR WOMD S7, Parts A
and B) and MTR_F_PROFILE_PRIVATE.json (item 12b, evaluation side). They follow the statistics and take result.projection,
.profile and .endpoint as staged_r10.beside() left them.
mtr_sink29_r2.py had superseded mtr_sink29.py (kept). Seam between the authenticated parent of the MTR formal-F main
read and mtr_parent29.close.

New in r2 (mainline ruling of 12-19, item 4.3): the certificate arm C is recorded on its own,
after the formal tables and before the exit record. A missing or failed C never changes the
status of F, never removes a table that was bound, and never asks for another read.

It holds no read right, opens no stream and starts no process. The authenticated parent
(the original MTR executor's, not this file) calls three.collect once and passes here:
  result   the object three.collect returned (frozen_C: seeds with a C result; with the r3
           candidate of three.py also certificate_failed: seed -> exception type name)
  offered  the seeds for which the parent offered a C stream (may be empty)
  origin   verified_private_aggregate_root() -> Path, bind_aggregate_member(name, pin) -> True
  store    put(path, bytes) -> pin (exclusive create), sync(directory), checked(path, pin)
  clock    a callable returning nanoseconds
Order: main table, supplement, C status, statistics, projection, profile, endpoint, exit record. The exit record is written last in every
case, also after an exception. Each name is created at most once.
"""
import hashlib
import json

import fields31

NAMES = dict(primary='MTR_F_MAIN_PRIVATE.tsv', supplement='MTR_F_SUPPLEMENT_PRIVATE.tsv',
             certificate='MTR_C_STATUS.json', statistics='MTR_F_STATISTICS_PRIVATE.json',
             projection='MTR_F_PROJECTION_PRIVATE.json', profile='MTR_F_PROFILE_PRIVATE.json',
             endpoint='MTR_F_ENDPOINT_PRIVATE.json', exit='MTR_F_EXIT.json')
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

    def _put(self, key, data):
        root = self.origin.verified_private_aggregate_root()
        pin = self.store.put(root / NAMES[key], data)
        self.store.sync(root)
        self.store.checked(root / NAMES[key], pin)
        need(pin == sha(data), 'stored bytes differ')
        if self.origin.bind_aggregate_member(NAMES[key], pin) is not True:
            return False
        self.pins[key] = pin
        return True

    def _once(self, key, text):
        need(key not in self.offered, 'offered twice')
        self.offered.append(key)
        need(type(text) is str and text != '', 'empty table')
        return self._put(key, text.encode('utf-8'))

    def receive_primary_once(self, text):
        return self._once('primary', text)

    def receive_supplement_once(self, text):
        return self._once('supplement', text)


def certificate_state(result, offered):
    """Per seed: received / failed / not run. No value of C leaves here, only its digest."""
    got = getattr(result, 'frozen_C', None)
    failed = getattr(result, 'certificate_failed', None)
    need(isinstance(got, dict), 'no certificate field')
    out = {}
    for s in sorted(int(x) for x in offered):
        if s in got:
            a = got[s]
            out[str(s)] = dict(state='received', rows=int(len(a)), sha256=sha(a.tobytes()))
        elif failed is not None and s in failed:
            out[str(s)] = dict(state='failed', error=str(failed[s])[:60])
        else:
            out[str(s)] = dict(state='not run')
    need(not set(got) - set(int(x) for x in offered), 'C result for a seed that was not offered')
    return dict(line='MTR-C', role='fixed-choice sensitivity beside F; never replaces F, never refitted',
                failure_reported_by_collect=failed is not None, seeds=out)


def finish(result, columns, paper29, parent29, origin, store, clock, offered=(), paired=None):
    """Returns (exit status, note, pins). pins holds the bound members, the exit record included."""
    sink = Sink(origin, store)
    pending = None
    try:
        status, note = parent29.close(result, columns, paper29, sink)
    except BaseException as e:
        status, note = EXIT_FAILED, 'close raised ' + type(e).__name__
        if not isinstance(e, Exception):
            pending = e
    # C on its own. Whatever happens here is written into the exit record and changes nothing above.
    c_note = 'not offered'
    if offered and pending is None:
        try:
            c_note = 'recorded' if sink._put('certificate', wire(certificate_state(result, offered))) else 'not bound'
        except BaseException as e:
            c_note = 'record raised ' + type(e).__name__
            if not isinstance(e, Exception):
                pending = e
    # The statistics tables, then the three members beside them. Written in every status, also when no seed passed and after an
    # interrupt: the read behind them is not repeated.
    notes = {}
    for key, build in (('statistics', lambda: fields31.record(result, paired)),
                       ('projection', lambda: result.projection), ('profile', lambda: result.profile),
                       ('endpoint', lambda: result.endpoint)):
        try:
            notes[key] = 'recorded' if sink._put(key, wire(build())) else 'not bound'
        except BaseException as e:
            notes[key] = 'record raised ' + type(e).__name__
            if not isinstance(e, Exception):
                pending = pending or e
    try:
        passers = [int(s) for s in result.internal['passers']]
    except Exception:
        passers = None
    record = dict(line='MTR-F', status=status, note=note, passers=passers, offered=list(sink.offered),
                  primary=sink.pins.get('primary'), supplement=sink.pins.get('supplement'),
                  certificate=sink.pins.get('certificate'), certificate_note=c_note,
                  **{k: sink.pins.get(k) for k in notes}, **{k + '_note': v for k, v in notes.items()},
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
