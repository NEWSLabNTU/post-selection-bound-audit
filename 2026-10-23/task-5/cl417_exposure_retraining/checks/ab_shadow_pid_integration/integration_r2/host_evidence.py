"""Host side of the shadow observer/readback. Each mode consumes one exact receipt."""

import argparse
import csv
import json
import os
from pathlib import Path
import re
import runpy
import socket
import subprocess


COMMON_SHA = 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a'
LINKS_SHA = '5e9a30de497cd9ff93a315573d113a505ad99dadb7ba0ca7cc1c6b287e3a408f'
OBSERVER_SHA = 'e760d6ae246d0d1b1ea172320adbee26d0b916f282c9462ed70ea544fede9b34'
EXIT_SHA = '0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4'
GPU = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
HERE = Path(__file__).resolve().parent
ROLE = re.compile(r'(namespace_init|watcher|job|entry|worker_[0-9]+|controller|transport_witness)\Z')


def load_common(root):
    import hashlib

    path = root / 'control/shared_common.py'
    if path.resolve(strict=True) != path or not path.is_file() or path.stat().st_size > 512 * 1024:
        raise ValueError('canonical shared path and approval checker required')
    if hashlib.sha256(path.read_bytes()).hexdigest() != COMMON_SHA:
        raise ValueError('unbound shared path and approval checker')
    return runpy.run_path(str(path))


def bound_source(root, common, name, want):
    path = common['confined'](root, 'control/' + name)
    if common['digest'](common['exact_bytes'](path, 512 * 1024)) != want:
        raise ValueError(f'{name} differs from bound source')
    return path


def host_context(args):
    root = args.root
    if root.parent != Path('/home/thsxw/cl417_exposure/ab_shadow') or root / 'control' != HERE:
        raise ValueError('host-side entry is outside its own shadow control')
    common = load_common(root)
    lock = common['approved_lock'](root, args.lock_sha256, args.approval_sha256)
    if (socket.gethostname(), os.getuid(), os.readlink('/proc/self/ns/pid')) != (
            lock['site']['host'], lock['site']['uid'], lock['site']['observer_host_pid_ns']):
        raise ValueError('wrong host identity or PID view')
    if (lock['site']['nvidia_smi'], lock['site']['gpu_uuid']) != ('/usr/bin/nvidia-smi', GPU):
        raise ValueError('wrong query executable or physical GPU')

    def checked_receipt(name):
        receipt = common['checked_json'](common['confined'](root, name), args.receipt_sha256)
        if (receipt.get('attempt_id'), receipt.get('lock_sha256'), receipt.get('approval_sha256')) != (
                lock['attempt_id'], args.lock_sha256, args.approval_sha256):
            raise ValueError('controller receipt belongs to another authorization')
        return receipt

    return common, lock, checked_receipt


def observe(args, common, lock, read_receipt, links):
    receipt = read_receipt('records/host_entry.json')
    observer = bound_source(args.root, common, 'observe_shared_r2.py', OBSERVER_SHA)
    argv = links['r2_capture_argv'](args.root, args.lock_sha256, args.approval_sha256,
                                  receipt['job']['pid'], receipt['entry']['pid'], receipt['native_run_id'])
    if Path(argv[2]) != observer:
        raise ValueError('r2 invocation differs from the checked file')
    result = subprocess.run(argv, capture_output=True, timeout=args.query_seconds, check=False)
    if result.returncode != 0:
        return {'status': 'UNKNOWN', 'reason': 'r2 capture incomplete', 'returncode': result.returncode,
                'stdout': result.stdout.decode(errors='replace'), 'stderr': result.stderr.decode(errors='replace')}
    raw = json.loads(result.stdout)
    if (raw['capture_boot_id'] != receipt['boot_id'] or raw['attempt_id'] != lock['attempt_id']
            or raw['lock_sha256'] != args.lock_sha256):
        raise ValueError('r2 did not capture the controller-bound boot and attempt')
    for role in ('job', 'entry'):
        selected = ('pid', 'nspid', 'start_ticks', 'pid_namespace')
        wanted = [receipt[role][key] for key in selected]
        if any([raw[key][field] for field in selected] != wanted for key in (role, role + '_after')):
            raise ValueError(f'r2 birth identity differs for {role}')
        if raw[role]['pid_namespace'] != lock['site']['namespaces']['pid']:
            raise ValueError(f'{role} lies outside the locked private PID namespace')
    return raw


