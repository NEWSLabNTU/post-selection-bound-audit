"""AutoBot one-cell original-custodian worker. Import through the pinned envelope."""
import hashlib
import io
import json
import os
import re
import stat
import sys
import csv
import encodings.utf_8_sig
import numpy as np
import numpy.random

import adapter29l
import axis_nd
import entry29l as entry
import old_draw as draw
import request_ab29l as request
from autobot_projection_29l import ARM, BASE, GROUP, ROSTER, ROW, WINDOW, Rows, SeedRows, need
from bridge_ab29l import NATIVE, single_cell_source
from receipt_projection import pick


ORDER = 'AUX29L-AB01'
COUNT = 5858
DRAW_COUNT = 20000
SEEDS = entry.SEEDS
FILES = {'ab-arm': ARM, 'ab-q': WINDOW, 'ab-meta': 'SEED_AGGREGATES.json'}
MEMBERS = tuple(seed + role for seed in SEEDS for role in FILES)
ARM_FIELDS = BASE | GROUP | {ROW}
WINDOW_FIELDS = ROSTER | {'H_top1'}
META = {'seed': 1, 'n': 1, 'gate': {'pass': 1}}
AXIS = {'axis': {'scheme': 1, 'ordered_sha': 1, 'rank': 1}}
# Load the generator and quantile dependencies before the file audit is installed.
RANDOM_TYPES = (np.random.Generator, np.random.PCG64)


def digest(buf):
    return hashlib.sha256(buf).hexdigest()


def encode(value):
    return json.dumps(value, sort_keys=True, allow_nan=False, separators=(',', ':')).encode() + b'\n'


def marker(s):
    return [s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns]


def sha_text(value):
    return type(value) is str and re.fullmatch('[a-f0-9]{64}', value) is not None


def input_pins(buf):
    pins = pick(buf, {'inputs': {role: 1 for role in MEMBERS}})['inputs']
    need(set(pins) == set(MEMBERS), 'original-inputs')
    for pin in pins.values():
        need(type(pin) is list and len(pin) == 3, 'pin-shape')
        size, sha, stamp = pin
        need(type(size) is int and size > 0 and sha_text(sha)
             and type(stamp) is list and len(stamp) == 5
             and all(type(v) is int for v in stamp) and stamp[2] == size, 'pin')
    return pins


class Local:
    """Only the two control receipts, nine frozen members and two new outputs."""
    def __init__(self, seed_root, prior, nd_receipt, out):
        self.paths = {'prior': prior, 'nd-axis': nd_receipt}
        for seed in SEEDS:
            for role, leaf in FILES.items():
                self.paths[seed + role] = os.path.join(seed_root, seed, leaf)
        self.out = out
        self.used = set()
        self.written = set()
        self.active = None
        self.lib = tuple(os.path.join(p, 'lib', 'python%d.%d' % sys.version_info[:2]) + '/'
                         for p in {sys.prefix, sys.base_prefix})

    def guard(self, event, args):
        if event in {'subprocess.Popen', 'os.system', 'os.rename', 'os.remove', 'os.rmdir',
                     'os.link', 'os.symlink', 'socket.connect', 'os.listdir', 'os.scandir'}:
            raise PermissionError('operation')
        if event != 'open' or isinstance(args[0], int):
            return
        path = os.path.abspath(os.fsdecode(args[0]))
        writing = bool(args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND))
        if self.active == (path, writing) or (not writing and path.startswith(self.lib)):
            return
        raise PermissionError('file')

    def access(self, path, write=False):
        need(os.path.realpath(path) == path, 'path')
        self.active = (path, write)
        try:
            flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL if write else os.O_RDONLY | os.O_NONBLOCK
            return os.open(path, flags | os.O_NOFOLLOW | os.O_CLOEXEC, 0o600)
        finally:
            self.active = None

    def get(self, role, pin=None):
        need(role in self.paths and role not in self.used, 'one-read')
        need((role in MEMBERS) == (pin is not None), 'read-pin')
        self.used.add(role)
        path = self.paths[role]
        with os.fdopen(self.access(path), 'rb') as stream:
            a = os.fstat(stream.fileno())
            need(stat.S_ISREG(a.st_mode) and a.st_nlink == 1, 'member-file')
            if pin is None:
                need(a.st_uid == os.getuid() and stat.S_IMODE(a.st_mode) == 0o600,
                     'receipt-protection')
            else:
                need(marker(a) == pin[2], 'input-marker')
            buf = stream.read()
            need(len(buf) == a.st_size and marker(a) == marker(os.fstat(stream.fileno())) ==
                 marker(os.stat(path, follow_symlinks=False)), 'stable')
            if pin is not None:
                need([len(buf), digest(buf), marker(a)] == pin, 'input-bytes')
        return buf

    def save(self, role, buf):
        need(role in {'summary', 'receipt'} and role not in self.written, 'save-once')
        self.written.add(role)
        path = os.path.join(self.out, role + '.json')
        with os.fdopen(self.access(path, True), 'wb') as fd:
            need(fd.write(buf) == len(buf), 'short-write')
            fd.flush()
            os.fsync(fd.fileno())
        with os.fdopen(self.access(path), 'rb') as fd:
            st = os.fstat(fd.fileno())
            need(stat.S_ISREG(st.st_mode) and st.st_uid == os.getuid() and st.st_nlink == 1
                 and stat.S_IMODE(st.st_mode) == 0o600 and fd.read() == buf, 'readback')


