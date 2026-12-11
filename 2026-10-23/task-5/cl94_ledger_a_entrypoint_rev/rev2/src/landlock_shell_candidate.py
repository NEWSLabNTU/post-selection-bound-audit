#!/usr/bin/env python3
"""CANDIDATE, NOT DEPLOYED, not approved: read-restricting Landlock shell for a training worker (1409 line 8, 1417 line 9).

Stdlib only, Linux only for the applying path; imports nothing from the production supervisor.py, which stays as it is.
Sequence: validate the whitelist, check that this process starts clean (no inherited descriptors beyond stdio, one
thread, no children), query the running kernel's ABI, restrict itself, print a receipt line, exec the worker.  The
worker then reads data and creates threads and children under the restriction.

Limits stated by the user and kept here: rules do not reach descriptors opened before they apply, nor sibling threads;
this shell refuses both instead of pretending otherwise.  A denied read and a complete record of denials are different
things: this shell records only its rule set, and the worker's own errno is the only denial signal it provides.  Its
evidence is the candidate combination 规则集记录 + 拒绝测试 + 源码 / 输入清单, not a whole-run access audit.

Server Landlock ABI 4, source: runtime probes on 2026-10-30 (CL87_REPORT.md lines 234 and 268;
cl88_1_c2r_tools\\evidence\\polls\\poll_001.json); re-measure after a server reboot or kernel change.  Any locally
measured ABI belongs to the local machine only.  ABI 4 is below the ABI 7 audit controls the 6.15 documentation lists
(1417 line 9); whether denials can be logged on the server has not been measured.

usage: landlock_shell_candidate.py PLAN.json -- WORKER ARGV..."""
import ctypes
import json
import os
import posixpath
import sys

SYS_CREATE, SYS_ADD_RULE, SYS_RESTRICT = 444, 445, 446
LANDLOCK_CREATE_RULESET_VERSION = 1
LANDLOCK_RULE_PATH_BENEATH = 1
PR_SET_NO_NEW_PRIVS = 38
FS = {'EXECUTE': 1 << 0, 'WRITE_FILE': 1 << 1, 'READ_FILE': 1 << 2, 'READ_DIR': 1 << 3, 'REMOVE_DIR': 1 << 4,
      'REMOVE_FILE': 1 << 5, 'MAKE_CHAR': 1 << 6, 'MAKE_DIR': 1 << 7, 'MAKE_REG': 1 << 8, 'MAKE_SOCK': 1 << 9,
      'MAKE_FIFO': 1 << 10, 'MAKE_BLOCK': 1 << 11, 'MAKE_SYM': 1 << 12, 'REFER': 1 << 13, 'TRUNCATE': 1 << 14}
READ_RIGHTS = FS['EXECUTE'] | FS['READ_FILE'] | FS['READ_DIR']
FILE_READ_RIGHTS = FS['EXECUTE'] | FS['READ_FILE']
WRITE_BASE = (FS['WRITE_FILE'] | FS['REMOVE_DIR'] | FS['REMOVE_FILE'] | FS['MAKE_CHAR'] | FS['MAKE_DIR'] | FS['MAKE_REG']
              | FS['MAKE_SOCK'] | FS['MAKE_FIFO'] | FS['MAKE_BLOCK'] | FS['MAKE_SYM'])


class ShellRefused(RuntimeError):
    pass


def rights_for(abi):
    rights = READ_RIGHTS | WRITE_BASE
    if abi >= 2:
        rights |= FS['REFER']
    if abi >= 3:
        rights |= FS['TRUNCATE']
    return rights


def _is_at_or_under(path, parent):
    return path == parent or path.startswith(parent.rstrip('/') + '/')


def validate_whitelist(read_paths, write_paths, forbidden_roots, project_root):
    """Each path listed individually: nothing that contains or sits inside a forbidden root, nor the project root."""
    problems = []
    if not forbidden_roots:
        problems.append('forbidden_roots must be listed')
    if not project_root or not posixpath.isabs(project_root):
        problems.append('project_root must be absolute')
    for path in list(read_paths) + list(write_paths):
        if not isinstance(path, str) or not posixpath.isabs(path) or posixpath.normpath(path) != path:
            problems.append('path must be absolute and normalized: %r' % (path,))
            continue
        if path == '/':
            problems.append('the filesystem root cannot be whitelisted')
            continue
        if project_root and _is_at_or_under(project_root, path):
            problems.append('%s is the project root or contains it' % path)
        for root in forbidden_roots:
            if _is_at_or_under(root, path):
                problems.append('%s contains forbidden root %s' % (path, root))
            elif _is_at_or_under(path, root):
                problems.append('%s lies inside forbidden root %s' % (path, root))
    return problems


def inherited_fds(allowed=(0, 1, 2)):
    """Descriptors this process holds beyond stdio, excluding the one os.listdir itself opens."""
    names = os.listdir('/proc/self/fd')
    out = []
    for name in names:
        fd = int(name)
        if fd in allowed:
            continue
        try:
            out.append({'fd': fd, 'target': os.readlink('/proc/self/fd/%d' % fd)})
        except OSError:
            continue
    return out


