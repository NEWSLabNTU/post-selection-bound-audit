"""Acceptance only for the new C4501 owner callback; all members are fabricated."""

import hashlib
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import autobot_c436_owner as ab


def require(label, observed, expected):
    print(f'{label}: observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise AssertionError(label)


def refuse(label, action, expected):
    try:
        action()
    except (ValueError, FileExistsError) as error:
        code = str(error) if not isinstance(error, FileExistsError) else ''
        require(label, (type(error).__name__, code), expected)
    else:
        raise AssertionError(label)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    control = ab.bind_supervisor()
    require('actual_common_supervisor', sha(Path(control.__file__).read_bytes()),
            '1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad')
    actual = control._entry('AutoBot')
    require('actual_one_autobot_consumer', (actual.__name__, sha(Path(actual.__code__.co_filename).read_bytes())),
            ('autobot', '241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c'))
    sys.path[:0] = [str(HERE), str(HERE.parent.parent.parent)]
    source = ab.pinned_import(ab.SOURCE)
    require('third_s0_reader_version', sha(Path(source.__file__).read_bytes()),
            'd1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065')
    from autobot_p12 import VIEWS
    pins = ('origin-anchor-a', 'origin-anchor-b')
    axis = ('fixture-a', 'fixture-b')
    document = dict(purpose=ab.VIEW_PURPOSE, cell='AutoBot', name='F0',
                    columns=VIEWS['all'], rows=tuple(zip(axis, pins)))
    raw = json.dumps(document).encode()
    data = dict(cell='AutoBot', axis=axis, columns=VIEWS['all'])
    rep = dict(positions=(1,), columns=VIEWS['replacement'])
    trace = object()
    original_result = {'AB': (SimpleNamespace(traces=trace), object())}
    events, views = [], []
    parse_view = ab.independent_view

    def capture_view(payload, expected):
        view = parse_view(payload, expected)
        views.append(view)
        return view

    def open_fabricated():
        events.append('read')
        return data, rep

    def install(config, manifest, grant, pin, *, frozen_cl298):
        if pin == 'mismatched-fixture-pin':
            raise ValueError('external_grant_digest')
        require('reviewed_reader_arguments', (config, manifest, grant, pin, frozen_cl298),
                (b'config', b'manifest', b'grant', 'fixture-grant-pin', HERE))
        return open_fabricated

    def run(read_ab):
        events.append('common-run')
        supplied, view, sidecar = read_ab()
        require('reader_tuple_identity', (supplied is data, view is views[-1], sidecar is rep),
                (True, True, True))
        require('independent_view_and_two_supports', (view.pins, view.axis, len(view.columns),
                                                     len(sidecar['columns']), sidecar['positions']),
                (pins, axis, 20, 36, (1,)))
        refuse('callback_once_even_inside_single_run', read_ab, ('ValueError', 'read-ab-already-consumed'))
        return original_result

    def retain(result):
        events.append('retained')
        require('same_result_and_traces_in_owner', (result is original_result, result['AB'][0].traces is trace),
                (True, True))

    with TemporaryDirectory() as tmp, patch.object(source, 'make_reader', side_effect=install), \
            patch.object(ab, 'independent_view', side_effect=capture_view):
        work = Path(tmp).resolve()
        args = (b'config', b'manifest', b'grant', 'fixture-grant-pin', raw, sha(raw), HERE, retain)
        attempt = work / 'single'
        owner = ab.make_owner(attempt, *args)
        owner(run)
        require('single_common_call_and_original_read', events, ['common-run', 'read', 'retained'])
        marker = json.loads((attempt / 'OWNER_RETURN.json').read_bytes())
        require('owner_never_finalizes_worker', (marker['status'], (attempt / 'TERMINAL.json').exists()),
                ('retained-awaiting-worker-exit', False))
        refuse('owner_not_reusable', lambda: owner(run), ('ValueError', 'owner-already-consumed'))
        refuse('exclusive_directory_not_reusable', lambda: ab.make_owner(attempt, *args)(run), ('FileExistsError', ''))
        require('duplicate_has_no_read_or_result', events, ['common-run', 'read', 'retained'])
        bad = work / 'bad-binding'
        refuse('grant_rejects_before_attempt', lambda: ab.make_owner(
            bad, *args[:3], 'mismatched-fixture-pin', *args[4:]), ('ValueError', 'external_grant_digest'))
        require('no_attempt_on_bad_binding', bad.exists(), False)
        refuse('external_view_sha_mismatch', lambda: ab.make_owner(
            bad, *args[:5], '0' * 64, *args[6:]), ('ValueError', 'external-view-digest'))


if __name__ == '__main__':
    main()