def independent_readback(args, common, lock, read_receipt, links):
    receipt = read_receipt('records/exit_births.json')
    first, latest = receipt['first_transport'], os.environ['SSH_CONNECTION']
    if not first or not latest or first == latest:
        raise ValueError('an independent SSH transport is required')
    exact = runpy.run_path(str(bound_source(args.root, common, 'exit_identity_r2.py', EXIT_SHA)))
    current = exact['host_view']()
    expected = receipt['host_view']
    if current != expected or current['unfiltered_proc'] is not True or current['pid_view'] != lock['site']['observer_host_pid_ns']:
        raise ValueError('independent procfs view differs')
    records = receipt['births']
    if 'namespace_init' not in records or any(not ROLE.fullmatch(role) for role in records):
        raise ValueError('missing or unrecognized controller roster')
    init = records['namespace_init']
    if init.get('nspid') != [init['pid'], 1] or init.get('pidns') != lock['site']['namespaces']['pid']:
        raise ValueError('identity does not name the private PID 1')
    if len({row['pid'] for row in records.values()}) != len(records):
        raise ValueError('ambiguous host PID roster')
    results = {role: exact['inspect_exit'](birth, expected) for role, birth in records.items()}
    result = subprocess.run(['/usr/bin/nvidia-smi', '--query-compute-apps=pid,gpu_uuid', '--format=csv,noheader,nounits'],
                            capture_output=True, text=True, timeout=args.query_seconds, check=False, env={'LC_ALL': 'C'})
    rows = [[item.strip() for item in row] for row in csv.reader(result.stdout.splitlines()) if row]
    complete = (result.returncode == 0 and not result.stderr and exact['host_view']() == expected
                and all(len(row) == 2 and row[0].isascii() and row[0].isdecimal()
                        and links['GPU_UUID'].fullmatch(row[1]) for row in rows))
    remaining = {int(row[0]) for row in rows if len(row) == 2 and row[0].isdigit() and row[1] == GPU}
    original_view = links['View'](expected['boot_id'], expected['pid_view'], expected['unfiltered_proc'])
    births = {role: links['HostProcess'](row['pid'], row['ticks'], row['boot_id'], row['uid'], (row['uid'],) * 4,
                                         row['sid']) for role, row in records.items()}
    state = links['independent_exit'](original_view, original_view, first, latest, births, results, complete, remaining)
    return {'status': state, 'attempt_id': lock['attempt_id'], 'identities': results, 'approved_uuid': GPU,
            'nvml': {'returncode': result.returncode, 'stdout': result.stdout, 'stderr': result.stderr,
                     'query_bound': complete}, 'transport': latest}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=('observe', 'independent-readback'))
    parser.add_argument('root', type=Path)
    for key in ('lock-sha256', 'approval-sha256', 'receipt-sha256'):
        parser.add_argument('--' + key, required=True)
    parser.add_argument('--query-seconds', type=int, required=True)
    args = parser.parse_args()
    try:
        if not 0 < args.query_seconds <= 120:
            raise ValueError('unbound evidence query window')
        common, lock, receipt = host_context(args)
        links = runpy.run_path(str(bound_source(args.root, common, 'shadow_links.py', LINKS_SHA)))
        action = observe if args.mode == 'observe' else independent_readback
        result = action(args, common, lock, receipt, links)
    except (KeyError, OSError, TypeError, ValueError, subprocess.SubprocessError) as exc:
        result = {'status': 'UNKNOWN', 'reason': str(exc)}
    print(json.dumps(result, sort_keys=True))
    return 2 if result.get('status') == 'UNKNOWN' else 0


if __name__ == '__main__':
    raise SystemExit(main())
