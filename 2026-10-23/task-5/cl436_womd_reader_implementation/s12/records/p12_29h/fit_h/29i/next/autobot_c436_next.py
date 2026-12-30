"""CL436 custody boundary for the accepted AutoBot in-process consumer."""

import csv
import hashlib
import importlib
import importlib.util
import io
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[6]
COMMON = ROOT / 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next'
STAGE = COMMON / 'stage_r2'
TABLE = COMMON / 'records/deps_next.tsv'
TABLE_SHA = '4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01'
SOURCE_PINS = {
    (HERE / 'autobot_source_29i_r2.py'): 'd1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065',
    (HERE / 'rebuild_s0_29i.py'): '79deaa1cb487e2f09ff4793592397e88b00de0c06a5e33727bcd5ed0f1d1e3b3',
}
THREADS = ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS',
           'BLIS_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS')
VIEW_PURPOSE = 'P12 AutoBot independent F0 anchors'


def need(condition, code):
    if not condition:
        raise ValueError(code)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def bound_raw(raw, expected, code):
    need(type(raw) is bytes and type(expected) is str and re.fullmatch('[0-9a-f]{64}', expected)
         and sha(raw) == expected, code)
    return raw


def bound_file(path, expected):
    return bound_raw(path.read_bytes(), expected, 'software-' + path.name)


def require_environment():
    need(sys.flags.isolated and sys.flags.dont_write_bytecode, 'isolated-interpreter')
    need(all(os.environ.get(name) == '1' for name in THREADS)
         and os.environ.get('CUDA_VISIBLE_DEVICES') == '', 'worker-environment')
    need(not any(name in sys.modules for name in ('numpy', 'scipy', 'torch', 'cupy')),
         'numerical-libraries-preloaded')


def load_pins():
    """Review-bound ordinary sources. The Wayformer custody module is never loaded."""
    table = bound_file(TABLE, TABLE_SHA).decode('utf-8-sig')
    roles = {'common', 'wf_pinned_common', 'ab_io', 'ab_bridge', 'ab_pure'}
    pins = {ROOT / row['source']: row['sha256'] for row in csv.DictReader(io.StringIO(table), delimiter='\t')
            if row['role'] in roles}
    pins.update(SOURCE_PINS)
    for path, expected in pins.items():
        bound_file(path, expected)
    return pins


def pinned_import(name, path, pins):
    bound_file(path, pins[path])
    loaded = sys.modules.get(name)
    if loaded is not None:
        need(Path(loaded.__file__).resolve() == path, 'module-origin-' + name)
    else:
        spec = importlib.util.find_spec(name)
        need(spec is not None and spec.origin is not None and Path(spec.origin).resolve() == path,
             'module-origin-' + name)
    module = importlib.import_module(name)
    need(Path(module.__file__).resolve() == path, 'module-origin-' + name)
    return module


def load_common(pins):
    sys.path[:0] = [str(STAGE), str(COMMON)]
    return pinned_import('measured_next', COMMON / 'measured_next.py', pins)


def load_worker():
    require_environment()
    pins = load_pins()
    io_roots = [HERE, HERE.parent.parent.parent]
    sys.path[:0] = [str(path) for path in io_roots]
    measured = load_common(pins)
    entry = pinned_import('autobot_next_r2', STAGE / 'autobot_next_r2.py', pins)
    source = pinned_import('autobot_source_29i_r2', HERE / 'autobot_source_29i_r2.py', pins)
    need(entry.m is measured, 'common-instance')
    return entry, source


def distinct_fields(pairs):
    result = dict(pairs)
    need(len(result) == len(pairs), 'view-duplicate-field')
    return result


@dataclass(frozen=True)
class BoundView:
    cell: str
    name: str
    columns: tuple
    axis: tuple
    pins: tuple


