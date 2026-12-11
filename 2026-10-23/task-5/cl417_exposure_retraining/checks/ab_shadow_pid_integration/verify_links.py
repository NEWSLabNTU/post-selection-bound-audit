"""Exercise only the new connections with in-memory process and GPU fixtures."""

from dataclasses import replace
import hashlib
import json

from shadow_links import (Birth, HostProcess, InnerBirth, View, active_entry_on_gpu, independent_exit,
                          job_owner, owned_birth, r2_capture_argv, stop_document, supervisor_step, watcher_owner)


BOOT = '11111111-2222-3333-4444-555555555555'
ATTEMPT = 'cl417-ab-rehearsal-local-offline'
ROOT = '/home/thsxw/cl417_exposure/ab_shadow/' + ATTEMPT
UID = 1000090
PRIVATE = 'pid:[2002]'
CGROUP = '0::/local-synthetic-scope\n'
VIEW = View(BOOT, 'pid:[2001]', True)
HOST = HostProcess(4321, 7021, BOOT, UID, (UID,) * 4, 4321)
ENTRY = Birth(HOST, PRIVATE, (4321, 3), CGROUP, ATTEMPT, 4319)
INNER = InnerBirth(3, 7021, BOOT, PRIVATE)
GPU = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
ROW = (GPU, '4321', '456', 'synthetic-entry')
RUN = 'c' * 32


def check(item, observed, expected):
    print(json.dumps({'item': item, 'observed': observed, 'expected': expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise SystemExit(1)


def expected_refusal(function, *args):
    try:
        function(*args)
    except ValueError:
        return 'REFUSED'
    return 'ACCEPTED'


def test_identity():
    conditions = (VIEW, ATTEMPT, PRIVATE, CGROUP, UID, INNER, ENTRY)
    check('host and inner birth plus original GPU row', active_entry_on_gpu(*conditions, ENTRY, [ROW], GPU),
          ('MATCH', ROW))
    check('same raw PID with changed birth clock', owned_birth(*conditions, replace(ENTRY, host=replace(HOST, ticks=7022))),
          'UNKNOWN')
    check('only claimed attempt differs', owned_birth(VIEW, ATTEMPT + '-different', PRIVATE, CGROUP, UID, INNER,
                                                    ENTRY, ENTRY), 'MISMATCH')
    check('stable PID but only GPU UUID differs', active_entry_on_gpu(*conditions, ENTRY,
          [(GPU[:-1] + '0', *ROW[1:])], GPU), ('MISMATCH', None))
    check('only after-read is missing', active_entry_on_gpu(*conditions, None, [ROW], GPU), ('UNKNOWN', None))


def test_owner():
    check('watcher sees original directory UID', watcher_owner(VIEW, HOST.pid, HOST, HOST), UID)
    check('job sees all UIDs', job_owner(VIEW, HOST.pid, HOST, HOST), [UID])
    check('watcher missing owner stays None', watcher_owner(VIEW, HOST.pid, HOST, None), None)
    check('job missing owner takes owner_unknown path', expected_refusal(job_owner, VIEW, HOST.pid, HOST, None),
          'REFUSED')


def test_supervision():
    state = dict(limit=2580, grace_seconds=90, disconnected_at=None, watcher_returned=True, receipt_bound=True,
                 live_private_tree=True, live_bound_entry=True, r2_called=False, stop_published=False)
    def route(elapsed, **overrides):
        return supervisor_step(elapsed=elapsed, **(state | overrides))

    check('watcher has returned but live tree still supervised', route(150), ('CAPTURE_R2', 'CONTINUE_SUPERVISION'))
    check('one missing sequence receipt defers r2', route(150, receipt_bound=False), ('CONTINUE_SUPERVISION',))
    check('action deadline requests native stop', route(2580), ('HOLD_FURTHER_LAUNCH', 'REQUEST_BOUND_ENTRY_STOP'))
    check('verified early disconnect also requests stop', route(151, disconnected_at=151),
          ('HOLD_FURTHER_LAUNCH', 'REQUEST_BOUND_ENTRY_STOP'))
    check('prior stop request is not repeated', route(151, disconnected_at=150, stop_published=True),
          ('WAIT_FOR_BOUND_STOP',))
    check('fallback leaves 30 seconds in the exit reserve in this fixture', route(2670),
          ('CLOSE_OWNED_NAMESPACE', 'WAIT_INDEPENDENT_READBACK'))
    check('no verified entry only holds further launch', route(151, disconnected_at=151, live_bound_entry=False),
          ('HOLD_FURTHER_LAUNCH',))


def test_r2_and_stop():
    args = (ROOT, 'a' * 64, 'b' * 64, 4319, 4321, RUN)
    argv = r2_capture_argv(*args)
    check('r2 invocation uses host PID values and exact native run ID', argv[2:],
          [ROOT + '/control/observe_shared_r2.py', ROOT, '--lock-sha256', 'a' * 64,
           '--approval-sha256', 'b' * 64, '--job-pid', '4319', '--entry-pid', '4321', '--run-id', RUN])
    check('r2 refuses absolute path outside shadow', expected_refusal(r2_capture_argv, '/' + ATTEMPT, *args[1:]), 'REFUSED')

    base = {'fields': {'run_identity': {'value': ATTEMPT},
                       'controlled_stop': {'value': {'control_path': ROOT + '/control/exact_stop.json'}}}}
    config = json.dumps(base).encode()
    sha = hashlib.sha256(config).hexdigest()
    record = {'run_identity': ATTEMPT, 'run_id': RUN, 'branch_id': 'synthetic-branch', 'config_file_sha256': sha}
    path, request = stop_document(ROOT, config, sha, record, 'offline-stop')
    check('authorized stop shape derived from bound config and run', (str(path), request),
          (ROOT + '/control/exact_stop.json', {'schema': 'cl99-stop-request-v1', 'run_identity': ATTEMPT,
           'run_id': RUN, 'branch_id': 'synthetic-branch', 'request_id': 'offline-stop'}))
    check('sole changed run-record config SHA refuses',
          expected_refusal(stop_document, ROOT, config, sha, record | {'config_file_sha256': '0' * 64}, 'offline-stop'),
          'REFUSED')


def test_independent_readback():
    births = {'namespace_init': replace(HOST, pid=4317, ticks=7018), 'entry': HOST}
    results = {role: {'pid': process.pid, 'expected_ticks': process.ticks, 'state': 'gone',
               'view': {'boot_id': BOOT, 'pid_view': VIEW.namespace, 'unfiltered_proc': True},
               'pid_directory_observations': [None, None]} for role, process in births.items()}
    args = VIEW, VIEW, 'source-transport', 'independent-transport', births
    check('independent same-view readback and no owned GPU PID', independent_exit(*args, results, True, {12345}), 'GONE')
    check('only entry receipt now reports PID reused', independent_exit(*args,
          results | {'entry': results['entry'] | {'state': 'pid_reused'}}, True, {12345}), 'UNKNOWN')
    check('only source connection reused', independent_exit(*args[:3], args[2], births, results, True, {12345}), 'UNKNOWN')
    check('only owned PID remains in compute table', independent_exit(*args, results, True, {HOST.pid}), 'UNKNOWN')


if __name__ == '__main__':
    test_identity()
    test_owner()
    test_supervision()
    test_r2_and_stop()
    test_independent_readback()
