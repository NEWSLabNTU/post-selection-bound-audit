"""AutoBot custody owner for the common P12 worker and supervisor."""

import csv
import hashlib
import importlib
import importlib.util
import io
import json
import os
import re
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[6]
NEXT = ROOT / 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next'
SUPERVISOR = NEXT / 'supervisor/supervise_p12_open.py'
SOURCE = HERE / 'autobot_source_29i_r2.py'
TABLE = NEXT / 'records/deps_next.tsv'
TABLE_SHA = '4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01'
SOURCE_PINS = {
    SUPERVISOR: 'ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e',
    SOURCE: 'd1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065',
    HERE / 'rebuild_s0_29i.py': '79deaa1cb487e2f09ff4793592397e88b00de0c06a5e33727bcd5ed0f1d1e3b3',
}
THREADS = ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'BLIS_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS')
VIEW_PURPOSE = 'P12 AutoBot independent F0 anchors'


def need(condition, code):
    if not condition:
        raise ValueError(code)


def bound(raw, expected, code):
    need(type(raw) is bytes and type(expected) is str and re.fullmatch('[0-9a-f]{64}', expected)
         and hashlib.sha256(raw).hexdigest() == expected, code)
    return raw


def require_environment(*, fresh=False):
    need(sys.flags.isolated and sys.flags.dont_write_bytecode, 'isolated-interpreter')
    need(all(os.environ.get(name) == '1' for name in THREADS)
         and os.environ.get('CUDA_VISIBLE_DEVICES') == '', 'worker-environment')
    if fresh:
        need(not any(name in sys.modules for name in ('numpy', 'scipy', 'torch', 'cupy')),
             'numerical-libraries-preloaded')


def pinned_import(path):
    name = path.stem
    current = sys.modules.get(name)
    if current is None:
        spec = importlib.util.find_spec(name)
        origin = spec.origin if spec is not None else None
    else:
        origin = current.__file__
    need(origin is not None and Path(origin).resolve() == path, 'module-origin-' + name)
    return importlib.import_module(name)


def bind_supervisor():
    """Verify the staged ordinary software before initializing the common entry."""
    require_environment(fresh=True)
    table = bound(TABLE.read_bytes(), TABLE_SHA, 'dependency-table').decode('utf-8-sig')
    roles = {'common', 'wf_pinned_common', 'ab_io', 'ab_bridge', 'ab_pure'}
    pins = {ROOT / row['source']: row['sha256'] for row in csv.DictReader(io.StringIO(table), delimiter='\t')
            if row['role'] in roles}
    pins.update(SOURCE_PINS)
    for path, expected in pins.items():
        bound(path.read_bytes(), expected, 'software-' + path.name)
    sys.path[:0] = [str(SUPERVISOR.parent)]
    return pinned_import(SUPERVISOR)


def distinct_fields(pairs):
    fields = dict(pairs)
    need(len(fields) == len(pairs), 'view-duplicate-field')
    return fields


@dataclass(frozen=True)
class BoundView:
    cell: str
    name: str
    columns: tuple
    axis: tuple
    pins: tuple


def independent_view(raw, expected):
    obj = json.loads(bound(raw, expected, 'external-view-digest'), object_pairs_hook=distinct_fields)
    need(type(obj) is dict and set(obj) == {'purpose', 'cell', 'name', 'columns', 'rows'}
         and (obj['purpose'], obj['cell'], obj['name']) == (VIEW_PURPOSE, 'AutoBot', 'F0'), 'view-scope')
    columns, rows = obj['columns'], obj['rows']
    need(type(columns) is list and len(columns) == 20 and type(rows) is list and rows
         and all(type(x) is list and len(x) == 2 and all(type(v) is str and v for v in x)
                 for x in columns + rows), 'view-fields')
    axis, pins = map(tuple, zip(*rows))
    need(len(set(axis)) == len(axis), 'view-axis-duplicate')
    return BoundView('AutoBot', 'F0', tuple(map(tuple, columns)), axis, pins)


def write_mark(directory, name, status):
    record = {'cell': 'AutoBot', 'pid': os.getpid(), 'status': status,
              'time': datetime.now(timezone.utc).isoformat(timespec='seconds')}
    with (directory / name).open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(record, stream, sort_keys=True, separators=(',', ':'))
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())


def exclusive_owner(attempt, reader, view, retain):
    """Return the C4501 owner hook. Only the common worker may call its run once."""
    attempt = Path(attempt)
    need(attempt.is_absolute() and attempt.parent.resolve(strict=True) == attempt.parent, 'attempt-location')
    need(callable(reader) and callable(retain), 'custody-callback')
    entered = False

    def owner(run):
        nonlocal entered
        need(not entered, 'owner-already-consumed')
        entered = True
        attempt.mkdir(mode=0o700)
        write_mark(attempt, 'START.json', 'reading-not-yet-entered')
        consumed = False

        def read_ab():
            nonlocal consumed
            need(not consumed, 'read-ab-already-consumed')
            consumed = True
            data, rep = reader()
            need(data['cell'] == view.cell and data['axis'] == view.axis and data['columns'] == view.columns,
                 'view-data-binding')
            return data, view, rep

        disposition = 'failed'
        try:
            result = run(read_ab)
            need(consumed, 'reader-not-consumed')
            retain(result)
            disposition = 'retained-awaiting-worker-exit'
        finally:
            write_mark(attempt, 'OWNER_RETURN.json', disposition)

    return owner


def make_owner(attempt, config_raw, manifest_raw, grant_raw, expected_grant_sha,
               view_raw, expected_view_sha, frozen_cl298, retain):
    """Called inside the custody driver after its independent bindings have been supplied."""
    require_environment()
    need(frozen_cl298 is not None, 'frozen-s0-writer-required')
    view = independent_view(view_raw, expected_view_sha)
    for path in (SOURCE, HERE / 'rebuild_s0_29i.py'):
        bound(path.read_bytes(), SOURCE_PINS[path], 'software-' + path.name)
    sys.path[:0] = [str(HERE), str(HERE.parent.parent.parent)]
    source = pinned_import(SOURCE)
    reader = source.make_reader(config_raw, manifest_raw, grant_raw, expected_grant_sha,
                                frozen_cl298=frozen_cl298)
    return exclusive_owner(attempt, reader, view, retain)