def independent_view(raw, expected):
    obj = json.loads(bound_raw(raw, expected, 'external-view-digest'), object_pairs_hook=distinct_fields)
    need(type(obj) is dict and set(obj) == {'purpose', 'cell', 'name', 'columns', 'rows'}
         and (obj['purpose'], obj['cell'], obj['name']) == (VIEW_PURPOSE, 'AutoBot', 'F0'), 'view-scope')
    columns, rows = obj['columns'], obj['rows']
    need(type(columns) is list and len(columns) == 20 and type(rows) is list and rows
         and all(type(x) is list and len(x) == 2 and all(type(v) is str and v for v in x)
                 for x in columns + rows), 'view-fields')
    axis, pins = map(tuple, zip(*rows))
    need(len(set(axis)) == len(axis), 'view-axis-duplicate')
    return BoundView('AutoBot', 'F0', tuple(map(tuple, columns)), axis, pins)


def read_once_ab(reader, view):
    used = False

    def take():
        nonlocal used
        need(not used, 'read-ab-already-consumed')
        used = True
        data, rep = reader()
        need(data['cell'] == view.cell and data['axis'] == view.axis and data['columns'] == view.columns,
             'view-data-binding')
        return data, view, rep

    return take


def utc():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')


def write_new(path, record):
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(record, stream, sort_keys=True, separators=(',', ':'))
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())


def run_pending(attempt, entry, reader, view):
    attempt = Path(attempt)
    need(attempt.is_absolute() and attempt.parent.resolve(strict=True) == attempt.parent, 'attempt-location')
    attempt.mkdir(mode=0o700)
    pid = os.getpid()
    write_new(attempt / 'START.json', {'cell': 'AutoBot', 'pid': pid, 'time': utc()})
    report = {}
    try:
        return entry.autobot(read_once_ab(reader, view), report)
    finally:
        write_new(attempt / 'WORKER.json', {'cell': 'AutoBot', 'pid': pid, 'time': utc(), 'report': report})


def run_worker(attempt, config_raw, manifest_raw, grant_raw, expected_grant_sha,
               view_raw, expected_view_sha, frozen_cl298):
    """Production candidate. External custody supplies the reviewed bindings before any open."""
    need(frozen_cl298 is not None, 'frozen-s0-writer-required')
    view = independent_view(view_raw, expected_view_sha)
    entry, source = load_worker()
    reader = source.make_reader(config_raw, manifest_raw, grant_raw, expected_grant_sha,
                                frozen_cl298=frozen_cl298)
    return run_pending(attempt, entry, reader, view)


def read_admin(path):
    try:
        need(not path.is_symlink(), 'admin-symlink')
        return json.loads(path.read_bytes())
    except (FileNotFoundError, json.JSONDecodeError, UnicodeDecodeError):
        return None


def meter_projection(report):
    """Administrative handoff. The original report stays in the attempt directory."""
    metrics = ('seconds', 'tree_peak_rss_bytes', 'samples', 'misses', 'status')
    return {
        'terminal': report['terminal'],
        'worker_exit': report['worker_exit'],
        'sample_misses': report.get('sample_misses'),
        'stages': {name: {field: stage.get(field) for field in metrics}
                   for name, stage in report.get('stages', {}).items()},
    }


def finish_waited(child, attempt, after_wait):
    need(isinstance(child, subprocess.Popen), 'external-child')
    rc = child.wait()
    attempt = Path(attempt)
    start = read_admin(attempt / 'START.json')
    base = {'terminal': 'incomplete', 'worker_exit': rc}
    if not start or start.get('pid') != child.pid or start.get('cell') != 'AutoBot':
        return meter_projection(base)
    terminal = attempt / 'TERMINAL.json'
    need(not terminal.exists(), 'already-finalized')
    pending = read_admin(attempt / 'WORKER.json')
    if pending and pending.get('pid') == child.pid and pending.get('cell') == 'AutoBot':
        report = pending.get('report')
        if isinstance(report, dict) and report.get('terminal') == 'pending-external-exit':
            final = after_wait(report, rc)
        else:
            final = dict(base, reason='worker-report-incomplete')
    else:
        final = dict(base, reason='worker-report-unverified')
    write_new(terminal, {'cell': 'AutoBot', 'pid': child.pid, 'time': utc(), 'report': final})
    return meter_projection(final)


def wait_and_finalize(child, attempt):
    """External supervisor. Numerical work must be in the distinct, owned child."""
    def collect(report, rc):
        require_environment()
        measured = load_common(load_pins())
        return measured.after_wait(report, rc)

    return finish_waited(child, attempt, collect)