def gates(reader, pins):
    result = []
    for seed in SEEDS:
        role = seed + 'ab-meta'
        meta = pick(reader.get(role, pins[role]), META)
        need(type(meta.get('seed')) is int and meta['seed'] == int(seed), 'metadata-seed')
        need(type(meta.get('n')) is int and meta['n'] == COUNT, 'metadata-count')
        passed = meta.get('gate', {}).get('pass')
        need(type(passed) is bool, 'metadata-gate')
        result.append(passed)
    need(any(result), 'no-pass')
    return tuple(result)


def csv_projection(buf, allowed, key):
    csv_rows = csv.reader(io.StringIO(buf.decode('utf-8-sig'), newline=''), strict=True)
    header = next(csv_rows, ())
    need(len(header) == len(set(header)) and key in header, 'csv-header')
    positions = [(i, label) for i, label in enumerate(header) if label in allowed]
    rows, keys = [], set()
    for raw in csv_rows:
        need(len(raw) == len(header) and len(rows) < COUNT, 'csv-shape')
        row = {name: raw[i] for i, name in positions}
        k = row[key]
        need(k and k not in keys, 'window-key')
        keys.add(k)
        rows.append(row)
    need(len(rows) == COUNT, 'csv-count')
    return rows, frozenset(label for _, label in positions), keys


def load_source(reader, pins):
    arms, windows = {}, {}
    arm_fields, window_fields = ARM_FIELDS, WINDOW_FIELDS
    universe = None
    for seed in SEEDS:
        for suffix, key, store, fields in (
            ('ab-arm', 'scenario_id', arms, ARM_FIELDS),
            ('ab-q', 'window_id', windows, WINDOW_FIELDS),
        ):
            role = seed + suffix
            store[seed], cols, keys = csv_projection(reader.get(role, pins[role]), fields, key)
            if universe is None:
                universe = keys
            need(universe == keys, 'cross-member-keys')
            if suffix == 'ab-arm':
                arm_fields &= cols
            else:
                window_fields &= cols
    return arms, windows, arm_fields, window_fields


