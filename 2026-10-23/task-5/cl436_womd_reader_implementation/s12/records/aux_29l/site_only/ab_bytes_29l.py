"""AutoBot 29L custodian adapter for the three named prior output roles."""

import csv
import hashlib
import io
import json

import adapter29l
import entry29l
import request_ab29l
from autobot_projection_29l import ARM, BASE, COUNT, GROUP, ROSTER, ROW, WINDOW, Rows, SeedRows, need, one
from bridge_ab29l import NATIVE, single_cell_source


ARM_COLUMNS = BASE | GROUP | {ROW}
WINDOW_COLUMNS = ROSTER | {'H_top1'}
ROLES = ('ab-arm', 'ab-q', 'ab-meta')


def member_set():
    return frozenset(seed + role for seed in entry29l.SEEDS for role in ROLES)


def _unique(pairs):
    result = {}
    for key, value in pairs:
        need(key not in result, 'ab-meta-duplicate')
        result[key] = value
    return result


def _meta(buf, seed, count, passed):
    try:
        m = json.loads(buf.decode('utf-8-sig'), object_pairs_hook=_unique)
    except (UnicodeError, json.JSONDecodeError):
        raise ValueError('ab-meta-format') from None
    need(type(m) is dict and type(m.get('gate')) is dict, 'ab-meta-shape')
    need(type(m.get('seed')) is int and m['seed'] == int(seed), 'ab-meta-seed')
    need(type(m.get('n')) is int and m['n'] == count, 'ab-meta-count')
    need(m['gate'].get('pass') is passed, 'ab-meta-gate')


def _csv(buf, fields, count):
    try:
        reader = csv.reader(io.StringIO(buf.decode('utf-8-sig'), newline=''), strict=True)
        header = next(reader, ())
        need(header and len(set(header)) == len(header), 'ab-csv-header')
        need(fields <= set(header), 'ab-declared-column-absent')
        positions = [(i, name) for i, name in enumerate(header) if name in fields]
        seen = 0
        for row in reader:
            need(len(row) == len(header) and seen < count, 'ab-csv-shape')
            seen += 1
            yield {name: row[i] for i, name in positions}
        need(seen == count, 'ab-csv-count')
    except (UnicodeError, csv.Error):
        raise ValueError('ab-csv-format') from None


def _wire(source, allowed, arm_columns, window_columns, data_pins, take_bytes, confirm):
    """Build the original take and custody callbacks before consuming a member."""
    need(type(source) is entry29l.Header and source.model == request_ab29l.MODEL
         and source.seeds == entry29l.SEEDS and type(source.keys) is tuple, 'ab-bound-header')
    need(type(allowed) is frozenset and allowed <= request_ab29l.FIELDS, 'ab-approved-fields')
    need(type(arm_columns) is frozenset and arm_columns <= ARM_COLUMNS, 'ab-arm-inventory')
    need(type(window_columns) is frozenset and window_columns <= WINDOW_COLUMNS, 'ab-window-inventory')
    need(callable(take_bytes) and callable(confirm), 'ab-custodian-callbacks')
    need(set(data_pins) <= member_set(), 'ab-member-scope')
    pins = dict(data_pins)
    need(all(type(x) is str and len(x) == 64 and set(x) <= set('0123456789abcdef')
             for x in pins.values()), 'ab-pin-format')
    for role in ROLES:
        required = role == 'ab-meta' or (role == 'ab-arm' and arm_columns) or (
            role == 'ab-q' and window_columns)
        need(not required or all(seed + role in pins for seed in source.seeds), 'ab-role-pins')
    bound = entry29l._bound(source, source.keys)
    count = len(source.keys)
    arm_held = arm_columns & allowed
    window_held = window_columns if allowed & {ROW, COUNT} else frozenset()
    native = (NATIVE in allowed and BASE | GROUP <= arm_held and COUNT in allowed
              and ROSTER | {'H_top1'} <= window_held)
    used = set()
    confirmed = False

    def get(seed, role):
        name = seed + role
        need(name in pins and name not in used, 'ab-member-unpinned-or-used')
        used.add(name)
        buf = take_bytes(name)
        need(type(buf) is bytes and hashlib.sha256(buf).hexdigest() == pins[name], 'ab-member-digest')
        return buf

    def admit(expected, actual, items, fields, held):
        nonlocal confirmed
        need(not confirmed and not used, 'ab-confirm-repeated')
        if confirm(expected, actual, items, fields, held) is not True:
            return False
        for seed, passed in zip(source.seeds, source.passed):
            _meta(get(seed, 'ab-meta'), seed, count, passed)
        confirmed = True
        return True

    def take_raw(arm_fields, window_fields):
        need(confirmed and arm_fields <= arm_held and window_fields <= window_held, 'ab-byte-scope')
        for seed, passed in zip(source.seeds, source.passed):
            arm = Rows(source.batch, seed, ARM, _csv(get(seed, 'ab-arm'), arm_fields, count))
            q = None
            if window_fields:
                fields = window_fields | ({'H_top1'} if native else set())
                q = Rows(source.batch, seed, WINDOW, _csv(get(seed, 'ab-q'), fields, count))
            yield SeedRows(seed, passed, arm, q)

    projected = single_cell_source(bound, arm_held, window_held, take_raw, native=native)
    existing = None
    if native:
        existing = adapter29l.Existing(bound, NATIVE, 'mm', adapter29l.DEFINITION,
                                       'held-in-same-decoded-buffer')
    return one.Source(bound, projected.held & allowed, projected.take), admit, existing


def dispatch(expected, source, allowed, take_bytes, confirm, keep, *, arm_columns,
             window_columns, data_pins, code_members, same_set=None):
    """Use the public exact-size common entry within the existing custodian."""
    need(same_set is None or type(same_set) is one.SameSet, 'ab-original-same-set')
    project, admit, existing = _wire(source, allowed, arm_columns, window_columns,
                                     data_pins, take_bytes, confirm)
    request_ab29l.dispatch(expected, source, allowed, project.held, project.take, admit, keep,
                           members=code_members, support=same_set, existing=existing)
