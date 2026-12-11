"""Audit a trace with generation-bound IPC descriptors and concurrent process births."""

import argparse
import ast
import hashlib
import json
import re
from bisect import bisect_left, bisect_right
from pathlib import Path, PurePosixPath

from check_recovery_trace import FD_MUTATIONS, MUTATIONS, PROCESS_CALLS, READ_CALLS
from gpu_boundary_v2_layout import DEVICES, REPLICA, TASK, within


IPC = {'shmget', 'shmat', 'shmdt', 'shmctl', 'msgget', 'msgsnd', 'msgrcv', 'msgctl',
       'semget', 'semop', 'semtimedop', 'semctl', 'ipc', 'mq_open', 'mq_unlink'}
FD_WRITES = {'write', 'writev', 'pwrite64', 'pwritev', 'pwritev2', 'sendfile', 'copy_file_range',
             'splice', 'vmsplice', 'tee', *FD_MUTATIONS}
INPUT_H5 = '/home/thsxw/labdrive_home/cl820_sample1024/0.h5'
OLD_CACHE = '/home/thsxw/.nv'
FD_LIFECYCLE = {'close', 'close_range', 'dup', 'dup2', 'dup3', 'fcntl', 'unshare'}
DEVICE_FD_IO = {'write', 'writev', 'mmap'}
DELETED = ' (deleted)'
BIRTH = re.compile(r'(clone3?|vfork|fork)\((.*)\)\s+=\s+(\d+)(?:\s|$)')
SYSCALL = re.compile(r'(\w+)\((.*)\)\s+=\s+(.+)$')
OPEN_CALLS = {'open', 'openat', 'openat2', 'creat'}
EXEC_CALLS = {'execve', 'execveat'}


def fd_records(text):
    unquoted = re.sub(r'"(?:[^"\\]|\\.)*"', '""', text)
    return [(int(fd), path) for fd, path in re.findall(r'(?<![\w/])(\d+)<(/[^<>]+)(?:<[^<>]+>)?>', unquoted)]


class DescriptorEvidence:
    def __init__(self, roots):
        self.tables = {pid: {} for pid in roots}
        self.names = {}
        self.aliases = {}

    def observe_open(self, table, path, fd, creates, exclusive, generation):
        if table is None or not within(path, '/dev/shm') or path == '/dev/shm' or path.endswith(DELETED):
            return False
        if creates:
            if not exclusive or path in self.names:
                return False
            self.names[path] = generation
            self.aliases[generation] = {path}
        if path not in self.names:
            return False
        table[fd] = self.names[path]
        return True

    def owns(self, table, fd, printed_path):
        if table is None or fd not in table:
            return False
        generation = table[fd]
        deleted = printed_path.endswith(DELETED)
        path = printed_path.removesuffix(DELETED)
        if path not in self.aliases[generation]:
            return False
        return path not in self.names if deleted else self.names.get(path) == generation

    def claim_link(self, first, second):
        if first not in self.names or second in self.names or not within(second, '/dev/shm') or second.endswith(DELETED):
            return False
        generation = self.names[first]
        self.names[second] = generation
        self.aliases[generation].add(second)
        return True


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
            pending[pid] = (number, body.removesuffix('<unfinished ...>'))
            continue
        entered = number
        resumed = re.fullmatch(r'<\.\.\. (\w+) resumed>(.*)', body)
        if resumed:
            original = pending.pop(pid, None)
            if original is None or not original[1].startswith(resumed[1] + '('):
                raise ValueError(f'Unpaired resumed call at {number}')
            entered, prefix = original
            body = prefix + resumed[2]
        yield entered, number, pid, body
    if pending:
        raise ValueError('Unfinished system calls remain at EOF')


def provenance_change(body):
    match = SYSCALL.match(body)
    if not match:
        return False
    name, args, result = match.groups()
    # close can release an fd even if it subsequently reports an error.
    if name == 'close':
        return True
    if result.startswith('-'):
        return False
    return (name in OPEN_CALLS | FD_LIFECYCLE | EXEC_CALLS | IPC | {'recvmsg', 'recvmmsg', 'pidfd_getfd'}
            or (name in MUTATIONS and '/dev/shm' in args))


