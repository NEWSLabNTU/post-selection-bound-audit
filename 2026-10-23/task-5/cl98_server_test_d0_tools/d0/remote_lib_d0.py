"""CL v0.98 common remote library of the two D0 steps (approval note d91d5584... part two; prompt e08c56ba... part B; note 366c7006... point 4).  Not a script of its own: the runner sends on stdin to  <python> -B -I -S -
the line  PAYLOAD_B64 = '...' , this file, then one gate file.  So the stdin SHA binds the payload, this library and the gate together, and these files hold no path or identity of their own.

Copied in pieces from CL v0.97 remote_lib_cl97.py (e924262a...), which is kept as it was: the row writer, four read states, lstat of every component, bounded reads, command list, the process scan and own_session_gap.  This library
only reads; every write and the one signal are in remote_d0_execute.py.  A reading here says nothing about any later time."""
import base64
import hashlib
import json
import os
import re
import selectors
import socket
import stat
import subprocess
import sys
import time

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)
PAYLOAD_SHA = hashlib.sha256(PAYLOAD_B64.encode('ascii')).hexdigest()  # noqa: F821
TOOL_VERSION = PAYLOAD['tool_version']
STATUS_REQUEST = b'{"op": "status"}\n'
BOOT_ID_FILE = '/proc/sys/kernel/random/boot_id'
PRESENT, ABSENT, FAILED, NOT_CHECKED = 'present', 'confirmed_absent', 'read_failed', 'not_checked'
KIB = 1024
TEXT_CAP = 64 * KIB
RPC_CAP = 64 * 1024 * KIB
CMDLINE_CAP = 256 * KIB
CGROUP_CAP = 64 * KIB
FD_CAP = 65536
REC_ROWS = 200
LISTING_LIMIT = 5000
CHUNK = 1 << 20
SCOPE_RE = re.compile(r'/h5-[^/]*\.scope(?:/|$)')
PROC_LINK_RE = re.compile(r'^(?:exe|cwd|root|fd/[0-9]+)$')
WHITELIST = (('nvidia-smi',), ('date',))
FORBIDDEN_ARGS = ('kill', 'start', 'stop', 'restart', 'reload')
USER_MANAGER_EXES = ('/usr/lib/systemd/systemd', '/lib/systemd/systemd', '/usr/lib/systemd/systemd (deleted)', '/lib/systemd/systemd (deleted)')
EXE_STAT_FIELDS = ('st_uid', 'st_nlink', 'st_ino', 'st_dev', 'st_size', 'st_mode')
ITEM_ERRORS = {}
EXTRA_READ = set()


def exact_files():
    return set(PAYLOAD['read_files']) | EXTRA_READ


def emit(section, row=None, **kw):
    out = {'section': section, 't_ns': time.time_ns()}
    if row:
        out.update(row)
    out.update(kw)
    line = json.dumps(out, sort_keys=True, ensure_ascii=True, default=repr) + '\n'
    if LOG['writer'] is not None:
        LOG['writer'](line.encode('ascii'))
    sys.stdout.write(line)
    sys.stdout.flush()
    return out


LOG = {'writer': None}  # execute only: every row also goes to a file on the server, so a broken SSH leaves the record of what happened


class Refused(ValueError):
    pass


def state_of(exc):
    """confirmed_absent only for ENOENT; a refusal was not looked at; every other failure says nothing about existence."""
    if isinstance(exc, Refused):
        return NOT_CHECKED
    if isinstance(exc, FileNotFoundError):
        return ABSENT
    return FAILED


def err(exc):
    out = {'error': repr(exc), 'state': state_of(exc)}
    if isinstance(exc, Refused):
        out['refused'] = True
    if isinstance(exc, OSError):
        out.update(errno=exc.errno, strerror=exc.strerror, filename=exc.filename)
    return out


def item(section, label, fn, **extra):
    """One read; its result (a dict) or its exception becomes one row; never raises."""
    row = {'item': label}
    row.update(extra)
    try:
        res = fn()
    except Exception as exc:
        ITEM_ERRORS[section] = ITEM_ERRORS.get(section, 0) + 1
        row.update(err(exc))
        emit(section, row)
        return None
    if res is not None:
        row.update(res)
        if 'error' in res:
            ITEM_ERRORS[section] = ITEM_ERRORS.get(section, 0) + 1
    emit(section, row)
    return res


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check_components(path):
    """lstat every component from the root down, never following a link; any symlink is an unauthorized link.  ENOENT and
    permission errors propagate as they are.  Returns the lstat of the last component."""
    cur, s = '', None
    for part in path.split('/')[1:]:
        cur += '/' + part
        s = os.lstat(cur)
        if stat.S_ISLNK(s.st_mode):
            raise Refused('unauthorized symlink component: %s' % cur)
    return s


def same_file(expect, st):
    if (expect.st_dev, expect.st_ino) != (st.st_dev, st.st_ino):
        raise Refused('the file changed between its check and its open')


