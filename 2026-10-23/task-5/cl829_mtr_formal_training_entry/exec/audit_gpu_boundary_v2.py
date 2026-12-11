"""Audit a saved v2 strace. Refuse ambiguous writes, IPC ownership or PID coverage."""

import argparse
import ast
import hashlib
import json
import re
from pathlib import Path, PurePosixPath

from check_recovery_trace import FD_MUTATIONS, MUTATIONS, PROCESS_CALLS, READ_CALLS
from gpu_boundary_v2_layout import DEVICES, REPLICA, TASK, within


IPC = {'shmget', 'shmat', 'shmdt', 'shmctl', 'msgget', 'msgsnd', 'msgrcv', 'msgctl',
       'semget', 'semop', 'semtimedop', 'semctl', 'ipc', 'mq_open', 'mq_unlink'}
FD_WRITES = {'write', 'writev', 'pwrite64', 'pwritev', 'pwritev2', 'sendfile', 'copy_file_range',
             'splice', 'vmsplice', 'tee', *FD_MUTATIONS}
INPUT_H5 = '/home/thsxw/labdrive_home/cl820_sample1024/0.h5'
OLD_CACHE = '/home/thsxw/.nv'


def quoted(text):
    return [ast.literal_eval(item) for item in re.findall(r'"(?:[^"\\]|\\.)*"', text)]


def fd_paths(text):
    return re.findall(r'(?:\d+|AT_FDCWD)<(/[^<>]+)(?:<[^<>]+>)?>', text)


def trace_records(rows):
    pending = {}
    for number, line in enumerate(rows, 1):
        match = re.fullmatch(r'(\d+)\s+\d+\.\d+\s+(.*)', line)
        if not match:
            raise ValueError(f'Unparsed trace framing at {number}')
        pid, body = int(match[1]), match[2]
        if body.endswith('<unfinished ...>'):
            if pid in pending:
                raise ValueError(f'Unfinished call overlap at {number}')
            pending[pid] = body.removesuffix('<unfinished ...>')
            continue
        resumed = re.fullmatch(r'<\.\.\. (\w+) resumed>(.*)', body)
        if resumed:
            original = pending.pop(pid, None)
            if original is None or not original.startswith(resumed[1] + '('):
                raise ValueError(f'Unpaired resumed call at {number}')
            body = original + resumed[2]
        yield number, pid, body
    if pending:
        raise ValueError('Unfinished system calls remain at EOF')


