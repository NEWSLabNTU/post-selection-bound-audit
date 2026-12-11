"""Conservative new-run trace check; old failures are observations, never exemptions.

Input is strace -f -ttt -yy -s 4096 -e trace=%file,%process output.
Unfinished calls, unresolved relative mutations and unknown file syscalls refuse.
This trades liveness for visible coverage; it does not silently skip unknowns.
"""

import ast
import hashlib
import json
import re
from collections import Counter
from pathlib import PurePosixPath


READ_CALLS = {'access', 'faccessat', 'faccessat2', 'stat', 'lstat', 'stat64', 'lstat64', 'newfstatat',
              'statx', 'readlink', 'readlinkat', 'execve', 'execveat', 'chdir', 'fchdir', 'statfs', 'statfs64',
              'getcwd', 'name_to_handle_at', 'getxattr', 'lgetxattr', 'listxattr', 'llistxattr'}
PROCESS_CALLS = {'clone', 'clone3', 'fork', 'vfork', 'wait4', 'waitid', 'exit', 'exit_group'}
MUTATIONS = {'creat', 'mkdir', 'mkdirat', 'rmdir', 'unlink', 'unlinkat', 'rename', 'renameat', 'renameat2',
             'link', 'linkat', 'symlink', 'symlinkat', 'truncate', 'truncate64', 'chmod', 'fchmodat', 'fchmodat2',
             'chown', 'lchown', 'fchownat', 'utime', 'utimes', 'futimesat', 'utimensat', 'mknod', 'mknodat',
             'setxattr', 'lsetxattr', 'removexattr', 'lremovexattr', 'mount', 'umount', 'umount2', 'pivot_root',
             'open_tree', 'move_mount', 'fsopen', 'fsconfig', 'fsmount', 'fspick', 'swapon', 'swapoff', 'acct'}
FD_MUTATIONS = {'fchmod', 'fchown', 'fsetxattr', 'fremovexattr', 'ftruncate', 'ftruncate64', 'fallocate'}


def inside(path, roots):
    value = PurePosixPath(path)
    return '..' not in value.parts and any(value == PurePosixPath(root) or PurePosixPath(root) in value.parents for root in roots)