def read_capped(path, cap=TEXT_CAP, expect=None):
    with open(path, 'rb') as fh:
        st = os.fstat(fh.fileno())
        if expect is not None:
            same_file(expect, st)
        data = fh.read(cap + 1)
        hit = len(data) > cap
        data = data[:cap]
        after = os.fstat(fh.fileno())
    changed = (expect is not None and stat.S_ISREG(st.st_mode)
               and (after.st_size != st.st_size or after.st_mtime_ns != st.st_mtime_ns or (not hit and len(data) != st.st_size)))
    return data, {'path': path, 'size': st.st_size, 'cap_bytes': cap, 'retrieved_bytes': len(data), 'complete': not hit and not changed,
                  'cap_hit': hit, 'head_or_tail': 'head', 'changed_during_read': changed, 'sha256_retrieved': sha(data)}


def bounded_names(path):
    """At most LISTING_LIMIT names of one directory, in directory order, then sorted; (names, more_exist)."""
    names, hit = [], False
    with os.scandir(path) as it:
        for entry in it:
            if len(names) >= LISTING_LIMIT:
                hit = True
                break
            names.append(entry.name)
    return sorted(names), hit


def allowed(argv):
    if not argv or not all(isinstance(a, str) for a in argv):
        return False
    if any(a in FORBIDDEN_ARGS or a.split('=', 1)[0] in FORBIDDEN_ARGS for a in argv):
        return False
    return any(tuple(argv[:len(w)]) == w for w in WHITELIST)


def run_cmd(argv, cap=TEXT_CAP):
    if not allowed(argv):
        raise ValueError('command not in the whitelist: %r' % (argv,))
    env = dict(os.environ)
    env['LC_ALL'] = 'C'
    try:
        proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, close_fds=True, env=env)
    except FileNotFoundError as exc:  # a missing program is a failed read, not a statement about the thing it would read
        raise RuntimeError('command not found: %s' % argv[0]) from exc
    bufs, totals = {'out': b'', 'err': b''}, {'out': 0, 'err': 0}
    sel = selectors.DefaultSelector()
    sel.register(proc.stdout, selectors.EVENT_READ, 'out')
    sel.register(proc.stderr, selectors.EVENT_READ, 'err')
    open_pipes = 2
    while open_pipes:
        for key, _ in sel.select():
            data = os.read(key.fileobj.fileno(), 65536)
            if not data:
                sel.unregister(key.fileobj)
                open_pipes -= 1
            else:
                totals[key.data] += len(data)
                if len(bufs[key.data]) < cap:
                    bufs[key.data] += data[:cap - len(bufs[key.data])]
    sel.close()
    rc = proc.wait()
    proc.stdout.close()
    proc.stderr.close()
    return {'argv': argv, 'returncode': rc, 'stdout': bufs['out'].decode('utf-8', 'replace'), 'stdout_bytes': totals['out'],
            'stderr': bufs['err'].decode('utf-8', 'replace'), 'stderr_bytes': totals['err'], 'cap_bytes': cap,
            'cap_hit': totals['out'] > cap or totals['err'] > cap, 'complete': totals['out'] <= cap and totals['err'] <= cap}


class ProcOverCap(Exception):
    pass


def proc_read(path, cap):
    with open(path, 'rb') as fh:
        data = fh.read(cap + 1)
    if len(data) > cap:
        raise ProcOverCap('%s over %d bytes' % (path, cap))
    return data


class ProcFS:
    """Read-only /proc access; every method raises the OS error it meets (the scan classifies it)."""
    root = '/proc'

    def pids(self):
        with os.scandir(self.root) as it:
            return sorted(int(e.name) for e in it if e.name.isdigit())

    def stat(self, pid):
        try:
            raw = proc_read('%s/%d/stat' % (self.root, pid), CGROUP_CAP).decode('utf-8', 'replace')
        except (FileNotFoundError, ProcessLookupError):
            return None
        rest = raw[raw.rfind(')') + 2:].split()
        return {'comm': raw[raw.find('(') + 1:raw.rfind(')')], 'state': rest[0], 'ppid': int(rest[1]), 'pgid': int(rest[2]),
                'sid': int(rest[3]), 'start_ticks': int(rest[19])}

    def uids(self, pid):
        try:
            text = proc_read('%s/%d/status' % (self.root, pid), CGROUP_CAP).decode('utf-8', 'replace')
        except (FileNotFoundError, ProcessLookupError):
            return None
        for line in text.splitlines():
            if line.startswith('Uid:'):
                return [int(x) for x in line.split()[1:5]]
        return None

    def cmdline(self, pid):
        return proc_read('%s/%d/cmdline' % (self.root, pid), CMDLINE_CAP)

    def link(self, pid, name):
        return proc_link(self.root, pid, name)

    def fds(self, pid):
        out, n = {}, 0
        with os.scandir('%s/%d/fd' % (self.root, pid)) as it:
            for entry in it:
                n += 1
                if n > FD_CAP:
                    raise ProcOverCap('more than %d fds in pid %d' % (FD_CAP, pid))
                try:
                    out[entry.name] = proc_link(self.root, pid, 'fd/' + entry.name)
                except (FileNotFoundError, ProcessLookupError):
                    continue  # closed between the listing and the readlink
        return out

    def cgroup(self, pid):
        return proc_read('%s/%d/cgroup' % (self.root, pid), CGROUP_CAP).decode('utf-8', 'replace')

    def exe_stat(self, pid):
        """stat following the link /proc/<pid>/exe: the file the process is running, also when it has been unlinked."""
        st = os.stat('%s/%d/exe' % (self.root, pid))
        return {k: getattr(st, k) for k in EXE_STAT_FIELDS}


