"""CL v0.88.1 C-2R server side for driver v4.1 (derived from CL v0.83.4 remote_c2_v4_1.py f5b7dc5f; stdin to python -B -I -;
the runner prepends PAYLOAD_B64).  One mode per call (PAYLOAD['mode']), one SSH per call.  -B keeps bytecode out of the code
dir, -I keeps the user site / environment out; no -S: the deployed v4_rules needs numpy.
  deploy     pre-deploy criteria (the three targets absent, the code dir exactly its 14 files, control dir = expected state,
             payload = registered SHAs, process scan clean) -> write ONLY the three new files into the control dir, in the
             fixed order approval note -> record -> config, each 'xb' (exclusive), SHA-checked before and after, mode 0444
             -> exact re-reading -> stop.  Never launches, never runs the start check.  A failure after the write branch
             was entered reports what is on disk with SHAs and stops: nothing removed, nothing completed, nothing retried.
  preflight  the full read-only observation and criteria; never launches.
  launch     the same observation and criteria, observed anew; only if every criterion holds the driver's own
             `launch <config> <sha> train-s02-batch-0003 train-s02-batch-0001` (detached), once.
Unchanged from v0.83.4: emit, run, sha_file, stat_tuple, sha_stat, listing, status_rpc, isolation_ledger, bindings, loginctl,
four_gates, stat_fields, launch, sha_bytes, put and the whole process scan (rules SUPP1 1-5, (sd-pam) D-k).
v0.88 / v0.88.1 changes:
  * D-q extended: exactly two provenance records leave the server bindings (c2.derived_from, c2r.derived_from), each only
    when it is exactly the registered record; any other non-absolute binding still fails the criterion.
  * the control dir: the 24 names CL87 observed plus, after deploy, the three new files; the pre-stage-C entries as bound
    by the v0.83.4 launch payload; progress.jsonl = the 15-line baseline; stage C additions by what is locally known.  The
    other files of train-s02-batch-0002/run-.../ have no local baseline: they are recorded, not judged.
  * the old 0003 (token 611e9a08) is checked, never entered: receipt SHA, ledger CLOSED_RESIDUAL + actual, residual names
    and sizes, tree_state by stat walk (isolation and billing, not a content check), no process reference.
  * four gates: the unchanged formula on the new plan (next 0003-r2; future 0004, 0005, 0001).
  * memory snapshot with the server time in preflight and launch: background only, never a criterion; a failed read is
    recorded and changes nothing; nothing signals anything.
  * must_contain proves only that a text is present in a source file; nothing here reads it as the driver understanding
    the authorization.
Writes nothing except in deploy; sends no signal; the ledger only via RPC `status`."""
import base64
import hashlib
import json
import os
import re
import socket
import sqlite3
import stat
import subprocess
import sys
import time

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)
FIXED_START, FIXED_THROUGH = 'train-s02-batch-0003', 'train-s02-batch-0001'  # the formal launch arguments
PLAN = ('train-s02-batch-0003', 'train-s02-batch-0004', 'train-s02-batch-0005', 'train-s02-batch-0001')
MODES = ('deploy', 'preflight', 'launch')
TOOL_VERSION = 'cl-v0.88.1'
# D-q: the provenance records of the config (where it was derived from; only on the local machine)
PROVENANCE = {('c2', 'derived_from'): {'path': 'SERIAL_CONFIG_C2_DRAFT.json', 'sha256': '3dd2951a84c232734089dbebca2e3cf3191df9198894a6a68e730009ed536a02'},
              ('c2r', 'derived_from'): {'path': 'SERIAL_CONFIG_C2_v4_1_DRAFT.json', 'sha256': 'b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f'}}
# the system systemd binary (readlink of exe), plain or unlinked since the process started (D-k: exact strings only)
USER_MANAGER_EXES = ('/usr/lib/systemd/systemd', '/lib/systemd/systemd',
                     '/usr/lib/systemd/systemd (deleted)', '/lib/systemd/systemd (deleted)')
EXE_STAT_FIELDS = ('st_uid', 'st_nlink', 'st_ino', 'st_dev', 'st_size', 'st_mode')
SD_PAM_HISTORY = {'pid': 1722555, 'start_ticks': 529841779, 'ppid': 1722553,
                  'source': 'task_D_v0_40 PREFLIGHT_BLOCKER.md 84a7753a / PROC_PREFLIGHT_RAW.json b34a0ad6 (2026-10-24)'}


# ---------- unchanged from remote_stage_c.py (4cebace2) ----------
def emit(kind, **kw):
    sys.stdout.write(json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, sort_keys=True, default=str) + '\n')
    sys.stdout.flush()


def run(cmd, timeout=120):
    try:
        cp = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        return {'cmd': cmd, 'returncode': cp.returncode, 'stdout': cp.stdout[-20000:], 'stderr': cp.stderr[-4000:]}
    except Exception as exc:
        return {'cmd': cmd, 'error': repr(exc)}


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(8 << 20), b''):
            h.update(block)
    return h.hexdigest()


def stat_tuple(path):
    try:
        s = os.stat(path)
        return [s.st_ino, s.st_size, s.st_mtime_ns]
    except OSError:
        return None


def sha_stat(path):
    out = {'path': path, 'exists': os.path.lexists(path), 'is_symlink': os.path.islink(path)}
    try:
        if not os.path.isfile(path):
            out['is_file'] = False
            return out
        out['is_file'] = True
        before = stat_tuple(path)
        out.update(size=before[1], sha256=sha_file(path), stable=before == stat_tuple(path))
    except Exception as exc:
        out['error'] = repr(exc)
    return out


def listing(root):
    out = {}
    for base, dirs, names in os.walk(root):
        dirs.sort()
        for n in sorted(dirs) + sorted(names):
            p = os.path.join(base, n)
            st = os.lstat(p)
            kind = 'f' if stat.S_ISREG(st.st_mode) else 'd' if stat.S_ISDIR(st.st_mode) else 'l' if stat.S_ISLNK(st.st_mode) else 'o'
            rec = {'kind': kind, 'size': st.st_size, 'mode': oct(st.st_mode), 'mtime_ns': st.st_mtime_ns}
            if kind == 'f':
                rec['sha256'] = sha_file(p)
            out[os.path.relpath(p, root)] = rec
    return out