def thread_count():
    with open('/proc/self/status', encoding='ascii', errors='replace') as handle:
        for line in handle:
            if line.startswith('Threads:'):
                return int(line.split()[1])
    raise ShellRefused('cannot read the thread count')


def child_processes():
    pid = os.getpid()
    out = []
    base = '/proc/self/task'
    for task in os.listdir(base):
        try:
            with open('%s/%s/children' % (base, task), encoding='ascii') as handle:
                out.extend(handle.read().split())
        except OSError:
            continue
    return {'pid': pid, 'children': out}


def clean_start_report():
    fds, threads, children = inherited_fds(), thread_count(), child_processes()
    problems = []
    if fds:
        problems.append('inherited descriptors beyond stdio: %s' % fds)
    if threads != 1:
        problems.append('%d threads exist; rules would not reach siblings' % threads)
    if children['children']:
        problems.append('child processes exist: %s' % children['children'])
    return {'inherited_fds': fds, 'threads': threads, 'children': children['children'], 'problems': problems}


class PathBeneath(ctypes.Structure):
    _pack_ = 1
    _fields_ = [('allowed_access', ctypes.c_uint64), ('parent_fd', ctypes.c_int32)]


def _libc():
    lib = ctypes.CDLL(None, use_errno=True)
    lib.syscall.restype = ctypes.c_long
    return lib


def _check(ret, what):
    if ret < 0:
        err = ctypes.get_errno()
        raise OSError(err, '%s: %s' % (what, os.strerror(err)))
    return ret


def probe_abi(lib=None):
    """Ask the running kernel; the kernel version string is never used to infer this (note line 23)."""
    lib = lib or _libc()
    return _check(lib.syscall(ctypes.c_long(SYS_CREATE), ctypes.c_void_p(None), ctypes.c_size_t(0),
                              ctypes.c_uint32(LANDLOCK_CREATE_RULESET_VERSION)), 'landlock abi')


def apply_rules(read_paths, write_paths, lib=None):
    lib = lib or _libc()
    abi = probe_abi(lib)
    handled = rights_for(abi)
    attr = ctypes.c_uint64(handled)
    ruleset = _check(lib.syscall(ctypes.c_long(SYS_CREATE), ctypes.byref(attr), ctypes.c_size_t(8), ctypes.c_uint32(0)),
                     'landlock_create_ruleset')
    rules = []
    file_rights = handled & (FS['WRITE_FILE'] | FS['READ_FILE'] | FS['EXECUTE'] | FS['TRUNCATE'])
    entries = [(p, READ_RIGHTS) for p in read_paths] + [(p, handled) for p in write_paths]
    for path, rights in entries:
        fd = os.open(path, os.O_PATH | os.O_CLOEXEC)
        try:
            if not os.path.isdir(path):
                rights = (FILE_READ_RIGHTS if rights == READ_RIGHTS else file_rights)
            rule = PathBeneath(rights, fd)
            _check(lib.syscall(ctypes.c_long(SYS_ADD_RULE), ctypes.c_int(ruleset), ctypes.c_int(LANDLOCK_RULE_PATH_BENEATH),
                               ctypes.byref(rule), ctypes.c_uint32(0)), 'landlock_add_rule ' + path)
        finally:
            os.close(fd)
        rules.append({'path': path, 'allowed_access': rights})
    _check(lib.prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0), 'no_new_privs')
    _check(lib.syscall(ctypes.c_long(SYS_RESTRICT), ctypes.c_int(ruleset), ctypes.c_uint32(0)), 'landlock_restrict_self')
    os.close(ruleset)
    return {'abi': abi, 'handled_access_fs': handled, 'rules': rules}


def main(argv):
    if len(argv) < 4 or argv[2] != '--':
        print(json.dumps({'status': 'REFUSED', 'error': 'usage: PLAN.json -- WORKER ARGV...'}))
        return 2
    with open(argv[1], encoding='utf-8') as handle:
        plan = json.load(handle)
    problems = validate_whitelist(plan['read_paths'], plan['write_paths'], plan['forbidden_roots'], plan['project_root'])
    if problems:
        print(json.dumps({'status': 'REFUSED', 'whitelist_problems': problems}, ensure_ascii=False))
        return 2
    clean = clean_start_report()
    if clean['problems']:
        print(json.dumps({'status': 'REFUSED', 'clean_start': clean}, ensure_ascii=False))
        return 3
    receipt = apply_rules(plan['read_paths'], plan['write_paths'])
    print(json.dumps({'status': 'CANDIDATE_RESTRICTED', 'clean_start': clean, 'landlock': receipt,
                      'evidence_kind': '候选证据组合之一；不是全程访问审计', 'kernel_release': os.uname().release},
                     ensure_ascii=False, sort_keys=True), flush=True)
    os.execv(argv[3], argv[3:])
    return 1  # execv does not return


if __name__ == '__main__':
    sys.exit(main(sys.argv))