def proc_link(root, pid, name):
    """The only readlink of this script: a named link of one process under /proc; no ordinary file link ever comes here."""
    if type(pid) is not int or not PROC_LINK_RE.match(name):
        raise Refused('not a listed /proc link: %r %r' % (pid, name))
    return os.readlink('%s/%d/%s' % (root, pid, name))


def err_kind(exc):
    if isinstance(exc, (FileNotFoundError, ProcessLookupError)):
        return 'gone'
    if isinstance(exc, PermissionError):
        return 'denied'
    return 'error:%s' % type(exc).__name__


def under(path, root):
    return path == root or path.startswith(root.rstrip('/') + '/')


def arg_hits(arg, root):
    return re.search(re.escape(root.rstrip('/')) + r'(?:/|$|[\s=:,;"\'])', arg) is not None


def visible_paths(items):
    """(source, path) pairs of everything readable: command-line arguments, exe, cwd, root, open file targets."""
    out = []
    for a in items.get('cmdline') if isinstance(items.get('cmdline'), list) else []:
        out.append(('cmdline', a))
    for k in ('exe', 'cwd', 'root'):
        v = items.get(k)
        if isinstance(v, str):
            out.append((k, v[:-10] if v.endswith(' (deleted)') else v))
    fds = items.get('fd')
    if isinstance(fds, dict):
        for fd, t in sorted(fds.items()):
            if t.startswith('/'):
                out.append(('fd:%s' % fd, t[:-10] if t.endswith(' (deleted)') else t))
    return out


def hits_of(items, roots):
    found = []
    for src, p in visible_paths(items):
        for r in roots:
            if (arg_hits(p, r) if src == 'cmdline' else under(p, r)):
                found.append({'source': src, 'path': p, 'root': r})
                break
    return found


def driver_reasons(items, root_text):
    """cross_stage_ledger._processes_referencing L150-173, on what was already read: cmdline as a substring of the NUL-to-space
    text, cwd under the root as the link reads, the first fd under the root ( (deleted) removed, absolute targets only).  The
    source compares resolved paths; a /proc link is already resolved by the kernel and the root passed check_components."""
    reasons = []
    text = items.get('cmdline_raw')
    if isinstance(text, bytes) and root_text in text.replace(b'\0', b' ').decode('utf-8', 'replace'):
        reasons.append('cmdline')
    if isinstance(items.get('cwd'), str) and under(items['cwd'], root_text):
        reasons.append('cwd')
    if isinstance(items.get('fd'), dict):
        for fd, target in items['fd'].items():
            target = target[:-10] if target.endswith(' (deleted)') else target
            if target.startswith('/') and under(target, root_text):
                reasons.append('fd:%s' % fd)
                break
    return sorted(reasons)


def own_chain(fs, me, own_uid):
    """This script and its ancestors through PPID while the effective uid is ours; each parent must have started no later than
    its child (start ticks), read twice.  Returns (chain, confirmation)."""
    chain, pid, notes = [], me, []
    st = fs.stat(me)
    if st is None:
        return [], 'UNCONFIRMED: own /proc/self stat unreadable'
    while True:
        uids = fs.uids(pid)
        if uids is None:
            notes.append('pid %d vanished while walking the chain' % pid)
            break
        if uids[1] != own_uid:
            notes.append('chain ends at pid %d (%s), effective uid %d' % (pid, st['comm'], uids[1]))
            break
        chain.append({'pid': pid, 'comm': st['comm'], 'start_ticks': st['start_ticks'], 'ppid': st['ppid'], 'uids': uids})
        if st['ppid'] <= 0:
            break
        parent = fs.stat(st['ppid'])
        if parent is None:
            notes.append('parent %d of %d vanished' % (st['ppid'], pid))
            break
        if parent['start_ticks'] > st['start_ticks']:
            notes.append('parent %d started after child %d (start ticks %d > %d): not confirmed'
                         % (st['ppid'], pid, parent['start_ticks'], st['start_ticks']))
            return chain, 'UNCONFIRMED: ' + '; '.join(notes)
        pid, st = st['ppid'], parent
    again = [c for c in chain if (fs.stat(c['pid']) or {}).get('start_ticks') != c['start_ticks']]
    if again:
        return chain, 'UNCONFIRMED: start ticks changed for %s' % [c['pid'] for c in again]
    return chain, 'CONFIRMED (%d processes; %s)' % (len(chain), '; '.join(notes) or 'chain reached pid 1')


