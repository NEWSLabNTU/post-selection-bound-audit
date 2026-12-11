"""Pre-consumption entry for the prepared private CL417 shadow namespace."""

import argparse
import hashlib
import os
from pathlib import Path
import runpy
import socket
import stat
import sys

INNER_SHA = 'ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310'
COMMON_SHA = 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a'
EXTRA_ROLES = {'control/start_shadow_r3.py', 'control/start_shared.py', 'control/shared_common.py',
               'control/host_evidence.py', 'control/shadow_links.py', 'control/shadow_proc.py',
               'control/observe_shared_r2.py', 'control/check_shared_r2.py', 'control/exit_identity_r2.py',
               'control/supervise_private_scope.py', 'control/shadow_proc_base.py', 'control/identity_broker.py'}


def checked_role(root, common, key, sha):
    path = common['confined'](root, key)
    if common['digest'](common['exact_bytes'](path, 512 * 1024)) != sha:
        raise ValueError(f'shadow role differs: {key}')
    return path


def preflight(root, lock_sha, approval_sha):
    if root.parent != Path('/home/thsxw/cl417_exposure/ab_shadow') or Path(__file__).resolve() != root / 'control/start_shadow_r3.py':
        raise ValueError('canonical prepared shadow entry required')
    helper = root / 'control/shared_common.py'
    if helper.resolve(strict=True) != helper or not helper.is_file() or helper.stat().st_size > 512 * 1024:
        raise ValueError('canonical approval checker required')
    if hashlib.sha256(helper.read_bytes()).hexdigest() != COMMON_SHA:
        raise ValueError('approval checker differs from the original')
    common = runpy.run_path(str(helper))
    lock = common['approved_lock'](root, lock_sha, approval_sha)
    site = lock['site']
    if (socket.gethostname(), os.geteuid()) != (site['host'], site['uid']):
        raise ValueError('wrong shadow host or account')
    private_pid_view = os.readlink('/proc/self/ns/pid')
    if private_pid_view != site['namespaces']['pid'] or private_pid_view == site['observer_host_pid_ns']:
        raise ValueError('pre-existing and approved private PID view required')

    binding = lock['shadow_pid_integration_r3']
    pins = binding['role_sha256']
    if (set(pins) != EXTRA_ROLES or pins['control/start_shared.py'] != INNER_SHA
            or pins['control/shared_common.py'] != COMMON_SHA):
        raise ValueError('complete exact integration roles required')
    roles = {key: checked_role(root, common, key, sha) for key, sha in pins.items()}
    receipt = common['checked_json'](common['confined'](root, 'records/controller_ready.json'), binding['controller_ready_sha256'])
    if (receipt['attempt_id'], receipt['private_pid_view'], receipt['host_pid_view'], receipt['supervisor_sha256']) != (
            lock['attempt_id'], private_pid_view, site['observer_host_pid_ns'], pins['control/supervise_private_scope.py']):
        raise ValueError('supervisor receipt is not for this prepared scope')
    if (receipt['pid1_inner'], receipt['host_projection'], receipt['launch_interlock'], receipt['transport_watch']) != (
            1, 'LIMITED_PEERCRED_RPC', 'READY', 'READY'):
        raise ValueError('supervision or host data projection is incomplete')
    before = common['checked_json'](common['confined'](root, 'records/predecessor_exit.json'), binding['predecessor_exit_sha256'])
    if (before['attempt_id'], before['state'], before['host_pid_view']) != (
            lock['attempt_id'], 'GONE', site['observer_host_pid_ns']):
        raise ValueError('bound synthetic predecessor closure required')
    for relative in ('shadow_predecessor/code/job/job.pid', 'shadow_predecessor/code/job/terminal.json'):
        checked_role(root, common, relative, before['files_sha256'][relative])

    if (receipt['live_namespaces'] != {name: site['namespaces'][name] for name in ('pid', 'mnt', 'net')}
            or os.path.lexists(root / 'control/host_proc')):
        raise ValueError('unbound namespaces or broad host-dataset projection')
    env = lock['execution_environment']
    for key, value in (('CL417_HOST_PID_VIEW', site['observer_host_pid_ns']),
                       ('CL417_HOST_WITNESS_PID', str(receipt['host_witness_pid'])),
                       ('CL417_HOST_WITNESS_TICKS', str(receipt['host_witness_ticks']))):
        if env[key] != value or os.environ.get(key) != value:
            raise ValueError(f'shadow witness binding differs: {key}')
    gate = common['confined'](root, 'control/launch_gate.lock').lstat()
    if not stat.S_ISREG(gate.st_mode) or gate.st_nlink != 1 or gate.st_uid != os.getuid():
        raise ValueError('launch interlock is not owned and exclusive')
    if any(os.path.lexists(root / flag) for flag in ('control/launch_hold.json', 'records/transport_lost.json')):
        raise ValueError('launch hold is already latched')
    # Prove the live host and private /proc join before letting the inner entry consume anything.
    bridge = runpy.run_path(str(roles['control/shadow_proc.py']))['Bridge'](root)
    if not bridge.host_is_current():
        raise ValueError('the bound host birth has changed')
    return roles['control/start_shared.py']


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('root', type=Path)
    parser.add_argument('--lock-sha256', required=True)
    parser.add_argument('--approval-sha256', required=True)
    args = parser.parse_args()
    try:
        entry = preflight(args.root, args.lock_sha256, args.approval_sha256)
    except (KeyError, OSError, TypeError, ValueError) as exc:
        sys.exit(f'STOP before attempt consumption: {exc}')
    runpy.run_path(str(entry), run_name='__main__')


if __name__ == '__main__':
    main()