def replay_order(entries, births, first_entry):
    # The line of a complete call may fall inside the birth window, and a
    # split mutation can overlap that window even when both endpoints lie outside it.
    changes = sorted(record for record in entries if provenance_change(record[3]))
    change_starts = [record[0] for record in changes]
    split_changes = [record for record in changes if record[0] != record[1]]
    for record in entries:
        entered, number, _, _ = record
        if number not in births or entered == number:
            yield number, record, []
            continue
        _, child, sharing = births[number]
        bound = number if sharing else min(number, first_entry[child])
        overlapping = changes[bisect_left(change_starts, entered):bisect_right(change_starts, bound)]
        overlapping += [change for change in split_changes if change[0] < entered <= change[1]]
        # A child action necessarily follows its birth. Other observed changes
        # inside the window can make the copied state or generation indeterminate.
        competing = [change for change in overlapping if change[2] != child]
        yield entered, record, competing


def audit(text):
    process_ids, closed, h5 = set(), {}, set()
    parent, threads, errors = {}, {}, []
    blocked_comm, devices, blocked_devices, driver_requests, ipc_events = [], [], [], [], []
    observed_self_prctl = []
    device_metadata_attempts = []
    births, first_entry = {}, {}
    entries = list(trace_records(text.splitlines()))
    for entered, number, pid, body in entries:
        process_ids.add(pid)
        first_entry[pid] = min(entered, first_entry.get(pid, entered))
        fork = BIRTH.match(body)
        if fork:
            child = int(fork[3])
            if child == 0 or child == pid or child in parent or 'CLONE_UNTRACED' in fork[2]:
                errors.append([number, 'ambiguous child or CLONE_UNTRACED'])
                continue
            parent[child] = pid
            births[number] = (entered, child, bool(re.search(r'\bCLONE_FILES\b', fork[2])))
            if 'CLONE_THREAD' in fork[2]:
                threads[child] = pid
        exit_match = re.fullmatch(r'\+\+\+ exited with (\d+) \+\+\+', body)
        if exit_match:
            if pid in closed or int(exit_match[1]) != 0:
                errors.append([number, 'duplicate or unsuccessful task exit'])
            closed[pid] = int(exit_match[1])
    roots = process_ids - set(parent)
    if len(roots) != 1 or set(parent) - process_ids or process_ids != set(closed):
        errors.append([0, 'launch tree or exit coverage differs'])
    for number, (entered, child, _) in list(births.items()):
        if first_entry.get(child, 0) <= entered:
            errors.append([number, 'returned child has no trace or appears before creation'])
            del births[number]
    evidence = DescriptorEvidence(roots)

    def thread_group(pid):
        visited = set()
        while pid in threads and pid not in visited:
            visited.add(pid)
            pid = threads[pid]
        return pid

    def task_mutation(path):
        return path is not None and any(within(path, root) for root in (TASK, REPLICA))

    for _, (_, number, pid, body), overlapping in sorted(replay_order(entries, births, first_entry)):
        if body.startswith(('--- ', '+++ exited with ')):
            continue
        match = SYSCALL.match(body)
        if not match:
            errors.append([number, 'unparsed syscall or killed tracee'])
            continue
        name, args, result = match.groups()
        success = bool(re.match(r'^(?:\d+|0x[\da-f]+)(?:[ <]|$)', result))
        strings = quoted(args)
        annotated = fd_paths(args)
        opened = name in OPEN_CALLS
        table = evidence.tables.get(pid)
        if table is None:
            errors.append([number, 'call precedes proved descriptor table inheritance'])
        if number in births:
            _, child, sharing = births[number]
            competing = sorted(line for _, line, actor, operation in overlapping
                               if actor not in evidence.tables or evidence.tables[actor] is table
                               or '/dev/shm' in operation)
            if competing:
                errors.append([number, f'ambiguous descriptor inheritance: overlapping calls at lines {competing}'])
            elif table is not None:
                evidence.tables[child] = table if sharing else dict(table)
        elif name in ('clone', 'clone3', 'fork', 'vfork') and success:
            errors.append([number, 'successful process creation lacks proved child identity'])
        if name in EXEC_CALLS and success and table is not None:
            # An exec unshares the table and can close descriptors. Fresh opens
            # recover provenance. Never infer CLOEXEC survival from a pathname.
            evidence.tables[pid] = {}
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
            if success and table is not None:
                table.pop(int(re.match(r'\d+', result)[0]), None)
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
            elif success and path.startswith('/dev/shm/'):
                fd = int(re.match(r'\d+', result)[0])
                if (not returned or actual != path or
                        not evidence.observe_open(table, path, fd, 'O_CREAT' in args or name == 'creat',
                                                  'O_EXCL' in args, number)):
                    errors.append([number, 'unproved IPC descriptor or nonexclusive IPC creation'])
                ipc_events.append([number, name, path])
            elif success and (path.startswith('/dev/') or actual.startswith('/dev/')):
                errors.append([number, 'unexpected successful device/IPC access'])
            elif not success and path.startswith('/dev/nvidia'):
                blocked_devices.append([number, pid, path, result])
            elif success and writing and (not returned or not task_mutation(actual)):
                errors.append([number, 'ordinary write open is outside scope or lacks kernel resolved fd path'])
        elif name in FD_LIFECYCLE:
            if table is None:
                continue
            source = re.match(r'(\d+)', args)
            if name == 'close' and source:
                table.pop(int(source[1]), None)
            elif name == 'close_range' and success:
                bounds = re.match(r'(\d+),\s*(\d+|~0U),', args)
                if not bounds:
                    errors.append([number, 'unparsed close_range bounds'])
                    table.clear()
                    continue
                if 'CLOSE_RANGE_UNSHARE' in args:
                    table = evidence.tables[pid] = dict(table)
                low, high = int(bounds[1]), int(bounds[2]) if bounds[2].isdigit() else 2**32-1
                # Discard even CLOEXEC-only ranges conservatively.
                for fd in list(table):
                    if low <= fd <= high:
                        del table[fd]
            elif name == 'unshare' and success and 'CLONE_FILES' in args:
                evidence.tables[pid] = dict(table)
            elif success and (name in ('dup', 'dup2', 'dup3') or
                              (name == 'fcntl' and re.match(r'\d+(?:<.*?>)?,\s*F_DUPFD(?:_CLOEXEC)?,', args))):
                if not source:
                    errors.append([number, 'unresolved descriptor duplication'])
                    continue
                generation = table.get(int(source[1]))
                destination = int(re.match(r'\d+', result)[0])
                table.pop(destination, None)
                if generation is not None:
                    table[destination] = generation
        elif name == 'ioctl':
            if annotated and annotated[0] in DEVICES:
                driver_requests.append([number, pid, annotated[0], args.split(',', 2)[1].strip(), result])
            elif success:
                errors.append([number, 'successful ioctl on an unregistered device or descriptor'])
        elif name in FD_WRITES or name == 'mmap':
            if name == 'mmap' and not ('MAP_SHARED' in args and 'PROT_WRITE' in args):
                continue
            records = fd_records(args)
            paths = [path for _, path in records]
            for fd, path in records:
                if path in DEVICES and name not in DEVICE_FD_IO:
                    device_metadata_attempts.append([number, pid, path, name, result])
                    if success:
                        errors.append([number, 'successful device descriptor mutation is outside registered I/O'])
                elif success and not (task_mutation(path) or path in DEVICES or evidence.owns(table, fd, path)):
                    errors.append([number, 'descriptor mutation outside the task or unowned IPC'])
            if success and not paths and not (name == 'mmap' and 'MAP_ANONYMOUS' in args):
                if not re.match(r'(?:[12]<pipe:\[|\d+<(?:pipe|UNIX|anon_inode):)', args):
                    errors.append([number, 'descriptor mutation lacks resolved identity'])
        elif name in MUTATIONS:
            if not success:
                continue
            if any(p.startswith('/dev/shm/') for p in strings):
                if name == 'link' and len(strings) == 2 and evidence.claim_link(*strings):
                    pass
                elif name == 'unlink' and len(strings) == 1 and strings[0] in evidence.names:
                    del evidence.names[strings[0]]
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
    if evidence.names:
        errors.append([0, 'owned IPC objects still present at exit'])
    return {'errors': errors, 'pids': sorted(process_ids), 'parent_of': parent, 'exits': closed,
            'ipc_events': ipc_events, 'h5': sorted(h5), 'devices': devices, 'blocked_devices': blocked_devices,
            'blocked_own_comm': blocked_comm, 'self_prctl': observed_self_prctl,
            'opaque_driver_requests': driver_requests, 'device_non_io_attempts': device_metadata_attempts}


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