def read_items(fs, pid):
    items = {}

    def cmdline():
        raw = fs.cmdline(pid)
        items['cmdline_raw'] = raw
        return [a.decode('utf-8', 'replace') for a in raw.split(b'\0') if a]
    for name, get in (('cmdline', cmdline), ('exe', lambda: fs.link(pid, 'exe')), ('cwd', lambda: fs.link(pid, 'cwd')),
                      ('root', lambda: fs.link(pid, 'root')), ('fd', lambda: fs.fds(pid))):
        try:
            items[name] = get()
        except Exception as exc:
            items[name] = {'error': err_kind(exc)}
    return items


def cgroup_path(text):
    """The unified (`0::`) hierarchy path of /proc/<pid>/cgroup, else the `name=systemd` one."""
    paths = {}
    for line in text.splitlines():
        parts = line.split(':', 2)
        if len(parts) == 3:
            paths[parts[1]] = parts[2]
    return paths[''] if '' in paths else paths.get('name=systemd')


def companion_first_look(fs, pid, st, own_uid):
    """First reads for a `(sd-pam)` candidate: its parent's stat and uids; its items and cgroup only if it is of this account; the
    followed stat of its exe (fix1 note item 4) only after the parent is of this account, its exe link is on USER_MANAGER_EXES and its
    start ticks are still those read first.  Not reaching the stat, or failing it, leaves the check failed: no exemption."""
    ppid = st['ppid']
    pst = fs.stat(ppid)
    uids = fs.uids(ppid) if pst else None
    same = bool(uids) and uids[1] == own_uid
    look = {'parent_pid': ppid, 'parent_stat': pst, 'parent_uids': uids, 'parent_items': read_items(fs, ppid) if same else {}, 'parent_exe_stat': None}
    if same and look['parent_items'].get('exe') in USER_MANAGER_EXES and (fs.stat(ppid) or {}).get('start_ticks') == pst['start_ticks']:
        try:
            look['parent_exe_stat'] = fs.exe_stat(ppid)
        except Exception as exc:
            look['parent_exe_stat_error'] = err_kind(exc)
    else:
        look['parent_exe_stat_error'] = 'not attempted: parent not of this account, exe link not on the list, or start ticks changed'
    for who, p in (('child', pid), ('parent', ppid)):
        if who == 'parent' and not same:
            look['parent_cgroup'] = None
            continue
        try:
            look[who + '_cgroup'] = cgroup_path(fs.cgroup(p))
        except Exception as exc:
            look[who + '_cgroup'] = None
            look[who + '_cgroup_error'] = err_kind(exc)
    return look


def user_manager_companion(fs, rec, look, own_uid):
    """CL v0.83.2 / D-k: an account process with cmdline exactly `(sd-pam)` is the companion of this account's real user manager
    only if all hold, the stability items re-read at the end of the scan."""
    pst, pitems = look['parent_stat'], look['parent_items']
    pexe = pitems.get('exe') if isinstance(pitems.get('exe'), str) else None
    pxst = look.get('parent_exe_stat')
    pcmd = pitems.get('cmdline') if isinstance(pitems.get('cmdline'), list) else None
    service = '/user.slice/user-%d.slice/user@%d.service' % (own_uid, own_uid)
    pcg = look.get('parent_cgroup')
    child2, parent2 = fs.stat(rec['pid']), fs.stat(look['parent_pid'])
    checks = {
        'cmdline_exactly_(sd-pam)': rec.get('cmdline') == ['(sd-pam)'],
        'parent_alive': pst is not None,
        'parent_same_account': bool(look['parent_uids']) and look['parent_uids'][1] == own_uid,
        'parent_fully_readable': pst is not None and not any(isinstance(v, dict) and 'error' in v for v in pitems.values()),
        'parent_exe_is_system_systemd': pexe in USER_MANAGER_EXES,
        'parent_exe_target_root_owned': isinstance(pxst, dict) and pxst.get('st_uid') == 0,
        'parent_cmdline_has_--user': bool(pcmd) and '--user' in pcmd,
        'parent_ppid_is_1': pst is not None and pst['ppid'] == 1,
        'parent_started_before_child': pst is not None and pst['start_ticks'] <= rec['start_ticks'],
        'parent_cgroup_in_user_manager_service': isinstance(pcg, str) and (pcg == service or pcg.startswith(service + '/')),
        'child_cgroup_equals_parent': isinstance(look.get('child_cgroup'), str) and look.get('child_cgroup') == pcg,
        'child_start_ticks_unchanged': child2 is not None and child2['start_ticks'] == rec['start_ticks'],
        'parent_start_ticks_unchanged': parent2 is not None and pst is not None and parent2['start_ticks'] == pst['start_ticks'],
        'parent_child_relation_unchanged': child2 is not None and child2['ppid'] == look['parent_pid'],
    }
    return {'ok': all(checks.values()), 'checks': checks, 'failed': sorted(k for k, v in checks.items() if not v),
            'parent': {'pid': look['parent_pid'], 'exe': pexe, 'cmdline': pcmd, 'ppid': pst and pst['ppid'], 'exe_stat': pxst, 'exe_stat_error': look.get('parent_exe_stat_error'),
                       'start_ticks': pst and pst['start_ticks'], 'uids': look['parent_uids'], 'cgroup': pcg},
            'child_cgroup': look.get('child_cgroup')}


