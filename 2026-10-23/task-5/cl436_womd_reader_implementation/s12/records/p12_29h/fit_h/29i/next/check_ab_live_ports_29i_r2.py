"""New integration cases with fabricated ledgers. Previous checks are not invoked."""

import copy
import json
import sys
from dataclasses import asdict, replace
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
for directory in tuple(HERE.parents)[:3]:
    sys.path.insert(0, str(directory))

import autobot_parent_29i as parent
import autobot_source_29i as source
from autobot_p12 import InputError, SEEDS
from check_autobot_p12 import AXIS, INDICES, TOOLS, fixture, json_bytes


def require(label, observed, expected):
    print(f'{label}: observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise AssertionError(label)


def refuse(label, action, expected):
    try:
        action()
    except (InputError, FileExistsError, RuntimeError) as error:
        require(label, (type(error).__name__, str(error) if not isinstance(error, FileExistsError) else ''),
                expected)
    else:
        raise AssertionError(label)


def synthetic():
    files, permits = fixture()
    rows = [{'scenario_id': key, 'window_id': key, 'superset_index': idx} for key, idx in zip(AXIS, INDICES)]
    raw_cache = b'\n'.join(json_bytes(row) for row in reversed(rows)) + b'\n'
    cache_sha = source.digest(raw_cache)
    cache = dict(dir='/fixture/cache', index_sha256=cache_sha, expected_n=len(AXIS))
    cfg = dict(cache=cache, ledgers={}, s0_features={})
    for role, file in (('folds', 'FOLDS_WOMD.csv'), ('history', 'FEATURES_WOMD_HISTORY.csv')):
        cfg[role] = ['/fixture/features/' + file, permits[None, file].sha256]
    for seed in SEEDS:
        key = seed, 'HEADER.json'
        header = json.loads(files[key])
        header['cache_index_sha256'] = cache_sha
        files[key] = json_bytes(header)
        sha = source.digest(files[key])
        permits[key] = replace(permits[key], sha256=sha, first_read_sha256=sha)
        cfg['ledgers'][str(seed)] = {
            'dir': f'/fixture/ledger_{seed}',
            **{f'{role}_sha256': permits[seed, name].sha256 for role, name in (
                ('header', 'HEADER.json'), ('index', 'INDEX.json'), ('identities', 'ACTION_IDENTITIES.jsonl'))},
        }
        name = f'FEATURES_WOMD_S0_s{seed}.csv'
        cfg['s0_features'][str(seed)] = ['/fixture/features/' + name, permits[seed, name].sha256]
    files[source.CACHE_MEMBER] = raw_cache
    grants = [{'seed': seed, 'member': name, **asdict(value), 'whole_file_evidence_sha256': 'a' * 64}
              for (seed, name), value in permits.items()]
    grants.append(dict(seed=None, member='WINDOWS.jsonl', role='cache_index', sha256=cache_sha,
                       first_read_sha256=cache_sha, producer_sha256='b' * 64, whole_file_label_free=True,
                       whole_file_evidence_sha256='c' * 64))
    return cfg, files, dict(purpose=source.PURPOSE, tools=TOOLS, members=grants)


def admit(cfg, grants, pin=None):
    raw = json_bytes(grants)
    return source.parse_admission(cfg, raw, source.digest(raw) if pin is None else pin)


def source_cases():
    cfg, files, grants = synthetic()
    paths, permits, tools = admit(cfg, grants)
    location = {v: k for k, v in paths.items()}
    opens = []

    def read(path):
        opens.append(location[path])
        return files[location[path]]

    payload, rep = source.load_cell(cfg, paths, permits, tools, read)
    require('independent_axis_and_views', (payload['axis'], len(payload['columns']),
                                           len(rep['columns']), rep['positions']), (AXIS, 20, 36, (1,)))
    require('exact_once_scope', (len(opens), len(set(opens)), set(opens) == set(paths)), (21, 21, True))

    change = copy.deepcopy(grants)
    s3 = next(x for x in change['members'] if x['seed'] == SEEDS[-1] and x['role'] == 's0_features')
    s3['whole_file_label_free'] = False
    refuse('unproved_third_seed_stops_before_read', lambda: admit(cfg, change),
           ('InputError', 'whole_member_admission'))
    refuse('unapproved_grant_digest', lambda: admit(cfg, grants, '0' * 64),
           ('InputError', 'external_grant_digest'))

    change = copy.deepcopy(grants)
    shard = next(x for x in change['members'] if x['role'] == 'shard')
    shard['member'] = '../outside.npz'
    refuse('shard_path_escape', lambda: admit(cfg, change), ('InputError', 'shard_name'))

    unchanged = opens[:]
    cache = [(json.loads(line)) for line in files[source.CACHE_MEMBER].splitlines()]
    cache[0]['superset_index'] += 1
    raw = b'\n'.join(json_bytes(row) for row in cache)
    cfg['cache']['index_sha256'] = source.digest(raw)
    files[source.CACHE_MEMBER] = raw
    refuse('fold_and_cache_one_index_mismatch', lambda: source.load_cell(cfg, paths, permits, tools, read),
           ('InputError', 'fold_cache_index'))
    require('mismatched_axis_stops_before_ledgers', opens[len(unchanged):],
            [source.CACHE_MEMBER, (None, 'FOLDS_WOMD.csv')])
    return payload, rep


def parent_cases(payload, rep):
    view = SimpleNamespace(cell='AutoBot', name='F0', axis=payload['axis'], columns=payload['columns'])
    events = []
    shared_bank = object()
    common_cell = object()
    fit_stub = lambda cell, bank, side, selector: SimpleNamespace(blocks=(cell, bank, side is rep, selector))
    selector = object()
    parent.fit_actions = fit_stub

    def read():
        events.append('opened')
        return payload, rep

    def engine(supply, supplied_view, _, fit, __, ___, report):
        require('parent_supplies_pinned_view_once', (supply() is payload, supplied_view is view), (True, True))
        require('existing_fit_and_sidecar', fit(common_cell, shared_bank) == (common_cell, shared_bank, True, selector),
                True)
        report.update(stages={'read': {'seconds': 1, 'tree_peak_rss_bytes': 1024}})
        return {'fabricated_aggregate': 1}

    def publish(value):
        require('aggregate_publication', value, {'fabricated_aggregate': 1})
        events.append('published')

    def noop(*args):
        raise AssertionError('unrequested computation')

    common = parent.CommonRun(engine, view, noop, noop, noop, publish)
    with TemporaryDirectory() as root:
        work = Path(root).resolve()
        attempt = work / 'single'
        parent.run_exclusive(attempt, read, selector, common)
        require('one_cell_once', events, ['opened', 'published'])
        start, end = (json.loads((attempt / name).read_bytes()) for name in ('START.json', 'END.json'))
        require('parent_terminal_meter', (start['pid'] == end['pid'], end['status'],
                                          end['meter']['stages']['read']['tree_peak_rss_bytes']),
                (True, 'complete', 1024))
        refuse('duplicate_attempt_refused', lambda: parent.run_exclusive(attempt, read, selector, common),
               ('FileExistsError', ''))
        require('duplicate_no_io_or_publish', events, ['opened', 'published'])
        failure = replace(common, four=lambda *_: (_ for _ in ()).throw(RuntimeError('fabricated_error')))
        stopped = work / 'stopped'
        refuse('failure_stops', lambda: parent.run_exclusive(stopped, read, selector, failure),
               ('RuntimeError', 'fabricated_error'))
        require('failed_attempt_retained', json.loads((stopped / 'END.json').read_bytes())['status'], 'failed')
        require('failed_attempt_no_publish', events, ['opened', 'published'])


if __name__ == '__main__':
    parent_cases(*source_cases())
