"""Per-window CPU-gate evidence records for the sharded, seed-bound CL807 gate (dispatch 46d78c38, section 3).

A shard computes the evidence of one window into its own record; the merge adds the records in registered
order with Counter.update, which keeps zero-valued keys exactly as the single-process loop does.
"""

from collections import Counter
import json
import os
from pathlib import Path

from wfledger.storage import canonical, digest


SCHEMA = 'cl807-cpu-window-v1'
COUNTERS = ('zero', 'positive', 'markers')
SCOPE_SETS = {'rehearsal': ('rehearsal',), 'production': ('production',), 'both': ('rehearsal', 'production')}


def need(condition, why):
    if not condition:
        raise ValueError(why)


def scope_list(scopes):
    need(scopes in SCOPE_SETS, f'unknown scope set: {scopes}')
    return SCOPE_SETS[scopes]


def assigned(steps, shard, shards):
    need(isinstance(shards, int) and isinstance(shard, int) and shards >= 1 and 0 <= shard < shards,
         f'invalid shard {shard} of {shards}')
    return [(position, wid) for position, wid in enumerate(steps) if position % shards == shard]


def record_name(scope, wid):
    return f'{scope}_{wid}.json'


def make_record(identity, scope, position, wid, ordinal, zero, positive, markers, groups, pseudo):
    body = dict(schema=SCHEMA, identity=identity, scope=scope, position=position, window_id=wid, ordinal=ordinal,
                zero=dict(zero), positive=dict(positive), markers=dict(markers), groups=groups, pseudo=pseudo)
    return dict(body, body_sha256=digest(canonical(body)))


def _sync_dir(directory):
    handle = os.open(directory, os.O_RDONLY)
    try:
        os.fsync(handle)
    finally:
        os.close(handle)


def clear_stale(directory, scope, wid):
    """Remove unfinished temporary files of one window left by a stopped shard; a committed record is untouched."""
    prefix = '.' + record_name(scope, wid) + '.'
    for path in Path(directory).iterdir():
        if path.name.startswith(prefix) and path.name.endswith('.tmp'):
            os.unlink(path)


def commit_record(directory, record):
    directory = Path(directory)
    final = directory / record_name(record['scope'], record['window_id'])
    temporary = directory / f'.{final.name}.{os.getpid()}.tmp'
    data = canonical(record) + b'\n'
    with temporary.open('xb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.link(temporary, final)  # refuses an existing record of the same window
    os.unlink(temporary)
    _sync_dir(directory)
    if final.read_bytes() != data:
        raise ValueError(f'committed record readback differs: {final}')
    return final


def load_record(path, identity, scope, wid, position, ordinal):
    path = Path(path)
    raw = path.read_bytes()
    need(raw.endswith(b'\n'), f'per-window record is not a complete commit: {path}')
    try:
        record = json.loads(raw)
    except ValueError as error:
        raise ValueError(f'per-window record is not complete JSON: {path}') from error
    need(isinstance(record, dict) and 'body_sha256' in record, f'per-window record has no body digest: {path}')
    body = {key: value for key, value in record.items() if key != 'body_sha256'}
    need(record['body_sha256'] == digest(canonical(body)), f'per-window record digest differs: {path}')
    need(canonical(record) + b'\n' == raw, f'per-window record bytes are not canonical: {path}')
    need((record['schema'], record['identity'], record['scope'], record['window_id'], record['position'], record['ordinal'])
         == (SCHEMA, identity, scope, wid, position, ordinal),
         f'per-window record identity, scope, window, position or cache ordinal differs: {path}')
    for name in COUNTERS:
        values = record[name]
        need(isinstance(values, dict) and all(isinstance(k, str) and type(v) is int for k, v in values.items()),
             f'per-window {name} counts are not integer maps: {path}')
    need(type(record['groups']) is int and type(record['pseudo']) is int, f'per-window totals are not integers: {path}')
    return record


def expected_names(steps_by_scope):
    names = {}
    for scope, steps in steps_by_scope.items():
        for position, wid in enumerate(steps):
            name = record_name(scope, wid)
            need(name not in names, f'registered window repeats inside scope {scope}: {wid}')
            names[name] = (scope, position, wid)
    return names


def check_directory(directory, steps_by_scope):
    """Coverage: exactly one committed record per registered window of each merged scope, nothing else."""
    expected = expected_names(steps_by_scope)
    present = sorted(p.name for p in Path(directory).iterdir())
    leftovers = [name for name in present if name.startswith('.')]
    need(not leftovers, f'unfinished temporary records remain: {leftovers[:5]}')
    extra = sorted(set(present) - set(expected))
    missing = sorted(set(expected) - set(present))
    need(not extra, f'extra or repeated per-window records: {extra[:5]}')
    need(not missing, f'missing per-window records: {missing[:5]}')
    return expected


def merge_scope(directory, identity, scope, steps, ordinals):
    zero, positive, markers = Counter(), Counter(), Counter()
    groups, pseudo, windows = 0, 0, 0
    for position, wid in enumerate(steps):
        record = load_record(Path(directory) / record_name(scope, wid), identity, scope, wid, position, ordinals[wid])
        zero.update(record['zero'])
        positive.update(record['positive'])
        markers.update(record['markers'])
        groups += record['groups']
        pseudo += record['pseudo']
        windows += 1
    return zero, positive, markers, groups, pseudo, windows