def scan_processes(fs, me, own_uid, project_root, target_roots, daemon_argv, watch_names, product_root):
    """The rules of CL v0.83.1-3 (a process of this project, or holding a reference to a target root, stops; this script and its
    confirmed parent chain are not another job; any other live process of this account that cannot be fully read stops; one
    `(sd-pam)` passing user_manager_companion has its unreadable items recorded instead), limited to this account: another
    account's process is classified from stat + status and counted, never read.  In addition, on the same reads, the driver's own
    _processes_referencing rule for the product root (except this pid, chain included), and h5-*.scope cgroups of this account."""
    chain, confirmation = own_chain(fs, me, own_uid)
    exempt = {c['pid']: c for c in chain}
    top = chain[-1] if chain else {}
    end_stat = fs.stat(top['ppid']) if top.get('ppid') else None
    end_uids = fs.uids(top['ppid']) if end_stat else None
    out = {'own_uid': own_uid, 'self_pid': me, 'own_session': [], 'own_session_confirmation': confirmation, 'own_chain_rows': chain,
           'chain_end_row': {'pid': top.get('ppid'), 'comm': (end_stat or {}).get('comm'), 'start_ticks': (end_stat or {}).get('start_ticks'), 'uids': end_uids},
           'project_processes': [], 'references': [], 'unreadable_same_account': [], 'exited_during_scan': [],
           'status_unreadable': [], 'zombies_same_account': [], 'real_uid_own_but_privileged': [], 'ledger_daemons': [],
           'unrelated_same_account': [], 'other_accounts_out_of_scope_count': 0, 'user_manager_companion': [],
           'driver_rule_references': [], 'h5_scope_processes': [], 'cgroup_unreadable': [], 'pids_listed': 0}
    sd_pam = []
    for pid in fs.pids():
        out['pids_listed'] += 1
        try:
            st = fs.stat(pid)
            uids = fs.uids(pid) if st else None
        except Exception as exc:
            out['status_unreadable'].append({'pid': pid, 'error': err_kind(exc)})
            continue
        if st is None or uids is None:
            out['exited_during_scan'].append({'pid': pid, 'when': 'stat/status'})
            continue
        rec = {'pid': pid, 'comm': st['comm'], 'state': st['state'], 'ppid': st['ppid'], 'sid': st['sid'], 'start_ticks': st['start_ticks'], 'uids': uids}
        if uids[1] != own_uid:
            if uids[0] == own_uid:
                out['real_uid_own_but_privileged'].append(rec)
            else:
                out['other_accounts_out_of_scope_count'] += 1
            continue
        if st['state'] in ('Z', 'X'):
            out['zombies_same_account'].append(rec)
            continue
        items = read_items(fs, pid)
        cg = None
        try:
            cg = cgroup_path(fs.cgroup(pid))
        except Exception as exc:
            if err_kind(exc) != 'gone':
                out['cgroup_unreadable'].append({'pid': pid, 'error': err_kind(exc)})
        try:
            after = fs.stat(pid)
        except Exception:
            after = None
        unreadable = sorted(k for k, v in items.items() if isinstance(v, dict) and 'error' in v)
        rec['unreadable'] = {k: items[k]['error'] for k in unreadable}
        rec['cgroup'] = cg
        cmd = items['cmdline'] if isinstance(items.get('cmdline'), list) else None
        rec['cmdline'] = [a[:300] for a in cmd[:32]] if cmd is not None else None
        if pid != me:
            reasons = driver_reasons(items, product_root)
            if reasons:
                out['driver_rule_references'].append({'pid': pid, 'start_ticks': st['start_ticks'], 'reasons': reasons, 'comm': st['comm']})
        if isinstance(cg, str) and SCOPE_RE.search(cg):
            out['h5_scope_processes'].append(rec)
        if pid in exempt and exempt[pid]['start_ticks'] == st['start_ticks']:
            out['own_session'].append(rec)
            continue
        if after is None or after['start_ticks'] != st['start_ticks']:
            out['exited_during_scan'].append({**rec, 'when': 'during item reads'})
            continue
        target = hits_of(items, target_roots)
        if cmd == ['(sd-pam)']:
            sd_pam.append({'rec': rec, 'items': items, 'look': companion_first_look(fs, pid, st, own_uid)})
            continue
        if unreadable:
            out['unreadable_same_account'].append(rec)
            continue
        if cmd == daemon_argv:
            out['ledger_daemons'].append({**rec, 'fd_targets': sorted(set(p for s, p in visible_paths(items) if s.startswith('fd:')))})
            if target:
                out['references'].append({**rec, 'role': 'ledger_daemon', 'hits': target})
            continue
        project = hits_of(items, [project_root])
        names = [w for w in watch_names if any(os.path.basename(a) == w or a.endswith('/' + w) for a in cmd)]
        if project or names:
            out['project_processes'].append({**rec, 'hits': project, 'watch_names': names})
            if target:
                out['references'].append({**rec, 'role': 'same_account', 'hits': target})
            continue
        out['unrelated_same_account'].append({'pid': pid, 'comm': st['comm'], 'start_ticks': st['start_ticks']})
    for c in sd_pam:
        rec = c['rec']
        res = user_manager_companion(fs, rec, c['look'], own_uid)
        target, project = hits_of(c['items'], target_roots), hits_of(c['items'], [project_root])
        exempted = res['ok'] and len(sd_pam) == 1 and not target and not project
        out['user_manager_companion'].append({**rec, 'exempt': exempted, 'only_one': len(sd_pam) == 1, **res,
                                              'readable_target_hits': target, 'readable_project_hits': project})
        if target:
            out['references'].append({**rec, 'role': 'sd_pam', 'hits': target})
        if project:
            out['project_processes'].append({**rec, 'hits': project, 'watch_names': []})
        if not exempted and rec['unreadable']:
            out['unreadable_same_account'].append({**rec, 'sd_pam_failed': res['failed'], 'only_one': len(sd_pam) == 1})
    out['stop_reasons'] = [k for k in ('project_processes', 'references', 'unreadable_same_account', 'status_unreadable', 'h5_scope_processes') if out[k]]
    if len(sd_pam) > 1:
        out['stop_reasons'].append('more_than_one_sd_pam')
    if not any(c['pid'] == me for c in out['own_session']):
        out['stop_reasons'].append('own_script_not_identified')
    out['ok'] = not out['stop_reasons']
    gaps = {'unreadable_same_account': len(out['unreadable_same_account']), 'status_unreadable': len(out['status_unreadable']),
            'exited_during_scan': len(out['exited_during_scan']), 'cgroup_unreadable': len(out['cgroup_unreadable']),
            'own_session_unreadable': sum(1 for r in out['own_session'] if r['unreadable'] and r['pid'] != me)}
    out['coverage'] = {'gaps': gaps, 'complete_in_scope': not any(gaps.values()),
                       'out_of_scope_other_accounts': out['other_accounts_out_of_scope_count'],
                       'real_uid_own_but_privileged': len(out['real_uid_own_but_privileged']),
                       'note': 'this account only; a reading of this observation; a process in another mount namespace reports its links in its own view'}
    return out