def audit(text):
    process_ids, closed, ipc, h5 = set(), {}, set(), set()
    parent, threads, errors = {}, {}, []
    blocked_comm, devices, blocked_devices, driver_requests, ipc_events = [], [], [], [], []
    observed_self_prctl = []
    entries = list(trace_records(text.splitlines()))
    for number, pid, body in entries:
        process_ids.add(pid)
        fork = re.match(r'(?:clone3?|vfork|fork)\((.*)\)\s+=\s+(\d+)(?:\s|$)', body)
        if fork:
            child = int(fork[2])
            if child in parent or 'CLONE_UNTRACED' in fork[1]:
                errors.append([number, 'ambiguous child or CLONE_UNTRACED'])
            parent[child] = pid
            if 'CLONE_THREAD' in fork[1]:
                threads[child] = pid
        exit_match = re.fullmatch(r'\+\+\+ exited with (\d+) \+\+\+', body)
        if exit_match:
            if pid in closed or int(exit_match[1]) != 0:
                errors.append([number, 'duplicate or unsuccessful task exit'])
            closed[pid] = int(exit_match[1])
    roots = process_ids - set(parent)
    if len(roots) != 1 or set(parent) - process_ids or process_ids != set(closed):
        errors.append([0, 'launch tree or exit coverage differs'])

    def thread_group(pid):
        visited = set()
        while pid in threads and pid not in visited:
            visited.add(pid)
            pid = threads[pid]
        return pid

    def task_mutation(path):
        return path is not None and any(within(path, root) for root in (TASK, REPLICA))

    for number, pid, body in entries:
        if body.startswith(('--- ', '+++ exited with ')):
            continue
        match = re.match(r'(\w+)\((.*)\)\s+=\s+(.+)$', body)
        if not match:
            errors.append([number, 'unparsed syscall or killed tracee'])
            continue
        name, args, result = match.groups()
        success = bool(re.match(r'^(?:\d+|0x[\da-f]+)(?:[ <]|$)', result))
        strings = quoted(args)
        annotated = fd_paths(args)
        opened = name in ('open', 'openat', 'openat2', 'creat')
        if any(p == OLD_CACHE or p.startswith(OLD_CACHE + '/') for p in strings + annotated):
            errors.append([number, 'external cache path dependency'])
        if opened:
            path = strings[0] if strings else ''
            if not path.startswith('/') and annotated and not re.match(r'\d+<[^/]', args):
                path = str(PurePosixPath(annotated[0]) / path)
            returned = fd_paths(result)
            actual = returned[0] if returned else path
            if actual == OLD_CACHE or actual.startswith(OLD_CACHE + '/'):
                errors.append([number, 'resolved external cache path'])
            if (actual.endswith(('.h5', '.hdf5')) or path.endswith(('.h5', '.hdf5'))) and success:
                h5.add(actual)
                if actual != INPUT_H5:
                    errors.append([number, 'unbound H5 input'])
            writing = name == 'creat' or bool(re.search(r'\bO_(?:WRONLY|RDWR|CREAT|TRUNC|TMPFILE)\b', args))
            comm = re.fullmatch(r'/proc/(self|\d+)/task/(\d+)/comm', path)
            if writing and comm:
                owner = thread_group(pid) if comm[1] == 'self' else int(comm[1])
                tid = int(comm[2])
                own = tid in process_ids and owner == thread_group(pid) == thread_group(tid)
                if not own or success:
                    errors.append([number, 'foreign thread or writable proc even though read-only isolation was required'])
                blocked_comm.append([number, pid, tid, result])
            elif success and (actual in DEVICES or path in DEVICES):
                if actual not in DEVICES or actual != path or re.search(r'\bO_(?:CREAT|TRUNC|TMPFILE)\b', args):
                    errors.append([number, 'device open differs from the exact staged node'])
                devices.append([number, pid, actual, result])
            elif success and path.startswith('/dev/shm/') and writing:
                if actual != path or '..' in PurePosixPath(path).parts:
                    errors.append([number, 'unresolved IPC alias'])
                if 'O_CREAT' in args:
                    if 'O_EXCL' not in args or path in ipc:
                        errors.append([number, 'IPC creation is not exclusive'])
                    ipc.add(path)
                elif path not in ipc:
                    errors.append([number, 'unowned IPC object open'])
                ipc_events.append([number, name, path])
            elif success and (path.startswith('/dev/') or actual.startswith('/dev/')):
                errors.append([number, 'unexpected successful device/IPC access'])
            elif not success and path.startswith('/dev/nvidia'):
                blocked_devices.append([number, pid, path, result])
            elif success and writing and (not returned or not task_mutation(actual)):
                errors.append([number, 'ordinary write open is outside scope or lacks kernel resolved fd path'])
        elif name == 'ioctl':
            if annotated and annotated[0] in DEVICES:
                driver_requests.append([number, pid, annotated[0], args.split(',', 2)[1].strip(), result])
            elif success:
                errors.append([number, 'successful ioctl on an unregistered device or descriptor'])
        elif name in FD_WRITES or name == 'mmap':
            if name == 'mmap' and not ('MAP_SHARED' in args and 'PROT_WRITE' in args):
                continue
            paths = annotated
            if success and not all(task_mutation(p) or p in DEVICES or p in ipc for p in paths):
                errors.append([number, 'descriptor mutation outside the task or unowned IPC'])
            if success and not paths and not (name == 'mmap' and 'MAP_ANONYMOUS' in args):
                if not re.match(r'(?:[12]<pipe:\[|\d+<(?:pipe|UNIX|anon_inode):)', args):
                    errors.append([number, 'descriptor mutation lacks resolved identity'])
        elif name in MUTATIONS:
            if not success:
                continue
            if any(p.startswith('/dev/shm/') for p in strings):
                if name == 'link' and len(strings) == 2 and strings[0] in ipc and strings[1] not in ipc and within(strings[1], '/dev/shm'):
                    ipc.add(strings[1])
                elif name == 'unlink' and len(strings) == 1 and strings[0] in ipc:
                    ipc.remove(strings[0])
                else:
                    errors.append([number, 'IPC namespace change without create ownership'])
                ipc_events.append([number, name, strings])
            elif name in ('symlink', 'symlinkat', 'mount', 'umount', 'umount2', 'pivot_root', 'mknod', 'mknodat'):
                errors.append([number, 'alias, topology or device mutation not allowed'])
            else:
                paths = strings[:2] if name.startswith(('rename', 'link')) else strings[:1]
                if len(paths) == 1 and not paths[0].startswith('/') and annotated:
                    paths = [str(PurePosixPath(annotated[0]) / paths[0])]
                if not paths or not all(task_mutation(p) for p in paths):
                    errors.append([number, 'outside or unresolved namespace mutation'])
        elif name == 'prctl':
            if args.startswith('PR_SET_NAME,') and success:
                observed_self_prctl.append([number, pid])
        elif name in IPC:
            if success:
                errors.append([number, 'additional IPC mechanism is outside this candidate'])
        elif name not in READ_CALLS | PROCESS_CALLS | {'mprotect'}:
            errors.append([number, 'unknown relevant syscall ' + name])
    if ipc:
        errors.append([0, 'owned IPC objects still present at exit'])
    return {'errors': errors, 'pids': sorted(process_ids), 'parent_of': parent, 'exits': closed,
            'ipc_events': ipc_events, 'h5': sorted(h5), 'devices': devices, 'blocked_devices': blocked_devices,
            'blocked_own_comm': blocked_comm, 'self_prctl': observed_self_prctl,
            'opaque_driver_requests': driver_requests}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('trace', 'stdout', 'policy', 'exit', 'output'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    receipt = json.loads(args.exit.read_bytes())
    policy_sha = hashlib.sha256(args.policy.read_bytes()).hexdigest()
    raw = args.trace.read_bytes()
    if (receipt['policy_sha256'] != policy_sha or receipt['trace_sha256'] != hashlib.sha256(raw).hexdigest()
            or receipt['stdout_sha256'] != hashlib.sha256(args.stdout.read_bytes()).hexdigest()):
        raise ValueError('Receipt does not bind the collected trace, stdout and policy')
    result = audit(raw.decode())
    init = [json.loads(line.removeprefix('CL829_V2_PREINIT ')) for line in args.stdout.read_text(encoding='utf-8').splitlines()
            if line.startswith('CL829_V2_PREINIT ')]
    if (len(init) != 1 or init[0]['environment'] != json.loads(args.policy.read_bytes())['environment']
            or init[0]['policy_sha256'] != policy_sha or init[0]['config_sha256'] != receipt['configuration_sha256']
            or init[0]['pid'] not in result['pids']):
        result['errors'].append([0, 'pre-initialization environment and trace identity are not bound'])
    if result['h5'] != [INPUT_H5] or not result['ipc_events'] or not receipt['ready_for_offline_scope_audit']:
        result['errors'].append([0, 'real bound smoke, IPC exercise or exit/cleanup evidence is missing'])
    result['result'] = 'REFUSE' if result['errors'] else 'SCOPE_CHECKED_DEVICE_EVIDENCE_REVIEW_REQUIRED'
    with args.output.open('x', encoding='utf-8') as handle:
        json.dump(result, handle, indent=2, sort_keys=True)
        handle.write('\n')
    print(result['result'], 'errors', len(result['errors']), 'opaque driver requests', len(result['opaque_driver_requests']))
    return int(bool(result['errors']))


if __name__ == '__main__':
    raise SystemExit(main())
