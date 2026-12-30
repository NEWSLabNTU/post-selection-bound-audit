"""New synthetic read boundary and real external child exit. No fitting or site I/O."""

import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import autobot_c436_next as ab

CHILD = r"""
import json,os,sys
from pathlib import Path
d=Path(sys.argv[1])
d.mkdir()
pid=os.getpid()
(d/'START.json').write_text(json.dumps({'cell':'AutoBot','pid':pid}),encoding='utf-8')
report={'terminal':'pending-external-exit','completed':['AB','none','A','B'],
        'failure_class':None,'failed_stages':[],'unmeasured':[],'sample_misses':0,
        'stages':{'total':{'seconds':1,'tree_peak_rss_bytes':1024,'samples':2,'misses':0,'status':'ok'}}}
(d/'WORKER.json').write_text(json.dumps({'cell':'AutoBot','pid':pid,'report':report}),encoding='utf-8')
print('ready',flush=True)
sys.stdin.readline()
sys.exit(int(sys.argv[2]))
"""


def require(label, actual, expected):
    print(f'{label}: observed={actual!r} expected={expected!r}', flush=True)
    if actual != expected:
        raise AssertionError(label)


def refuse(label, action, expected):
    try:
        action()
    except (ValueError, FileExistsError) as error:
        actual = (type(error).__name__, str(error) if not isinstance(error, FileExistsError) else '')
        require(label, actual, expected)
    else:
        raise AssertionError(label)


def verify_direct_connection(entry, source):
    np = entry.np
    import autobot_p12
    frozen = autobot_p12.VIEWS
    axis = ('window-full-only', 'window-replaceable')
    pins = ('independent-anchor-A', 'independent-anchor-B')
    document = dict(purpose=ab.VIEW_PURPOSE, cell='AutoBot', name='F0',
                    columns=frozen['all'], rows=tuple(zip(axis, pins)))
    raw = json.dumps(document).encode()
    view = ab.independent_view(raw, ab.sha(raw))
    all_x = np.zeros(20, np.float64)
    rep_x = np.zeros((1, 36), np.float64)
    v0 = 3
    all_x[frozen['all'].index(('v0', 'm/s'))] = v0
    rep_x[0, frozen['replacement'].index(('v0', 'm/s'))] = v0
    rows = (
        dict(fold=1, actions=(('S0', None, None),), x=all_x),
        dict(fold=2, actions=(('S0', None, None), ('R', 'out', 'in')), x=all_x),
    )
    base = dict(cell='AutoBot', axis=axis, columns=frozen['all'], seeds=tuple((s, rows) for s in ('06', '07', '08')))
    rep = dict(keys=axis[1:], positions=(1,), folds=(2,), columns=frozen['replacement'],
               seeds=tuple((s, rep_x) for s in ('06', '07', '08')))
    trace = object()
    accesses = []

    def fixture_read():
        accesses.append('read')
        return base, rep

    def stop_after_read(take, reduce_world, report):
        data, got, side = take()
        require('legal_view_and_original_support', (data is base, got is view, got.axis, got.pins, side[0]),
                (True, True, axis, pins, axis[1:]))
        require('replacement_shape_and_speed', (side[1].shape, side[2].tolist()), ((1, 36), [v0]))
        refuse('second_read_rejected_at_boundary', take, ('ValueError', 'read-ab-already-consumed'))
        report.update(terminal='pending-external-exit', completed=['AB', 'none', 'A', 'B'])
        return {'AB': (SimpleNamespace(traces=trace), None)}

    def source_factory(config, manifest, grant, grant_sha, *, frozen_cl298):
        require('rebuilt_reader_is_selected', (config, manifest, grant, grant_sha, frozen_cl298),
                (b'cfg', b'manifest', b'grant', 'grant-pin', HERE))
        return fixture_read

    real_job = entry.m._job
    real_load = ab.load_worker
    real_make = source.make_reader
    try:
        entry.m._job = stop_after_read
        ab.load_worker = lambda: (entry, source)
        source.make_reader = source_factory
        with TemporaryDirectory() as tmp:
            attempt = Path(tmp).resolve() / 'ab-one'
            args = (attempt, b'cfg', b'manifest', b'grant', 'grant-pin', raw, ab.sha(raw), HERE)
            result = ab.run_worker(*args)
            require('same_call_traces_preserved', result['AB'][0].traces is trace, True)
            require('one_materialization', accesses, ['read'])
            require('only_pending_inside_worker', (
                json.loads((attempt / 'WORKER.json').read_bytes())['report']['terminal'],
                (attempt / 'TERMINAL.json').exists()), ('pending-external-exit', False))
            refuse('duplicate_attempt_no_second_materialization', lambda: ab.run_worker(*args), ('FileExistsError', ''))
            require('duplicate_no_input_io', accesses, ['read'])
        refuse('wrong_external_digest', lambda: ab.independent_view(raw, '0' * 64),
               ('ValueError', 'external-view-digest'))
        reverse = json.dumps(dict(document, rows=tuple(reversed(document['rows'])))).encode()
        refuse('independent_axis_mismatch',
               ab.read_once_ab(fixture_read, ab.independent_view(reverse, ab.sha(reverse))),
               ('ValueError', 'view-data-binding'))
    finally:
        source.make_reader = real_make
        ab.load_worker = real_load
        entry.m._job = real_job


def verify_true_wait(measured):
    with TemporaryDirectory() as tmp:
        work = Path(tmp).resolve()
        for target, expect in ((0, 'ok'), (7, 'incomplete')):
            attempt = work / str(target)
            seen = []
            with subprocess.Popen((sys.executable, '-IB', '-c', CHILD, str(attempt), str(target)),
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                  text=True) as child:
                require('fixture_child_ready', child.stdout.readline().strip(), 'ready')
                require('pending_file_while_child_live', (child.poll(), (attempt / 'TERMINAL.json').exists()),
                        (None, False))

                def after_wait(report, code):
                    seen.append((child.returncode, code))
                    return measured.after_wait(report, code)

                child.stdin.write('\n')
                child.stdin.flush()
                final = ab.finish_waited(child, attempt, after_wait)
                require('wait_boundary_and_real_exit', (seen, final['terminal'], final['worker_exit']),
                        ([(target, target)], expect, target))
                require('administrative_projection', tuple(sorted(final)),
                        ('sample_misses', 'stages', 'terminal', 'worker_exit'))
                require('fixture_stderr_empty', child.stderr.read(), '')
                refuse('cannot_finalize_twice', lambda: ab.finish_waited(child, attempt, after_wait),
                       ('ValueError', 'already-finalized'))
                require('after_wait_called_once', seen, [(target, target)])


def main():
    entry, source = ab.load_worker()
    require('reviewed_consumer_pin', ab.sha(Path(entry.__file__).read_bytes()),
            '241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c')
    require('reviewed_rebuilt_source_pin', ab.sha(Path(source.__file__).read_bytes()),
            'd1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065')
    verify_direct_connection(entry, source)
    verify_true_wait(entry.m)


if __name__ == '__main__':
    main()