def bound_rec_lists(res):
    """Rows are bounded per list; the counts stay whole."""
    chain_rows = res.pop('own_chain_rows', None)
    counts, hit = {}, False
    for k, v in list(res.items()):
        if isinstance(v, list) and k != 'stop_reasons':
            counts[k] = len(v)
            hit = hit or len(v) > REC_ROWS
            rows = []
            for r in v[:REC_ROWS]:
                r = dict(r)
                for inner in ('hits', 'fd_targets'):
                    if inner in r:
                        hit = hit or len(r[inner]) > REC_ROWS
                        r[inner] = r[inner][:REC_ROWS]
                rows.append(r)
            res[k] = rows
    res['own_chain'], res['chain_end'] = chain_rows, res.pop('chain_end_row', None)
    res.update(list_counts=counts, cap_hit=hit, complete=not hit)
    return res


GAP_ITEMS = {'cwd', 'exe', 'fd', 'root'}
SCOPE_SESSION_RE = re.compile(r'^/user\.slice/user-[0-9]+\.slice/session-[0-9]+\.scope$')
OTHER_GAPS = ('unreadable_same_account', 'status_unreadable', 'exited_during_scan', 'cgroup_unreadable')

def own_session_gap(scan, me, own_uid, account, stale):
    """Whether the one gap of this scan is the restricted /proc items of the sshd of THIS session, checked afresh from the current process
    up.  A name is required but never enough: the row must be the top of the confirmed chain from this script, with its exact uids, cgroup and
    root parent.  stale is the identity accepted for G2 only: it is refused here, never reused.  Returns {'accepted': bool, 'failed': [...],
    'identity': {...}}; accepted leaves the criterion None and only allows the start check to go on."""
    cov = scan.get('coverage') or {}
    gaps = cov.get('gaps') or {}
    rows = [r for r in scan.get('own_session') or [] if r.get('unreadable') and r.get('pid') != me]
    chain = scan.get('own_chain') or []
    end = scan.get('chain_end') or {}
    row = rows[0] if len(rows) == 1 else {}
    top = chain[-1] if chain else {}
    by_pid = {r.get('pid'): r for r in scan.get('own_session') or []}
    cgroup = row.get('cgroup')
    checks = {
        'chain_confirmed': str(scan.get('own_session_confirmation') or '').startswith('CONFIRMED'),
        'chain_starts_at_this_process': bool(chain) and chain[0].get('pid') == me,
        'chain_links_by_ppid': all(chain[i].get('ppid') == chain[i + 1].get('pid') for i in range(len(chain) - 1)),
        'exactly_one_gap': len(rows) == 1 and gaps.get('own_session_unreadable') == 1,
        'other_gaps_zero': bool(gaps) and all(gaps.get(k) == 0 for k in OTHER_GAPS),
        'no_readable_reference': scan.get('complete') is True and not scan.get('driver_rule_references') and not scan.get('references')
                                 and not scan.get('project_processes') and not scan.get('h5_scope_processes'),
        'scan_rules_ok': scan.get('ok') is True,
        'gap_row_is_top_of_chain': bool(row) and top.get('pid') == row.get('pid') and top.get('start_ticks') == row.get('start_ticks'),
        'gap_items_are_restricted_proc_items': bool(row.get('unreadable')) and set(row['unreadable']) <= GAP_ITEMS and set(row['unreadable'].values()) == {'denied'},
        'uids_all_this_account': row.get('uids') == [own_uid] * 4,
        'parent_is_root_sshd': end.get('pid') == row.get('ppid') and bool(row) and (end.get('uids') or [None, None])[1] == 0 and end.get('comm') == 'sshd'
                               and type(end.get('start_ticks')) is int and end['start_ticks'] <= row.get('start_ticks', -1),
        'name_is_this_account_sshd': row.get('comm') == 'sshd' and row.get('cmdline') == ['sshd: %s@notty' % account],
        'cgroup_is_a_session_scope': isinstance(cgroup, str) and SCOPE_SESSION_RE.match(cgroup) is not None,
        'chain_shares_the_cgroup': bool(chain) and all((by_pid.get(c.get('pid')) or {}).get('cgroup') == cgroup for c in chain),
        'not_the_g2_identity': bool(row) and (row.get('pid'), row.get('start_ticks')) != (stale.get('pid'), stale.get('start_ticks')),
    }
    failed = sorted(k for k, v in checks.items() if not v)
    identity = {k: row.get(k) for k in ('pid', 'start_ticks', 'uids', 'ppid', 'sid', 'cgroup', 'comm', 'cmdline', 'unreadable')} if row else None
    return {'accepted': not failed, 'failed': failed, 'checks': checks, 'identity': identity, 'chain': [c.get('pid') for c in chain], 'chain_end': end}