def work(reader, members, expected_draw, build=draw.build_matrix):
    pins = input_pins(reader.get('prior'))
    passed = gates(reader, pins)
    matrix = build(COUNT)
    need(type(matrix) is np.ndarray and matrix.shape == (DRAW_COUNT, COUNT)
         and matrix.dtype == np.dtype('<i8') and matrix.flags.c_contiguous, 'draw-shape')
    need(sha_text(expected_draw) and draw.matrix_digest(matrix) == expected_draw, 'draw-binding')
    matrix.flags.writeable = False

    axis = pick(reader.get('nd-axis'), AXIS)['axis']
    axis_pin = axis['ordered_sha']
    need(sha_text(axis_pin), 'axis-pin')
    arms, windows, arm_fields, window_fields = load_source(reader, pins)
    local_keys = tuple(row['scenario_id'] for row in arms[SEEDS[0]])
    keys = axis_nd.restore(local_keys, axis)
    need(axis_nd.ordered_sha(keys) == axis_pin, 'axis-pre')
    need(reader.used == set(MEMBERS) | {'prior', 'nd-axis'}, 'read-closure')

    native = BASE | GROUP <= arm_fields and WINDOW_FIELDS <= window_fields
    version = digest(encode(pins))
    draw_ids = tuple(range(DRAW_COUNT))
    expected = entry.Header(ORDER, 'AutoBot', version, axis_pin, expected_draw,
                            SEEDS, passed, draw_ids, matrix, keys)
    source = entry.Header(ORDER, request.MODEL, version, axis_nd.ordered_sha(keys), expected_draw,
                          SEEDS, passed, draw_ids, matrix, keys)
    source_bound = entry._bound(source, keys)
    taken, outputs = [], []

    def raw(wanted_arm, wanted_window):
        need(not taken and wanted_arm <= arm_fields and wanted_window <= window_fields, 'decode-once')
        taken.append(True)
        for seed, gate in zip(SEEDS, passed):
            ar = ({name: row[name] for name in wanted_arm} for row in arms[seed])
            wi = None
            if wanted_window:
                held = wanted_window | ({'H_top1'} if native else set())
                projected = ({name: row[name] for name in held} for row in windows[seed])
                wi = Rows(ORDER, seed, WINDOW, projected)
            yield SeedRows(seed, gate, Rows(ORDER, seed, ARM, ar), wi)

    source_projection = single_cell_source(source_bound, arm_fields, window_fields, raw, native=native)
    code = {name: members[name] for name in request.required(native=native)}
    existing = None
    if native:
        existing = adapter29l.Existing(source_bound, NATIVE, 'mm', adapter29l.DEFINITION,
                                       'held-in-same-decoded-buffer')

    def confirm(a, b, items, allowed, held):
        return (a is expected and b is source and items == ('A25', 'A26', 'A27')
                and allowed == request.FIELDS and held == source_projection.held and not taken
                and len(keys) == COUNT and a.order_ref == b.order_ref == axis_pin)

    # No admissible old same-set proof is supplied by the two permitted receipts.
    request.dispatch(expected, source, request.FIELDS, source_projection.held, source_projection.take,
                     confirm, outputs.append, members=code, support=None, existing=existing)
    need(len(outputs) == 1 and len(taken) <= 1, 'delivery')
    result = outputs[0]
    need(set(result) == {'A25', 'A26', 'A27', entry.TAG}
         and result['A26'] == {'missing': 'original-H-or-bound-same-set'}, 'summary-shape')
    need(axis_nd.ordered_sha(keys) == axis_pin and axis['ordered_sha'] == axis_pin, 'axis-post')
    summary = encode(result)
    reader.save('summary', summary)
    reader.save('receipt', encode({
        'order': ORDER, 'inputs': len(MEMBERS), 'control_receipts': 2,
        'projection_calls': len(taken), 'axis_before_and_after': True, 'draw_checked': True,
        'frozen_members_checked': True, 'summary': [len(summary), digest(summary)], 'readback': True,
    }))
    need(reader.written == {'summary', 'receipt'}, 'write-closure')
    return 'STORED'


def execute(seed_root, prior, nd_receipt, out, members, expected_draw):
    need(os.getcwd() == out and os.path.realpath(out) == out, 'output-path')
    info = os.stat(out, follow_symlinks=False)
    need(stat.S_ISDIR(info.st_mode) and info.st_uid == os.getuid()
         and stat.S_IMODE(info.st_mode) == 0o700, 'output-mode')
    folder = os.open(out, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    reader = Local(seed_root, prior, nd_receipt, out)
    sys.addaudithook(reader.guard)
    try:
        state = work(reader, members, expected_draw)
        os.fsync(folder)
        return state
    finally:
        os.close(folder)