def examine(raw, roots, allowed_h5, forbidden='/home/thsxw/.nv', require_process_tree=True):
    unknown, outside, failed_outside, forbidden_calls, children, exits, h5 = [], [], [], [], {}, {}, set()
    pending, resumed = {}, 0
    pids, calls = set(), Counter()
    for number, row in enumerate(raw.decode('utf-8', errors='strict').splitlines(), 1):
        match = re.match(r'^(\d+)\s+(?:\d+\.\d+\s+)?(.*)$', row)
        if not match:
            unknown.append({'line': number, 'raw': row})
            continue
        pid, body = match.groups()
        pids.add(pid)
        if body.endswith('<unfinished ...>'):
            if pid in pending:
                unknown.append({'line': number, 'raw': row, 'reason': 'overlapping unfinished calls'})
            pending[pid] = body[:-len('<unfinished ...>')]
            continue
        continuation = re.match(r'<\.\.\. (\w+) resumed>(.*)', body)
        if continuation:
            prefix = pending.pop(pid, None)
            if prefix is None or not prefix.startswith(continuation[1] + '('):
                unknown.append({'line': number, 'raw': row, 'reason': 'unmatched resumed call'})
                continue
            body = prefix + continuation[2]
            resumed += 1
        end = re.fullmatch(r'\+\+\+ exited with (\d+) \+\+\+', body)
        if end:
            exits[pid] = int(end[1])
            continue
        if body.startswith('--- ') or body.startswith('+++ killed by '):
            if body.startswith('+++ killed by '):
                exits[pid] = body
            continue
        call = re.match(r'(\w+)\((.*)\)\s+=\s+(.+)$', body)
        if not call:
            unknown.append({'line': number, 'raw': row})
            continue
        name, arguments, result = call.groups()
        calls[name] += 1
        quoted = re.findall(r'"(?:[^"\\]|\\.)*"', arguments)
        try:
            strings = [ast.literal_eval(value) for value in quoted]
        except (ValueError, SyntaxError):
            unknown.append({'line': number, 'raw': row})
            continue
        if any(value == forbidden or value.startswith(forbidden + '/') for value in strings):
            forbidden_calls.append({'line': number, 'raw': row})
        if name.startswith('open'):
            h5.update(value for value in strings if value.endswith('.h5'))
        if name in ('clone', 'clone3', 'fork', 'vfork') and re.match(r'^\d+', result):
            children[re.match(r'^\d+', result)[0]] = pid
        if name in ('open', 'openat', 'openat2'):
            mutation = bool(re.search(r'\bO_(?:WRONLY|RDWR|CREAT|TRUNC|TMPFILE)\b', arguments))
        elif name in MUTATIONS or name in FD_MUTATIONS:
            mutation = True
        elif name in READ_CALLS or name in PROCESS_CALLS:
            mutation = False
        else:
            unknown.append({'line': number, 'raw': row})
            continue
        if not mutation:
            continue
        # symlink source is link content, not an accessed source path.
        paths = strings[1:2] if name.startswith('symlink') else strings[:2] if name.startswith(('rename', 'link')) else strings[:1]
        if paths == [''] and result.startswith('-1 ENOENT'):
            continue
        if name in FD_MUTATIONS:
            annotated = re.match(r'\d+<(/[^>]+)>,', arguments)
            paths = [annotated[1]] if annotated else []
        if (len(paths) == 1 and not paths[0].startswith('/')
                and (name.endswith('at') or name in ('openat2', 'fchmodat2'))):
            parent = re.match(r'(?:AT_FDCWD|\d+)<(/[^>]+)>,', arguments)
            if parent and paths[0] and '..' not in PurePosixPath(paths[0]).parts:
                paths = [str(PurePosixPath(parent[1]) / paths[0])]
        if not paths or any(not path.startswith('/') for path in paths):
            unknown.append({'line': number, 'raw': row, 'reason': 'unresolved relative mutation'})
            continue
        for path in paths:
            # Character-device data channels are not regular-file output roots.
            if path in ('/dev/null', '/dev/zero', '/dev/random', '/dev/urandom', '/dev/nvidiactl',
                        '/dev/nvidia1', '/dev/nvidia-uvm', '/dev/nvidia-uvm-tools'):
                continue
            if not inside(path, roots):
                item = {'line': number, 'path': path, 'raw': row}
                (failed_outside if result.startswith('-1 ') else outside).append(item)
    missing_exit = sorted(pids - exits.keys())
    roots_of_tree = sorted(pids - children.keys())
    unresolved_tree = sorted((children.keys() - pids) | (set(children.values()) - pids))
    if require_process_tree and len(roots_of_tree) != 1:
        unresolved_tree.append('expected one launch ancestor, observed ' + repr(roots_of_tree))
    bad_exit = {pid: status for pid, status in exits.items() if status != 0}
    accepted = not (unknown or pending or outside or forbidden_calls or missing_exit or bad_exit
                    or unresolved_tree or h5 - set(allowed_h5))
    return {'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw), 'pids': sorted(pids),
            'parent_of': children, 'exit_by_pid': exits, 'missing_exit': missing_exit,
            'nonzero_or_signal_exits': bad_exit,
            'unfinished_at_end': pending, 'resumed_calls': resumed,
            'unresolved_process_tree': unresolved_tree, 'unparsed': unknown,
            'outside_success': outside, 'outside_failed_attempts': failed_outside,
            'forbidden_calls': forbidden_calls, 'h5': sorted(h5), 'syscalls': dict(sorted(calls.items())),
            'result': 'PASS' if accepted else 'REFUSE'}