def process_columns(scan, me, own_uid, account, stale):
    """(criterion value, gap evaluation): False on a readable hit, True on complete coverage, None otherwise; the None stays None."""
    if not scan or 'error' in scan or 'coverage' not in scan:
        return None, None
    if scan.get('driver_rule_references'):
        return False, None
    cov = scan['coverage']
    if cov.get('complete_in_scope') is True and scan.get('complete') is True:
        return True, None
    return None, own_session_gap(scan, me, own_uid, account, stale)


def guard(path):
    """The only way to a file: the name is judged as text against the list, then the path is verified component by component.  Returns the lstat of a regular file or raises."""
    if not isinstance(path, str) or not path.startswith('/') or os.path.normpath(path) != path:
        raise Refused('not a normal absolute path: %r' % (path,))
    if path not in exact_files():
        raise Refused('not on the read list: %s' % path)
    s = check_components(path)
    if not stat.S_ISREG(s.st_mode):
        raise Refused('not a regular file: %s' % path)
    return s


def bounded_read(path, cap):
    """A whole file or no content: over the cap nothing is read; changed during the read, no content.  Returns (data or None, meta)."""
    s = guard(path)
    meta = {'path': path, 'state': PRESENT, 'size': s.st_size, 'mode': oct(s.st_mode), 'mtime_ns': s.st_mtime_ns, 'cap_bytes': cap, 'complete': False, 'cap_hit': False, 'sha256': None}
    if s.st_size > cap:
        meta.update(cap_hit=True, incomplete_reason='over_cap')
        return None, meta
    data, m = read_capped(path, cap, s)
    final = check_components(path)
    if not m['complete'] or (final.st_ino, final.st_size, final.st_mtime_ns) != (s.st_ino, s.st_size, s.st_mtime_ns):
        meta.update(incomplete_reason='changed_during_read')
        return None, meta
    meta.update(complete=True, sha256=sha(data))
    return data, meta


def send_parts(section, label, data):
    parts = (len(data) + CHUNK - 1) // CHUNK
    for i in range(parts):
        emit(section, {'item': label, 'part': i, 'parts': parts, 'b64': base64.b64encode(data[i * CHUNK:(i + 1) * CHUNK]).decode('ascii')})