def status_rpc(endpoint):
    """RPC `status` only (the op is fixed here)."""
    kind = endpoint['kind']
    sock = socket.socket(socket.AF_UNIX if kind == 'unix' else socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(60)
    try:
        sock.connect(endpoint['path'] if kind == 'unix' else (endpoint.get('host', '127.0.0.1'), int(endpoint['port'])))
        sock.sendall((json.dumps({'op': 'status'}, sort_keys=True) + '\n').encode('utf-8'))
        with sock.makefile('rb') as handle:
            return json.loads(handle.readline(64 * 1024 * 1024).decode('utf-8'))
    finally:
        sock.close()


def isolation_ledger(db):
    side = {s: stat_tuple(db + s) for s in ('', '-wal', '-shm', '-journal')}
    out = {'path': db, 'stat_before': side, 'open': 'mode=ro&immutable=1'}
    try:
        con = sqlite3.connect('file:' + db + '?mode=ro&immutable=1', uri=True, isolation_level=None)
        try:
            tables = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")]
            out['tables'] = sorted(tables)
            if 'reservations' in tables:
                out['active_held_reserved_sum'] = con.execute(
                    "SELECT COALESCE(SUM(reserved_bytes),0) FROM reservations WHERE state IN ('ACTIVE','HELD')").fetchone()[0]
                out['active_held_unwritten_sum'] = con.execute(
                    "SELECT COALESCE(SUM(MAX(reserved_bytes-actual_written_bytes,0)),0) FROM reservations "
                    "WHERE state IN ('ACTIVE','HELD')").fetchone()[0]
        finally:
            con.close()
    except Exception as exc:
        out['error'] = repr(exc)
    out['stat_after'] = {s: stat_tuple(db + s) for s in ('', '-wal', '-shm', '-journal')}
    return out


def bindings(cfg):
    found = {}

    def walk(n):
        if isinstance(n, dict):
            if isinstance(n.get('path'), str) and isinstance(n.get('sha256'), str):
                found.setdefault(n['path'], set()).add(n['sha256'])
            for v in n.values():
                walk(v)
        elif isinstance(n, list):
            for v in n:
                walk(v)
    walk(cfg)
    for name, digest in cfg['e_sha256'].items():
        found.setdefault(cfg['e_dir'] + '/' + name, set()).add(digest)
    for rel, digest in cfg['unitraj_source_sha256'].items():
        found.setdefault(cfg['unitraj_root'] + '/' + rel, set()).add(digest)
    found.setdefault(cfg['c_dir'] + '/cross_stage_ledger.py', set()).add(cfg['cross_stage_ledger_sha256'])
    return {p: sorted(s) for p, s in sorted(found.items())}


def loginctl(user):
    show = run(['loginctl', 'show-user', user]) if user else {'error': 'no user'}
    lines = (show.get('stdout') or '').splitlines()
    return {'returncode': show.get('returncode'), 'fields': [l for l in lines if not l.startswith('Sessions=')],
            'session_count': len(next((l for l in lines if l.startswith('Sessions=')), 'Sessions=').split('=', 1)[1].split()),
            'user_manager': run(['systemctl', '--user', 'is-system-running']).get('stdout', '').strip()}


def four_gates(status, free, external, seq, idx0, S, D, shared_budget):
    nxt = S.reservation_of(seq[idx0], D)
    after = S.future_obligations(seq, idx0, D)
    sums = {'unwritten': status['inflight_unwritten_bytes'] + external,
            'artifacts': [{'stage': s, 'actual_allocated_bytes': v['committed_bytes']} for s, v in status['stages'].items()],
            'reservations': [r for r in status['reservations'] if r['state'] in ('ACTIVE', 'HELD')]}
    budgets = {s: {'cap_bytes': v['cap_bytes'], 'fixed_overhead_bytes': v['fixed_overhead_bytes']} for s, v in status['stages'].items()}
    gcfg = {'reserve_free_bytes': status['reserve_free_bytes'], 'budgets': budgets}
    out = {'next_batch': seq[idx0]['batch_id'], 'next_reservation': nxt, 'future_after_next': after['total'],
           'future_items': after['items'], 'production_inflight': status['inflight_unwritten_bytes'], 'external': external}
    for label, future in (('A_driver', after['total']), ('B_including_next', after['total'] + nxt)):
        r = shared_budget.evaluate(sums, gcfg, free, {'autobot_h5': future}, {'autobot_h5': nxt})
        st = r['stages']['autobot_h5']
        base = st['committed'] + st['reserved'] + st['fixed']
        out[label] = {'passed': r['passed'], 'future': future,
                      'readings': {'realtime_free_minus_inflight_minus_next': r['projected_realtime_free'],
                                   'completion_free_minus_inflight_minus_future': r['projected_completion_free'],
                                   'stage_committed_reserved_fixed_plus_future': base + st['future'],
                                   'stage_committed_reserved_fixed_plus_next': base + st['next'],
                                   'floor': shared_budget.FLOOR, 'cap': st['cap']},
                      'evaluate': r}
    return out


def stat_fields(pid):
    try:
        raw = open('/proc/%d/stat' % pid).read()
        rest = raw[raw.rfind(')') + 2:].split()
        return {'state': rest[0], 'ppid': int(rest[1]), 'pgid': int(rest[2]), 'sid': int(rest[3]), 'start_ticks': int(rest[19])}
    except (OSError, ValueError, IndexError):
        return None


def launch(cfg, obs):
    code, control = PAYLOAD['code_dir'], PAYLOAD['control_dir']
    argv = [cfg['python'], '-B', '-I', os.path.join(code, 'serial_driver.py'), 'launch', obs['config']['path'],
            obs['config']['sha256'], PAYLOAD['start'], PAYLOAD['through']]
    res = run(argv)
    emit('launch_command', **res)
    try:
        info = json.loads([l for l in res['stdout'].splitlines() if l.startswith('{')][-1])
        pid = int(info['pid'])
    except Exception as exc:
        emit('launch_failed', error=repr(exc))
        emit('done', launched=False)
        sys.exit(5)
    first = fields = stat_fields(pid)
    deadline = time.time() + 15
    while fields and fields['ppid'] != 1 and time.time() < deadline:
        time.sleep(0.5)
        fields = stat_fields(pid) or fields  # keep the last observation if the driver has already exited
    time.sleep(5)
    fields = stat_fields(pid) or fields
    logs = sorted(n for n in os.listdir(control) if n.startswith(info.get('logs', 'driver-')))

    def head(name):
        try:
            return open(os.path.join(control, name), 'rb').read(8192).decode('utf-8', 'replace')
        except OSError:
            return None
    try:
        cmdline = open('/proc/%d/cmdline' % pid, 'rb').read().replace(b'\0', b' ').decode()
    except OSError:
        cmdline = None
    emit('driver_started', pid=pid, launch_info=info, first_stat=first, stat=fields, alive=stat_fields(pid) is not None,
         ppid_is_1=bool(fields) and fields['ppid'] == 1, own_session=bool(fields) and fields['sid'] == pid, cmdline=cmdline,
         logs=logs, log_heads={n: head(n) for n in logs}, control_listing=sorted(os.listdir(control)))
    emit('loginctl_after', **loginctl(obs['user']))


# ---------- unchanged from remote_stage_b.py (2f36083a) ----------
def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def put(path, item):
    data = base64.b64decode(item['b64'])
    if sha_bytes(data) != item['sha256']:
        raise ValueError('payload SHA mismatch before write: ' + path)
    with open(path, 'xb') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    if sha_file(path) != item['sha256']:
        raise ValueError('SHA mismatch after write: ' + path)
    os.chmod(path, 0o444)
    s = os.lstat(path)
    return {'path': path, 'size': s.st_size, 'mode': oct(s.st_mode), 'sha256': item['sha256']}


# ---------- new: process scan (CL v0.83.1 supplementary note 1, rules 1-5) ----------
class ProcFS:
    """Read-only /proc access; every method raises the OS error it meets (the scan classifies it)."""
    root = '/proc'

    def pids(self):
        return sorted(int(n) for n in os.listdir(self.root) if n.isdigit())

    def stat(self, pid):
        try:
            raw = open('%s/%d/stat' % (self.root, pid)).read()
        except (FileNotFoundError, ProcessLookupError):
            return None
        rest = raw[raw.rfind(')') + 2:].split()
        return {'comm': raw[raw.find('(') + 1:raw.rfind(')')], 'state': rest[0], 'ppid': int(rest[1]), 'pgid': int(rest[2]),
                'sid': int(rest[3]), 'start_ticks': int(rest[19])}

    def uids(self, pid):
        try:
            for line in open('%s/%d/status' % (self.root, pid)):
                if line.startswith('Uid:'):
                    return [int(x) for x in line.split()[1:5]]
        except (FileNotFoundError, ProcessLookupError):
            return None
        return None

    def cmdline(self, pid):
        raw = open('%s/%d/cmdline' % (self.root, pid), 'rb').read()
        return [a.decode('utf-8', 'replace') for a in raw.split(b'\0') if a]

    def link(self, pid, name):
        return os.readlink('%s/%d/%s' % (self.root, pid, name))

    def fds(self, pid):
        out = {}
        for fd in os.listdir('%s/%d/fd' % (self.root, pid)):
            try:
                out[fd] = os.readlink('%s/%d/fd/%s' % (self.root, pid, fd))
            except (FileNotFoundError, ProcessLookupError):
                continue  # closed between listdir and readlink
        return out

    def cgroup(self, pid):
        return open('%s/%d/cgroup' % (self.root, pid)).read()

    def exe_stat(self, pid):
        """stat following the link /proc/<pid>/exe: the file the process is running, also when it has been unlinked
        (not lstat of the link, not the path with ` (deleted)` stripped)."""
        st = os.stat('%s/%d/exe' % (self.root, pid))
        return {k: getattr(st, k) for k in EXE_STAT_FIELDS}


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


def own_chain(fs, me, own_uid):
    """This script and its ancestors through PPID while the effective uid is ours; each parent must have started no
    later than its child (start ticks), read twice.  Returns (chain, confirmation)."""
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
    for name, get in (('cmdline', lambda: fs.cmdline(pid)), ('exe', lambda: fs.link(pid, 'exe')), ('cwd', lambda: fs.link(pid, 'cwd')),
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


def companion_first_look(fs, pid, st):
    """First reads for a `(sd-pam)` candidate: its parent (stat, uids, every item, stat of the running exe) and both
    cgroups."""
    ppid = st['ppid']
    pst = fs.stat(ppid)
    look = {'parent_pid': ppid, 'parent_stat': pst, 'parent_uids': fs.uids(ppid) if pst else None,
            'parent_items': read_items(fs, ppid) if pst else {}, 'parent_exe_stat': None}
    if pst:
        try:
            look['parent_exe_stat'] = fs.exe_stat(ppid)
        except Exception as exc:
            look['parent_exe_stat_error'] = err_kind(exc)
    for who, p in (('child', pid), ('parent', ppid)):
        try:
            look[who + '_cgroup'] = cgroup_path(fs.cgroup(p))
        except Exception as exc:
            look[who + '_cgroup'] = None
            look[who + '_cgroup_error'] = err_kind(exc)
    return look


def user_manager_companion(fs, rec, look, own_uid):
    """CL v0.83.2 §1(a) + approval note 1: an account process with cmdline exactly `(sd-pam)` is the companion of this
    account's real user manager only if all hold, the stability items re-read at the end of the scan.  The parent is
    the real user manager not by a name: its exe resolves to the system systemd binary, its cmdline has `--user`, it is
    a child of pid 1, fully readable, of this account, and its cgroup is this account's user@<uid>.service, the same
    cgroup as the child's; parent / child start ticks and the parent-child relation unchanged.
    v0.83.3 (D-k): the exe readlink is one of the four USER_MANAGER_EXES strings and the running file is owned by root."""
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
    history = {k: {'now': v, 'recorded_2026_10_24': SD_PAM_HISTORY[k], 'equal': v == SD_PAM_HISTORY[k]}
               for k, v in (('pid', rec['pid']), ('start_ticks', rec['start_ticks']), ('ppid', rec['ppid']))}
    return {'ok': all(checks.values()), 'checks': checks, 'failed': sorted(k for k, v in checks.items() if not v),
            'parent': {'pid': look['parent_pid'], 'exe': pexe, 'cmdline': pcmd, 'ppid': pst and pst['ppid'],
                       'exe_form': (None if pexe not in USER_MANAGER_EXES else 'deleted' if pexe.endswith(' (deleted)') else 'plain'),
                       'exe_stat': pxst, 'exe_stat_error': look.get('parent_exe_stat_error'),
                       'start_ticks': pst and pst['start_ticks'], 'uids': look['parent_uids'], 'cgroup': pcg,
                       'unreadable': sorted(k for k, v in pitems.items() if isinstance(v, dict) and 'error' in v)},
            'child_cgroup': look.get('child_cgroup'), 'cgroup_errors': {k: look[k] for k in ('child_cgroup_error', 'parent_cgroup_error') if k in look},
            'history_comparison': {'source': SD_PAM_HISTORY['source'], 'note': 'comparison only, not a condition', **history}}


def scan_processes(fs, me, own_uid, project_root, target_roots, daemon_argv, watch_names):
    """Rules: (1) another driver / writer job of this project, or any process holding a reference to a target dir or
    product, stops; (2) this script and the control processes confirmed by parent chain + start ticks as this
    session's are not another job (their unreadable fds are recorded only, never a name-based exemption); (3) other
    users' unreadable processes are recorded as blind spots; (4) any other live process of this account whose
    cmdline / exe / cwd / root / fds cannot all be read stops -- an absent project path on its command line does not
    make it unrelated; processes that exit during the scan are recorded apart; (5) no further exception.
    v0.83.2: an account process with cmdline exactly `(sd-pam)` that passes user_manager_companion, and is the only
    such process, has its unreadable items recorded instead of stopping; its readable items still stop on a hit."""
    chain, confirmation = own_chain(fs, me, own_uid)
    exempt = {c['pid']: c for c in chain}
    out = {'own_uid': own_uid, 'self_pid': me, 'own_session': [], 'own_session_confirmation': confirmation,
           'project_processes': [], 'references': [], 'unreadable_same_account': [], 'blind_spots_other_users': [],
           'real_uid_own_but_privileged': [], 'exited_during_scan': [], 'ledger_daemons': [],
           'unrelated_same_account': [], 'unrelated_other_users_count': 0, 'user_manager_companion': []}
    sd_pam = []  # v0.83.2: every account process whose cmdline is exactly `(sd-pam)`, judged after the loop
    for pid in fs.pids():
        st = fs.stat(pid)
        uids = fs.uids(pid) if st else None
        if st is None or uids is None:
            out['exited_during_scan'].append({'pid': pid, 'when': 'stat/status'})
            continue
        rec = {'pid': pid, 'comm': st['comm'], 'state': st['state'], 'ppid': st['ppid'], 'start_ticks': st['start_ticks'], 'uids': uids}
        items = {}
        for name, get in (('cmdline', lambda: fs.cmdline(pid)), ('exe', lambda: fs.link(pid, 'exe')),
                          ('cwd', lambda: fs.link(pid, 'cwd')), ('root', lambda: fs.link(pid, 'root')), ('fd', lambda: fs.fds(pid))):
            try:
                items[name] = get()
            except Exception as exc:
                items[name] = {'error': err_kind(exc)}
        after = fs.stat(pid)
        unreadable = sorted(k for k, v in items.items() if isinstance(v, dict) and 'error' in v)
        rec['unreadable'] = {k: items[k]['error'] for k in unreadable}
        if pid in exempt and exempt[pid]['start_ticks'] == st['start_ticks']:
            out['own_session'].append({**rec, 'cmdline': items.get('cmdline') if isinstance(items.get('cmdline'), list) else None})
            continue
        if after is None or after['start_ticks'] != st['start_ticks'] or st['state'] in ('Z', 'X'):
            out['exited_during_scan'].append({**rec, 'when': 'zombie' if st['state'] in ('Z', 'X') else 'during item reads'})
            continue
        cmd = items['cmdline'] if isinstance(items.get('cmdline'), list) else None
        rec['cmdline'] = cmd
        target = hits_of(items, target_roots)
        if uids[1] == own_uid:
            if cmd == ['(sd-pam)']:
                sd_pam.append({'rec': rec, 'items': items, 'look': companion_first_look(fs, pid, st)})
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
            continue
        if target:
            out['references'].append({**rec, 'role': 'other_user', 'hits': target})
        if uids[0] == own_uid:
            out['real_uid_own_but_privileged'].append(rec)
        if unreadable:
            out['blind_spots_other_users'].append({'pid': pid, 'comm': st['comm'], 'uids': uids, 'unreadable': rec['unreadable']})
        else:
            out['unrelated_other_users_count'] += 1
    for c in sd_pam:  # v0.83.2: the exception covers only unreadable items; what is readable is still checked
        rec = c['rec']
        res = user_manager_companion(fs, rec, c['look'], own_uid)
        target, project = hits_of(c['items'], target_roots), hits_of(c['items'], [project_root])
        exempt = res['ok'] and len(sd_pam) == 1 and not target and not project
        out['user_manager_companion'].append({**rec, 'exempt': exempt, 'only_one': len(sd_pam) == 1, **res,
                                              'readable_target_hits': target, 'readable_project_hits': project})
        if target:
            out['references'].append({**rec, 'role': 'sd_pam', 'hits': target})
        if project:
            out['project_processes'].append({**rec, 'hits': project, 'watch_names': []})
        if not exempt and rec['unreadable']:
            out['unreadable_same_account'].append({**rec, 'sd_pam_failed': res['failed'], 'only_one': len(sd_pam) == 1})
    out['stop_reasons'] = [k for k in ('project_processes', 'references', 'unreadable_same_account') if out[k]]
    if len(sd_pam) > 1:
        out['stop_reasons'].append('more_than_one_sd_pam')
    if not any(c['pid'] == me for c in out['own_session']):
        out['stop_reasons'].append('own_script_not_identified')
    out['ok'] = not out['stop_reasons']
    return out


def scan(label):
    res = scan_processes(ProcFS(), os.getpid(), os.geteuid(), PAYLOAD['project_root'], PAYLOAD['target_roots'],
                         PAYLOAD['ledger_daemon_argv'], PAYLOAD['watch_names'])
    emit('process_scan', label=label, **res)
    return res


# ---------- new: observation for v4.1 ----------
def provenance_split(cfg):
    """D-q: (server bindings, provenance items, problems).  Only a record at a PROVENANCE position that equals its
    registered value exactly (both keys, both values, no other key) is a provenance item; it is removed from a shallow
    copy of the config at that one position and bindings() -- unchanged -- runs on the rest, so a path / SHA pair at any
    other position, the same one included, stays a server binding.  A record that differs is not removed."""
    rest, items, problems = dict(cfg), [], []
    for (block, key), want in sorted(PROVENANCE.items()):
        node = cfg.get(block)
        rec = node.get(key) if isinstance(node, dict) else None
        if rec != want:
            problems.append('%s.%s is %r, not exactly %r' % (block, key, rec, want))
            continue
        rest[block] = {k: v for k, v in node.items() if k != key}
        items.append({'at': '%s.%s' % (block, key), **rec})
    return bindings(rest), items, problems


def control_state_problems(found, expected, record_only=None):
    """Every expected entry present with the same kind and, where recorded, size / mode / mtime_ns / sha256; nothing
    else present, except below the one record_only prefix (no local baseline there: recorded, not judged)."""
    problems = []
    for rel, want in sorted(expected.items()):
        got = found.get(rel)
        if got is None:
            problems.append('missing: ' + rel)
            continue
        bad = [k for k in ('kind', 'size', 'mode', 'mtime_ns', 'sha256') if k in want and got.get(k) != want[k]]
        if bad:
            problems.append('changed %s: %s' % (rel, bad))
    problems += ['extra: ' + rel for rel in sorted(set(found) - set(expected)) if not (record_only and rel.startswith(record_only))]
    return problems


def expected_control(with_new):
    """The state before deploy; with_new: plus the three new files, read-only, with their sizes and SHAs."""
    exp = dict(PAYLOAD['control_expected'])
    if with_new:
        for f in PAYLOAD['new_files']:
            exp[f['name']] = {'kind': 'f', 'mode': '0o100444', 'size': f['size'], 'sha256': f['sha256']}
    return exp


def top_names(found):
    return sorted({rel.split('/')[0] for rel in found})


def control_top_problems(found, with_new):
    want = sorted(list(PAYLOAD['control_top_names']) + ([f['name'] for f in PAYLOAD['new_files']] if with_new else []))
    got = top_names(found)
    return ['missing top-level name: ' + n for n in want if n not in got] + ['extra top-level name: ' + n for n in got if n not in want]


# ---------- new: memory background (never a criterion; a failed read is recorded, nothing is signalled) ----------
def filter_oomctl(text, uid):
    """The global header and the Path branches of this account's user@<uid>.service only."""
    service = 'user@%d.service' % uid
    kept, other, keep = [], 0, True
    for line in text.splitlines():
        s = line.strip()
        if s.startswith('Path:'):
            keep = s.endswith(service) or (service + '/') in s
            other += 0 if keep else 1
        elif line and not line.startswith('\t'):
            keep = True
        if keep:
            kept.append(line)
    return {'kept_lines': kept, 'other_branches_not_kept': other}


def psi(text):
    """/proc/pressure or memory.pressure text -> averages (snapshot) and total= (cumulative)."""
    snap, total = {}, {}
    for line in text.splitlines():
        parts = line.split()
        if parts:
            kv = dict(p.split('=', 1) for p in parts[1:] if '=' in p)
            total[parts[0]] = kv.pop('total', None)
            snap[parts[0]] = kv
    return snap, total


def memory_snapshot(label, uid=None):
    """Background reading with the server time.  Returns the row; no exception leaves this function."""
    out = {'label': label, 'note': 'background only, not a criterion'}
    uid = os.getuid() if uid is None else uid

    def guarded(name, fn):
        try:
            fn()
        except Exception as exc:
            out.setdefault('read_errors', {})[name] = repr(exc)

    def date():
        out['server_time'] = run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip()

    def oom():
        res = run(['oomctl', 'dump'])
        out['oomctl'] = {'returncode': res.get('returncode'), 'error': res.get('error'), 'stderr': (res.get('stderr') or '')[-500:],
                         'note': 'Pressure averages are a snapshot; Total and Pgscan are cumulative',
                         **filter_oomctl(res.get('stdout') or '', uid)}

    def user_psi():
        snap, total = psi(open('/sys/fs/cgroup/user.slice/user-%d.slice/user@%d.service/memory.pressure' % (uid, uid)).read())
        out['user_service_pressure'] = {'snapshot': snap, 'cumulative_total_us': total}

    def host_psi():
        snap, total = psi(open('/proc/pressure/memory').read())
        out['host_pressure'] = {'snapshot': snap, 'cumulative_total_us': total}

    def meminfo():
        rows = dict(l.split(':', 1) for l in open('/proc/meminfo').read().splitlines() if ':' in l)
        out['meminfo_snapshot'] = {k: rows[k].strip() if k in rows else None for k in ('MemAvailable', 'SwapTotal', 'SwapFree')}
    for name, fn in (('date', date), ('oomctl', oom), ('user_service_pressure', user_psi), ('host_pressure', host_psi), ('meminfo', meminfo)):
        guarded(name, fn)
    return out


def read_timezone():
    try:
        return open('/etc/timezone').read().strip()
    except OSError as exc:
        return {'error': repr(exc)}


def observe():
    obs = {'mode': PAYLOAD['mode']}
    obs['nvidia_smi'] = run(['nvidia-smi'])
    emit('nvidia_smi', **obs['nvidia_smi'])
    user = (run(['id', '-un']).get('stdout') or '').strip() or None
    emit('identity', user=user, uid=os.getuid(), euid=os.geteuid(), python=sys.executable, python_version=sys.version,
         host=run(['hostname']).get('stdout', '').strip(), tool_version=TOOL_VERSION)
    emit('server_clock', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip(), timezone=read_timezone())
    emit('memory_snapshot', **memory_snapshot('start'))
    obs['user'] = user
    obs['loginctl'] = loginctl(user)
    emit('loginctl_before', **obs['loginctl'])
    obs['scans'] = {'early': scan('early')}
    code, v4code, control = PAYLOAD['code_dir'], PAYLOAD['v4_code_dir'], PAYLOAD['control_dir']
    cfg_path = os.path.join(control, PAYLOAD['config_name'])
    raw = open(cfg_path, 'rb').read()
    obs['config'] = {'path': cfg_path, 'sha256': hashlib.sha256(raw).hexdigest(), 'size': len(raw)}
    cfg = json.loads(raw)
    obs['code_listing'] = listing(code) if os.path.isdir(code) else None
    obs['v4_code_listing'] = listing(v4code) if os.path.isdir(v4code) else None
    obs['control_listing'] = listing(control)
    sup = PAYLOAD['supplement_code_dir']
    obs['supplement_code_listing'] = listing(sup) if os.path.isdir(sup) else None
    emit('config_and_dirs', config=obs['config'], code_listing=obs['code_listing'], v4_code_listing=obs['v4_code_listing'],
         control_listing=obs['control_listing'], supplement_code_listing=obs['supplement_code_listing'])

    sys.path[:0] = [code, cfg['c_dir']]
    import serial_driver as S
    import d_parent as D
    import shared_budget
    import cross_stage_ledger as C
    obs['driver'] = {'file': S.__file__, 'version': getattr(S, 'DRIVER_VERSION', None), 'sha256': sha_file(S.__file__)}
    try:
        S.load_config(cfg_path, obs['config']['sha256'])
        obs['load_config'] = 'ok'
    except BaseException as exc:
        obs['load_config'] = '%s: %s' % (type(exc).__name__, exc)
    emit('load_config', result=obs['load_config'], driver=obs['driver'])
    seq = cfg['sequence']
    idx0 = S.ORDER.index(PAYLOAD['start'])
    obs['idx0'] = idx0
    try:
        resp = status_rpc(cfg['endpoint'])
        obs['status_ok'] = resp.get('ok') is True
        obs['status'] = resp.get('result') or {}
    except Exception as exc:
        obs['status_ok'] = False
        obs['status'] = {}
        obs['status_error'] = repr(exc)
    emit('ledger_status', ok=obs['status_ok'], status=obs['status'], error=obs.get('status_error'))

    iso = PAYLOAD['isolation_root']
    found = []
    for root, dirs, files in os.walk(iso):
        depth = root[len(iso):].count('/')
        dirs[:] = sorted(d for d in dirs if d not in ('scenarios',) and depth < 6)
        found += [os.path.join(root, n) for n in sorted(files) if n.endswith(('.sqlite3', '.sqlite'))]
    found.sort()
    obs['scans']['isolation'] = s_iso = scan('isolation')
    wanted = {db + s for db in found for s in ('', '-wal', '-shm', '-journal')}
    refs = [{'pid': r['pid'], 'path': h['path']} for k in ('references', 'project_processes') for r in s_iso[k]
            for h in r.get('hits', []) if h['path'] in wanted]
    refs += [{'pid': r['pid'], 'path': p} for r in s_iso['ledger_daemons'] for p in r['fd_targets'] if p in wanted]
    obs['isolation_files'] = {'count': len(found), 'proc_refs': refs, 'scan_ok': s_iso['ok']}
    held = {r['path'] for r in refs}
    obs['isolation'] = []
    for db in found:
        if not s_iso['ok'] or held & {db + s for s in ('', '-wal', '-shm', '-journal')}:
            obs['isolation'].append({'path': db, 'open': 'NOT_OPENED_ACTIVE_REFERENCE_OR_SCAN_NOT_CLEAN'})
        else:
            obs['isolation'].append(isolation_ledger(db))
    emit('isolation_ledgers', root=iso, files=obs['isolation_files'], ledgers=obs['isolation'])

    v = os.statvfs(cfg['project_root'])  # the driver's free_bytes()
    obs['free'] = v.f_bavail * v.f_frsize
    emit('free_bytes', path=cfg['project_root'], f_bavail_x_f_frsize=obs['free'], f_bfree_x_f_frsize=v.f_bfree * v.f_frsize)
    obs['products'] = {e['batch_id']: {'output_root': e['output_root'], 'exists': os.path.lexists(e['output_root'])}
                       for e in seq if e['batch_id'] in PLAN}
    obs['plan_receipts'] = {b: [{'path': str(p), 'status': r.get('status')} for p, r in S.batch_receipts(__import__('pathlib').Path(control), b)]
                            for b in PLAN}
    emit('product_dirs', products=obs['products'], plan_receipts=obs['plan_receipts'])

    t0 = time.time()
    server, items, problems = provenance_split(cfg)
    obs['bound'] = [{**sha_stat(p), 'expected_sha256': s} if p.startswith('/') else
                    {'path': p, 'non_absolute': True, 'looked_up': False, 'expected_sha256': s} for p, s in server.items()]
    obs['provenance'] = {'items': items, 'problems': problems, 'looked_up_on_server': False}
    obs['interpreter'] = {'path': cfg['python'], 'exists': os.path.lexists(cfg['python']), 'is_file': os.path.isfile(cfg['python']),
                          'executable': os.access(cfg['python'], os.X_OK), 'realpath': os.path.realpath(cfg['python'])}
    emit('bound_files', files=obs['bound'], interpreter=obs['interpreter'], seconds=round(time.time() - t0, 1))
    emit('provenance_item', **obs['provenance'])
    obs['unitraj'] = {rel: sha_stat(cfg['unitraj_root'] + '/' + rel) for rel in sorted(set(PAYLOAD['unitraj_bound']) | set(PAYLOAD['unitraj_register_only']))}
    emit('unitraj_root', root=cfg['unitraj_root'], files=obs['unitraj'], bound=PAYLOAD['unitraj_bound'],
         register_only_local_upstream_lf=PAYLOAD['unitraj_register_only'])

    dev = PAYLOAD['dev']
    rx = sha_stat(dev['failure_receipt'])
    try:
        close = next(s for s in json.load(open(dev['failure_receipt'], encoding='utf-8'))['steps'] if s['step'] == 'close_held')['result']
        rx['recorded_residual'] = close.get('residual')
    except Exception as exc:
        rx['recorded_residual'] = None
        rx['recorded_error'] = repr(exc)
    try:
        measured = C._tree_state(__import__('pathlib').Path(dev['output_root']))  # stat walk only; no file opened
    except Exception as exc:
        measured = {'error': repr(exc)}
    acc = os.path.join(control, 'acceptance', 'ACCEPTANCE_%s.json' % dev['token'])
    obs['dev'] = {'failure_receipt': rx, 'measured_residual': measured, 'acceptance_record_path': acc,
                  'acceptance_record_present': os.path.lexists(acc)}
    emit('dev_v1', recorded_tree_state_sha256=(rx.get('recorded_residual') or {}).get('tree_state_sha256'),
         measured_tree_state_sha256=measured.get('tree_state_sha256'), **obs['dev'])

    # the C-2R additions: the three new files, the progress baseline, the old 0003 (checked, never entered)
    obs['new_files'] = {f['name']: {**sha_stat(os.path.join(control, f['name'])), 'mode': (obs['control_listing'].get(f['name']) or {}).get('mode')}
                        for f in PAYLOAD['new_files']}
    prog = sha_stat(os.path.join(control, 'progress.jsonl'))
    try:
        prog['lines'] = open(os.path.join(control, 'progress.jsonl'), 'rb').read().count(b'\n')
    except OSError as exc:
        prog['lines'] = None
        prog['read_error'] = repr(exc)
    obs['progress'] = prog
    old = PAYLOAD['old_0003']
    orx = sha_stat(old['receipt_path'])
    try:
        oclose = next(s for s in json.load(open(old['receipt_path'], encoding='utf-8'))['steps'] if s['step'] == 'close_held')['result']
        orx['recorded_residual'] = oclose.get('residual')
    except Exception as exc:
        orx['recorded_residual'] = None
        orx['recorded_error'] = repr(exc)
    try:
        omeasured = C._tree_state(__import__('pathlib').Path(old['output_root']))  # stat walk only; no file opened
    except Exception as exc:
        omeasured = {'error': repr(exc)}
    try:
        onames = sorted([e.name, e.stat(follow_symlinks=False).st_size] for e in os.scandir(old['output_root']))
    except OSError as exc:
        onames = {'error': repr(exc)}
    obs['old_0003'] = {'receipt': orx, 'measured_residual': omeasured, 'names_and_sizes': onames}
    emit('old_0003', **obs['old_0003'])
    emit('new_files', files=obs['new_files'], progress=obs['progress'])

    t0 = time.time()
    evidence = {}
    try:
        obs['start_problems'] = S.start_problems(cfg, seq, idx0, __import__('pathlib').Path(control), obs['status'], D, C,
                                                 evidence=evidence)
    except BaseException as exc:
        obs['start_problems'] = ['start_problems raised %s: %s' % (type(exc).__name__, exc)]
    obs['start_evidence'] = evidence
    emit('start_problems', problems=obs['start_problems'], evidence=evidence, seconds=round(time.time() - t0, 1))
    obs['commit_tokens'] = {}
    for e in seq:
        if e['batch_id'] in PLAN:
            try:
                obs['commit_tokens'][e['batch_id']] = S.commit_tokens(e, obs['status'])
            except BaseException as exc:
                obs['commit_tokens'][e['batch_id']] = {'ok': False, 'error': '%s: %s' % (type(exc).__name__, exc)}
    emit('commit_tokens', per_batch={b: {k: v for k, v in t.items() if k != 'states'} for b, t in obs['commit_tokens'].items()})
    obs['scans']['final'] = scan('final')
    emit('memory_snapshot', **memory_snapshot('end'))
    return obs, cfg, S, D, shared_budget


def decide_c2r(obs, cfg, S, D, shared_budget, payload):
    """Every criterion after deployment (preflight / launch); all must hold.  The memory rows are not read here."""
    checks = {}

    def check(name, ok, **detail):
        checks[name] = {'ok': bool(ok), **detail}
    check('nvidia_smi_rc0', obs['nvidia_smi'].get('returncode') == 0)
    check('config_sha', obs['config']['sha256'] == payload['config_sha256'], got=obs['config']['sha256'])
    check('load_config', obs['load_config'] == 'ok' and obs['driver']['sha256'] == payload['code_files']['serial_driver.py'],
          result=obs['load_config'], driver=obs['driver'])
    want_code = dict(payload['code_files'], **{payload['common_utils_key']: payload['common_utils_sha256']})
    check('config_code_sha256_as_payload', cfg['code_sha256'] == want_code, differ=sorted(
        k for k in set(cfg['code_sha256']) | set(want_code) if cfg['code_sha256'].get(k) != want_code.get(k)))
    check('config_resume_start_is_batch3', cfg['resume']['start'] == payload['start'] == PLAN[0], start=cfg['resume']['start'])
    check('plan_execution_list_is_c2r', tuple(cfg.get('execution_list') or ()) == PLAN and 'dev-v1' not in (cfg.get('execution_list') or ()),
          execution_list=cfg.get('execution_list'))
    check('launch_args_fixed_0003_0001', (payload['start'], payload['through']) == (FIXED_START, FIXED_THROUGH),
          start=payload['start'], through=payload['through'])
    b3 = next(e for e in cfg['sequence'] if e['batch_id'] == PLAN[0])
    check('batch3_new_identity_in_config', b3['task_id'] == payload['new_0003']['task_id'] and b3['output_root'] == payload['new_0003']['output_root']
          and b3['output_root'] != payload['old_0003']['output_root'] and b3['task_id'] != payload['old_0003']['task_id'],
          task_id=b3['task_id'], output_root=b3['output_root'])
    entry = cfg['resume']['stopped_pending_ruling'][0]
    check('dev_exception_rebound_as_registered', entry['ruling_record'] == payload['rebind']['ruling_record'] and entry['ruling_sources'] == payload['rebind']['ruling_sources'],
          ruling_record=entry['ruling_record'], ruling_sources=entry['ruling_sources'])
    badn = [n for n, f in obs['new_files'].items() if not (f.get('is_file') and f.get('stable') is True and f.get('mode') == '0o100444'
                                                           and f.get('sha256') == next(x['sha256'] for x in payload['new_files'] if x['name'] == n)
                                                           and f.get('size') == next(x['size'] for x in payload['new_files'] if x['name'] == n))]
    check('three_new_files_present_readonly', not badn and len(obs['new_files']) == 3, bad=badn, files=obs['new_files'])
    want = {**payload['code_files'], **payload['ruling_files']}
    cl = obs['code_listing'] or {}
    files = {k: v for k, v in cl.items() if v['kind'] != 'd'}
    dirs = {k: v for k, v in cl.items() if v['kind'] == 'd'}
    bad = [k for k, s in want.items() if (files.get(k) or {}).get('sha256') != s or (files.get(k) or {}).get('mode') != '0o100444'
           or (files.get(k) or {}).get('kind') != 'f']
    check('code_dir_v4_1_exact', obs['code_listing'] is not None and set(files) == set(want) and set(dirs) == {'ruling'}
          and dirs['ruling']['mode'] == '0o40755' and not bad and not any('__pycache__' in k for k in cl),
          extra=sorted(set(cl) - set(want) - {'ruling'}), missing=sorted(set(want) - set(files)), bad=bad)
    want4 = {**payload['v4_code_files'], **{'inputs/' + n: s for n, s in payload['v4_inputs'].items()}}
    cl4 = obs['v4_code_listing'] or {}
    f4 = {k: v for k, v in cl4.items() if v['kind'] != 'd'}
    bad4 = [k for k, s in want4.items() if (f4.get(k) or {}).get('sha256') != s or (f4.get(k) or {}).get('mode') != '0o100444']
    check('v4_code_dir_exact', set(f4) == set(want4) and {k for k, v in cl4.items() if v['kind'] == 'd'} == {'inputs'} and not bad4,
          extra=sorted(set(f4) - set(want4)), missing=sorted(set(want4) - set(f4)), bad=bad4)
    ut = obs['unitraj']
    badu = [r for r, s in payload['unitraj_bound'].items() if not (ut[r].get('is_file') and ut[r].get('stable') is True and ut[r].get('sha256') == s)]
    check('unitraj_root_bound_three', not badu, bad=badu, got={r: ut[r].get('sha256') for r in payload['unitraj_bound']})
    cp = control_state_problems(obs['control_listing'], expected_control(True), payload['control_record_only'])
    check('control_dir_expected_state', not cp, problems=cp[:50], problem_count=len(cp))
    tp = control_top_problems(obs['control_listing'], True)
    check('control_dir_top_names_24_plus_3', not tp, problems=tp, names=top_names(obs['control_listing']))
    check('control_record_only_entries_listed', True, note='no local baseline: recorded, not judged',
          entries={k: v for k, v in obs['control_listing'].items() if k.startswith(payload['control_record_only'])})
    prog = obs['progress']
    check('progress_baseline_15_lines', prog.get('sha256') == payload['progress']['sha256'] and prog.get('size') == payload['progress']['size']
          and prog.get('lines') == payload['progress']['lines'], got=prog)
    rec = 'acceptance/ACCEPTANCE_%s.json' % payload['accepted_token']
    check('acceptance_record_sha', (obs['control_listing'].get(rec) or {}).get('sha256') == payload['acceptance_sha256'])
    sup_refs = [r for s in obs['scans'].values() for r in s['references'] + s['project_processes']
                if any(under(h['path'], payload['supplement_code_dir']) or arg_hits(h['path'], payload['supplement_code_dir']) for h in r.get('hits', []))]
    check('supplement_code_dir_known_unreferenced', obs['supplement_code_listing'] is not None and not sup_refs,
          files={k: v.get('sha256') for k, v in (obs['supplement_code_listing'] or {}).items()}, references=sup_refs)
    st = obs['status']
    check('ledger_status_rpc', obs['status_ok'] and bool(st), error=obs.get('status_error'))
    res = {r['token']: r for r in st.get('reservations', [])}
    nonterm = [r for r in st.get('reservations', []) if r['state'] not in ('COMMITTED', 'CLOSED_RESIDUAL')]
    check('non_terminal_only_old_held', [r['token'] for r in nonterm] == [payload['old_held']], non_terminal=nonterm)
    dev = payload['dev']
    row = res.get(dev['token']) or {}
    check('dev_v1_closed_residual_as_billed', row.get('state') == 'CLOSED_RESIDUAL' and row.get('actual_written_bytes') == dev['committed_residual_bytes']
          and row.get('output_root') == dev['output_root'] and row.get('task_id') == dev['task_id'], row=row)
    check('batch8_closed_residual', (res.get(payload['accepted_token']) or {}).get('state') == 'CLOSED_RESIDUAL', row=res.get(payload['accepted_token']))
    badc = [b for b, (tok, n) in payload['committed_billed'].items()
            if (res.get(tok) or {}).get('state') != 'COMMITTED' or (res.get(tok) or {}).get('actual_written_bytes') != n]
    check('batches_6_7_9_20_2_committed_as_billed', not badc and len(payload['committed_billed']) == 15, bad=badc)
    old = payload['old_0003']
    orow = res.get(old['token']) or {}
    check('old_0003_closed_residual_as_billed', orow.get('state') == 'CLOSED_RESIDUAL' and orow.get('actual_written_bytes') == old['committed_residual_bytes']
          and orow.get('output_root') == old['output_root'] and orow.get('task_id') == old['task_id'], row=orow)
    stage = (st.get('stages') or {}).get('autobot_h5') or {}
    check('autobot_h5_committed_equals_baseline', stage.get('committed_bytes') == payload['autobot_committed_baseline'], got=stage.get('committed_bytes'),
          baseline=payload['autobot_committed_baseline'], basis='poll_004 after close_held of the old 0003: its residual stays in the billed amount')
    oobs = obs['old_0003']
    check('old_0003_receipt_sha', oobs['receipt'].get('is_file') and oobs['receipt'].get('stable') is True and oobs['receipt'].get('sha256') == old['receipt_sha256'],
          got=oobs['receipt'].get('sha256'))
    check('old_0003_residual_names_sizes', oobs['names_and_sizes'] == old['names_and_sizes'], got=oobs['names_and_sizes'])
    ometa = oobs['measured_residual']
    check('old_0003_residual_tree_state_measured', ometa.get('tree_state_sha256') == old['expected_tree_state_sha256'],
          measured=ometa, recorded_in_receipt=(oobs['receipt'].get('recorded_residual') or {}).get('tree_state_sha256'),
          bound=old['expected_tree_state_sha256'], basis='stat walk only; isolation and billing check, not a content check')
    old_refs = [r for s in obs['scans'].values() for r in s['references'] + s['project_processes']
                if any(under(h['path'], old['output_root']) or arg_hits(h['path'], old['output_root']) for h in r.get('hits', []))]
    check('old_0003_residual_no_process_reference', not old_refs and all(s['ok'] for s in obs['scans'].values()), references=old_refs)
    check('batch2_receipt_sha', (obs['control_listing'].get(payload['b0002_receipt_rel']) or {}).get('sha256') == payload['b0002_receipt_sha256'],
          got=(obs['control_listing'].get(payload['b0002_receipt_rel']) or {}).get('sha256'))
    rx = obs['dev']['failure_receipt']
    check('dev_failure_receipt_sha', rx.get('is_file') and rx.get('stable') is True and rx.get('sha256') == dev['failure_receipt_sha256'],
          got=rx.get('sha256'))
    measured = obs['dev']['measured_residual']
    recorded = (rx.get('recorded_residual') or {}).get('tree_state_sha256')
    check('dev_residual_tree_state_measured', measured.get('tree_state_sha256') == dev['expected_tree_state_sha256'],
          measured_tree_state_sha256=measured.get('tree_state_sha256'), recorded_in_failure_receipt=recorded,
          bound=dev['expected_tree_state_sha256'], basis='stat walk only (cross_stage_ledger._tree_state); not a content check')
    dev_refs = [r for s in obs['scans'].values() for r in s['references'] + s['project_processes']
                if any(under(h['path'], dev['output_root']) or arg_hits(h['path'], dev['output_root']) for h in r.get('hits', []))]
    check('dev_residual_no_process_reference', not dev_refs and all(s['ok'] for s in obs['scans'].values()), references=dev_refs)
    check('dev_no_acceptance_record', obs['dev']['acceptance_record_present'] is False, path=obs['dev']['acceptance_record_path'])
    check('resume_start_problems_empty', obs['start_problems'] == [], problems=obs['start_problems'])
    ev_dev = (obs.get('start_evidence') or {}).get('dev-v1') or {}
    want_srcs = [b['sha256'] for b in payload['rebind']['ruling_sources']]
    check('driver_read_record_and_three_sources', (ev_dev.get('ruling_record') or {}).get('sha256_read') == payload['rebind']['ruling_record']['sha256']
          and [(ev_dev.get('ruling_source_%d' % i) or {}).get('sha256_read') for i in range(len(want_srcs))] == want_srcs and len(want_srcs) == 3,
          ruling_id=ev_dev.get('ruling_id'), note='the driver read them in full and compared SHA and must_contain; must_contain shows text presence only')
    check('commit_tokens_all_ok', len(obs['commit_tokens']) == 4 and all(t.get('ok') is True for t in obs['commit_tokens'].values()),
          not_ok=[b for b, t in obs['commit_tokens'].items() if t.get('ok') is not True])
    check('product_dirs_absent', len(obs['products']) == 4 and not any(p['exists'] for p in obs['products'].values()),
          existing=[b for b, p in obs['products'].items() if p['exists']])
    check('no_committed_receipt_for_plan', len(obs['plan_receipts']) == 4 and not any(r['status'] == 'COMMITTED' for v in obs['plan_receipts'].values() for r in v),
          receipts=obs['plan_receipts'])
    b1 = next(e for e in cfg['sequence'] if e['batch_id'] == 'train-s02-batch-0001')
    check('batch1_full_root_differs_from_old_held_root', b1['output_root'] != payload['old_held_output_root'],
          full=b1['output_root'], old_held=payload['old_held_output_root'])
    check('processes_no_other_job_reference_or_unreadable', all(s['ok'] for s in obs['scans'].values()),
          per_scan={k: {'stop_reasons': s['stop_reasons'], 'confirmation': s['own_session_confirmation']} for k, s in obs['scans'].items()})
    iso = obs['isolation']
    opened = [r for r in iso if r.get('open') == 'mode=ro&immutable=1']
    fresh = sum(r.get('active_held_reserved_sum', 0) for r in opened)
    changed = [r['path'] for r in opened if r.get('stat_before') != r.get('stat_after')]
    check('isolation_no_reference_all_opened_unchanged', obs['isolation_files']['proc_refs'] == [] and obs['isolation_files']['scan_ok']
          and len(opened) == len(iso) and not any('error' in r for r in opened) and not changed,
          files=len(iso), opened=len(opened), changed=changed, errors=[r for r in opened if 'error' in r])
    configured = cfg['external_inflight_bytes']
    check('isolation_fresh_not_above_configured', fresh <= configured, fresh_active_held_reserved_total=fresh, configured=configured)
    badb = [b['path'] for b in obs['bound'] if not (b.get('is_file') and b.get('stable') is True and b.get('sha256') in b['expected_sha256'])]
    relb = [b['path'] for b in obs['bound'] if not b['path'].startswith('/')]
    prov = obs.get('provenance') or {}
    check('bound_files_present_and_equal', not badb and not relb and len(obs['bound']) == payload['bound_count']
          and len(prov.get('items') or ()) == len(PROVENANCE) and not prov.get('problems'), count=len(obs['bound']), bad=badb, non_absolute=relb,
          provenance=prov)
    it = obs['interpreter']
    check('interpreter_present', it['is_file'] and it['executable'], **it)
    check('user_manager_running', obs['loginctl'].get('user_manager') == 'running', user_manager=obs['loginctl'].get('user_manager'))
    gates = None
    if st:
        external = max(configured, fresh)
        gates = four_gates(st, obs['free'], external, cfg['sequence'], obs['idx0'], S, D, shared_budget)
        gates['external_basis'] = {'configured': configured, 'fresh_immutable': fresh, 'used': external, 'rule': 'max (contract §8.4)'}
        gates['future_items_ids'] = [i['batch_id'] for i in gates['future_items']]
    check('four_gates_A_driver', bool(gates) and gates['A_driver']['passed'] is True)
    check('four_gates_B_including_next', bool(gates) and gates['B_including_next']['passed'] is True)
    check('four_gates_plan_next_and_future', bool(gates) and gates['next_batch'] == PLAN[0] and gates['future_items_ids'] == list(PLAN[1:]),
          next_batch=gates and gates['next_batch'], future=gates and gates['future_items_ids'])
    stop = [k for k, v in checks.items() if not v['ok']]
    return {'all_pass': not stop, 'stop_reasons': stop, 'checks': checks, 'four_gate_dry_run': gates}


# ---------- deploy (three files) ----------
def code_dir_problems(cl, payload):
    """The 14 code-dir files as registered (only read here); the `ruling` directory is the only directory."""
    want = {**payload['code_files'], **payload['ruling_files']}
    files = {k: v for k, v in (cl or {}).items() if v['kind'] != 'd'}
    dirs = {k for k, v in (cl or {}).items() if v['kind'] == 'd'}
    out = ['changed: ' + k for k, s in sorted(want.items()) if (files.get(k) or {}).get('sha256') != s or (files.get(k) or {}).get('mode') != '0o100444']
    out += ['extra: ' + k for k in sorted(set(files) - set(want))]
    if dirs != {'ruling'}:
        out.append('directories %s, not exactly [ruling]' % sorted(dirs))
    return out


def decide_pre_deploy(pre, payload):
    checks = {}

    def check(name, ok, **detail):
        checks[name] = {'ok': bool(ok), **detail}
    check('nvidia_smi_rc0', pre['nvidia_smi'].get('returncode') == 0)
    present = [n for n, there in pre['targets_exist'].items() if there]
    check('three_targets_absent_before_deploy', not present and len(pre['targets_exist']) == 3, present=present)
    cdp = code_dir_problems(pre['code_listing'], payload) if pre['code_listing'] is not None else ['code dir missing']
    check('code_dir_14_files_unchanged', not cdp, problems=cdp)
    cp = control_state_problems(pre['control_listing'] or {}, expected_control(False), payload['control_record_only']) if pre['control_listing'] is not None else ['control dir missing']
    check('control_dir_expected_state_before_deploy', not cp, problems=cp[:50], problem_count=len(cp))
    tp = control_top_problems(pre['control_listing'] or {}, False)
    check('control_dir_top_names_24', not tp, problems=tp)
    bad = [f['name'] for f in payload['new_files'] if f['name'] not in payload['file_items'] or payload['file_items'][f['name']]['sha256'] != f['sha256']
           or sha_bytes(base64.b64decode(payload['file_items'][f['name']]['b64'])) != f['sha256'] or len(base64.b64decode(payload['file_items'][f['name']]['b64'])) != f['size']]
    check('payload_equals_registered', not bad and [f['name'] for f in payload['new_files']] == list(payload['write_order']), bad=bad)
    check('processes_no_other_job_reference_or_unreadable', pre['scan']['ok'], stop_reasons=pre['scan']['stop_reasons'],
          confirmation=pre['scan']['own_session_confirmation'])
    stop = [k for k, v in checks.items() if not v['ok']]
    return {'all_pass': not stop, 'stop_reasons': stop, 'checks': checks}


def targets_on_disk(control):
    """What is at the three targets right now (for the partial-write report)."""
    return {f['name']: sha_stat(os.path.join(control, f['name'])) for f in PAYLOAD['new_files']}


def deploy():
    """Returns 3 (refused, the write branch not entered), 4 (write branch entered, not complete or not verified), 0."""
    code, control = PAYLOAD['code_dir'], PAYLOAD['control_dir']
    pre = {'nvidia_smi': run(['nvidia-smi'])}
    emit('nvidia_smi', **pre['nvidia_smi'])
    emit('identity', user=(run(['id', '-un']).get('stdout') or '').strip() or None, uid=os.getuid(), euid=os.geteuid(),
         python=sys.executable, host=run(['hostname']).get('stdout', '').strip(), tool_version=TOOL_VERSION)
    emit('server_clock', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip(), timezone=read_timezone())
    pre.update(targets_exist={f['name']: os.path.lexists(os.path.join(control, f['name'])) for f in PAYLOAD['new_files']},
               code_listing=listing(code) if os.path.isdir(code) else None,
               control_listing=listing(control) if os.path.isdir(control) else None)
    pre['scan'] = scan('pre_deploy')
    verdict = decide_pre_deploy(pre, PAYLOAD)
    emit('pre_deploy_verdict', **verdict)
    if not verdict['all_pass']:
        emit('done', deployed=False, launched=False, reason='pre-deploy criteria')
        return 3
    written = []
    try:
        for name in PAYLOAD['write_order']:
            written.append(put(os.path.join(control, name), PAYLOAD['file_items'][name]))
            emit('config_written', **written[-1])
    except Exception as exc:
        emit('deploy_failed', error='%s: %s' % (type(exc).__name__, exc), written=written, on_disk=targets_on_disk(control),
             note='partial write: what is on disk is listed with SHAs; nothing removed, nothing completed, nothing retried')
        emit('done', deployed=False, launched=False, reason='write failed')
        return 4
    on_disk = targets_on_disk(control)
    modes = {f['name']: oct(os.lstat(os.path.join(control, f['name'])).st_mode) for f in PAYLOAD['new_files']}
    bad = sorted(f['name'] for f in PAYLOAD['new_files'] if on_disk[f['name']].get('sha256') != f['sha256'] or modes[f['name']] != '0o100444')
    cdp = code_dir_problems(listing(code), PAYLOAD)
    ok = not bad and not cdp
    emit('deploy_verified', ok=ok, bad=bad, code_dir_problems=cdp, on_disk=on_disk, modes=modes)
    if not ok:
        emit('done', deployed=False, launched=False, reason='deployed files differ from the registered ones')
        return 4
    emit('done', deployed=True, launched=False, reason='deploy never runs the start check and never launches')
    return 0


def main(launcher=None):
    """One mode.  deploy never reaches the start check; preflight never reaches the launcher; launch reaches it only when
    every criterion holds."""
    mode = PAYLOAD.get('mode')
    if mode not in MODES:
        emit('done', launched=False, reason='unknown mode %r' % (mode,))
        return 2
    if mode == 'deploy':
        return deploy()
    obs, cfg, S, D, shared_budget = observe()
    verdict = decide_c2r(obs, cfg, S, D, shared_budget, PAYLOAD)
    emit('preflight_verdict', **verdict)
    if mode != 'launch':
        emit('done', deployed=False, launched=False, reason='%s never launches' % mode)
        return 0 if verdict['all_pass'] else 3
    if not verdict['all_pass'] or (PAYLOAD['start'], PAYLOAD['through']) != (FIXED_START, FIXED_THROUGH):
        emit('done', launched=False, reason='preflight')
        return 3
    (launcher or launch)(cfg, obs)
    emit('server_clock_end', time_ns=time.time_ns(), date=run(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']).get('stdout', '').strip())
    emit('done', launched=True)
    return 0


if __name__ == '__main__':  # `python -` runs as __main__
    sys.exit(main())