def path_state(path):
    """Four-state existence of one path, no link followed, nothing created."""
    try:
        s = check_components(path)
    except FileNotFoundError as exc:
        return dict(err(exc), path=path, exists=False)
    except Exception as exc:
        return dict(err(exc), path=path)
    kind = 'dir' if stat.S_ISDIR(s.st_mode) else 'file' if stat.S_ISREG(s.st_mode) else 'socket' if stat.S_ISSOCK(s.st_mode) else 'other'
    return {'path': path, 'state': PRESENT, 'exists': True, 'kind': kind, 'mode': oct(s.st_mode), 'size': s.st_size, 'ino': s.st_ino, 'mtime_ns': s.st_mtime_ns}


def proc_signal_masks(pid):
    """SigIgn, SigCgt and SigBlk of one process.  bit 1 (value 2) is the interrupt number: an ignored one would make the planned stop do nothing."""
    text = proc_read('/proc/%d/status' % pid, CGROUP_CAP).decode('utf-8', 'replace')
    rows = dict(l.split(':', 1) for l in text.splitlines() if ':' in l)
    masks = {k: int(rows[k].strip(), 16) for k in ('SigIgn', 'SigCgt', 'SigBlk') if k in rows}
    masks.update(interrupt_ignored=bool(masks.get('SigIgn', 0) & 2), interrupt_caught=bool(masks.get('SigCgt', 0) & 2), interrupt_blocked=bool(masks.get('SigBlk', 0) & 2))
    return masks


def read_status(endpoint_path):
    """The one socket send of this library: the read-only status request.  Returns the parsed result."""
    if not stat.S_ISSOCK(check_components(endpoint_path).st_mode):
        raise Refused('ledger endpoint is not a socket: %s' % endpoint_path)
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.settimeout(60)
    s.connect(endpoint_path)
    s.sendall(STATUS_REQUEST)
    line = s.makefile('rb').readline(RPC_CAP)
    s.close()
    if not line.endswith(b'\n'):
        raise Refused('status response over its cap')
    resp = json.loads(line)
    if resp.get('ok') is not True or not isinstance(resp.get('result'), dict):
        raise Refused('status refused: %r' % (resp.get('error'),))
    return resp['result'], sha(line), len(line)


def status_summary(result):
    """Everything status says, without the free-bytes reading that moves by itself; every open row whole, the others counted."""
    res = result.get('reservations') if isinstance(result.get('reservations'), list) else []
    states = {}
    for r in res:
        states[r.get('state')] = states.get(r.get('state'), 0) + 1
    return {'schema': result.get('schema'), 'stages': result.get('stages'), 'inflight_unwritten_bytes': result.get('inflight_unwritten_bytes'), 'reserve_free_bytes': result.get('reserve_free_bytes'), 'state_counts': states, 'reservation_rows': len(res),
            'active_rows': [r for r in res if r.get('state') == 'ACTIVE'], 'held_rows': [r for r in res if r.get('state') == 'HELD'], 'reservations_sha256': sha(json.dumps(res, sort_keys=True, ensure_ascii=True).encode('ascii'))}


def stat_of(pid):
    """(state, row): 'gone' only on absence, 'same process' is judged by the caller from start ticks; anything else unreadable."""
    try:
        st = ProcFS().stat(pid)
    except OSError as exc:
        return 'unreadable', {'error': repr(exc)}
    return ('gone', None) if st is None else ('present', st)


def load_l2():
    """ledger_migration_l2.py from the payload, its SHA checked first; run from memory, nothing written."""
    data = base64.b64decode(PAYLOAD['l2']['b64'])
    if sha(data) != PAYLOAD['l2']['sha256']:
        raise Refused('the migration library differs from its bound SHA')
    ns = {'__name__': 'ledger_migration_l2_bound'}
    exec(compile(data, 'ledger_migration_l2.py', 'exec'), ns)
    return ns


def read_snapshot(db, l2):
    """The logical snapshot through the bound library on a read-only, immutable open.  Side-file sizes are read before and after: a non-empty -wal means this view may lack what it holds."""
    import sqlite3

    def sides():
        out = {}
        for suffix in ('', '-wal', '-shm', '-journal'):
            row = path_state(db + suffix)
            out[suffix or 'db'] = row.get('size') if row.get('exists') else (None if row.get('state') == ABSENT else 'unreadable')
        return out
    before = sides()
    if re.search(r'[?#%]', db):
        raise Refused('not a path this script opens: %s' % db)
    con = sqlite3.connect('file:' + db + '?mode=ro&immutable=1', uri=True, isolation_level=None)
    try:
        snapshot = l2['logical_snapshot'](con)
    finally:
        con.close()
    after = sides()
    view = 'confirmed' if before == after and not before.get('-wal') and not before.get('-journal') else 'unconfirmed_side_data'
    return snapshot, {'view': view, 'sides_before': before, 'sides_after': after, 'sha256': l2['snapshot_sha256'](snapshot), 'row_counts': {t: len(r) for t, r in snapshot['tables'].items()}}
