"""CL v0.97 common remote library of the G1, G3a and G3b tools of the residual batch the payload names.  Not a script of its own: the
runner sends on stdin to the server's  python -B -I -S -  the line  PAYLOAD_B64 = '...' , this file, then one gate file.  So the stdin SHA
binds the payload, this library and the gate together, and these files hold no batch identity of their own.

Derived by copy from CL v0.96 remote_g2_preflight_fix1.py (a8766aa4...), which is kept as it was; DIFF_from_cl96_fix1.diff shows every change.
This library only reads, by the same rules as fix1: mode 'rb', every file through guard() with an exact allow-list, every component
lstat'ed, four read states, bounded reads, the same process scan, the same isolation ledger read, commands only through run_cmd.  The two
things added are the row keeper the gate judgement reads and own_session_gap(), approval note CL v0.97 item 3.  Any write is in a gate
file, and only in G1 and G3a; G3b adds none.  This library says nothing about any later time."""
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
BATCH = PAYLOAD['batch']
OUT = BATCH['output_root']
TOKEN = BATCH['token']
RECEIPT = BATCH['close_receipt']
EXPECTED_TREE = BATCH['expected_tree_state_sha256']
CONTROL = PAYLOAD['control_dir']
CONFIG = PAYLOAD['base_config']
DEPLOYED = PAYLOAD['deployed_config']
CHECKER = PAYLOAD['checker_plan']
H5 = PAYLOAD['h5']
PROVENANCE = PAYLOAD['provenance']
BOUND_INPUTS = PAYLOAD['bound_inputs']
ISO = PAYLOAD['isolation_root']
ACCEPT_ROOT = CONTROL + '/acceptance'
TOKEN_DIR = ACCEPT_ROOT + '/' + TOKEN
RECORD_PATH = ACCEPT_ROOT + '/ACCEPTANCE_%s.json' % TOKEN
STATUS_REQUEST = b'{"op": "status"}\n'
BOOT_ID_FILE = '/proc/sys/kernel/random/boot_id'
CG_ROOT = '/sys/fs/cgroup'

PRESENT, ABSENT, FAILED, NOT_CHECKED = 'present', 'confirmed_absent', 'read_failed', 'not_checked'

KIB = 1024
TEXT_CAP = 64 * KIB
BIG_CAP = 2048 * KIB
CONFIG_CAP = 8 * BIG_CAP
SHA_CAP = 64 * 1024 * KIB
RPC_CAP = 64 * 1024 * KIB
TREE_ENTRY_LIMIT = 5000
TREE_ROWS = 64
LISTING_LIMIT = 5000
RESERVATION_ROWS = 2000
REC_ROWS = 200
CMDLINE_CAP = 256 * KIB
CGROUP_CAP = 64 * KIB
FD_CAP = 65536
ISO_ENTRY_CAP = 2000000
ISO_DB_CAP = 1024
ISO_MAX_DEPTH = 6  # remote_c2r_v4_1.py L761-762: a directory at depth < 6 is descended into
ISO_SKIP_DIRS = ('scenarios',)
ISO_SUFFIXES = ('.sqlite3', '.sqlite')
ISO_SIDES = ('', '-wal', '-shm', '-journal')
H5_BLOCK = 1 << 20
H5_PROGRESS = 1 << 30

NEVER_READ = ('file_list.pkl', 'provenance.jsonl')
SCOPE_RE = re.compile(r'/h5-[^/]*\.scope(?:/|$)')
PROC_LINK_RE = re.compile(r'^(?:exe|cwd|root|fd/[0-9]+)$')
HEX32 = re.compile(r'^[0-9a-f]{32}$')
HEX64 = re.compile(r'^[0-9a-f]{64}$')

WHITELIST = (('nvidia-smi',), ('date',), ('oomctl', 'dump'), ('systemctl', 'show'), ('systemctl', '--user', 'show'))
FORBIDDEN_ARGS = ('kill', 'start', 'stop', 'restart', 'reload', 'reset-failed', 'daemon-reload', 'daemon-reexec', 'set-property', 'enable', 'disable',
                  'mask', 'unmask', 'isolate', 'edit', 'revert', 'freeze', 'thaw', 'clean', '-c', '-C', '--clear', '-f', '-w', '-r', '-s', '--set')
LIFECYCLE_PROPS = 'ControlGroup,InvocationID,ActiveEnterTimestamp,ActiveEnterTimestampMonotonic,ActiveState'  # CL v0.90 fix2 L117
CG_FILES = ('memory.events', 'memory.events.local', 'memory.swap.events')
CG_BAD = re.compile(r'[\s;&|`$<>(){}\[\]*?!~\'"\\#%^=,]')
MEMINFO_KEYS = ('MemAvailable', 'SwapTotal', 'SwapFree')

# the system systemd binary (readlink of exe), plain or unlinked since the process started (D-k: exact strings only)
USER_MANAGER_EXES = ('/usr/lib/systemd/systemd', '/lib/systemd/systemd',
                     '/usr/lib/systemd/systemd (deleted)', '/lib/systemd/systemd (deleted)')
EXE_STAT_FIELDS = ('st_uid', 'st_nlink', 'st_ino', 'st_dev', 'st_size', 'st_mode')

ITEM_ERRORS = {}


ROWS = []  # kept only while KEEP['rows']: the gate judgement reads them; G3b turns it off, its rows carry file contents
KEEP = {'rows': True}


def emit(section, row=None, **kw):
    out = {'section': section, 't_ns': time.time_ns()}
    if row:
        out.update(row)
    out.update(kw)
    if KEEP['rows']:
        ROWS.append(out)
    sys.stdout.write(json.dumps(out, sort_keys=True, ensure_ascii=True, default=repr) + '\n')
    sys.stdout.flush()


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


# ---------------------------------------------------------------- the allow-list

def identity_problems():
    """The payload must describe one batch, consistently; the runner generated it from the candidate and bound its SHA."""
    out = []
    cand = PAYLOAD['candidate']['acceptance_1']
    if cand != {'batch_id': BATCH['batch_id'], 'close_receipt': RECEIPT, 'expected_tree_state_sha256': EXPECTED_TREE,
                'output_root': OUT, 'token': TOKEN}:
        out.append('batch fields differ from the adopted acceptance[1]')
    if not HEX32.match(TOKEN) or not HEX64.match(EXPECTED_TREE) or not HEX64.match(RECEIPT['sha256']):
        out.append('token or SHA not in the accepted format')
    if OUT != PAYLOAD['project_root'] + '/data/h5/' + BATCH['batch_id'] + '-autobot-full':
        out.append('product root does not belong to the batch')
    if os.path.split(os.path.split(RECEIPT['path'])[0])[0] != CONTROL + '/' + BATCH['batch_id'] or not RECEIPT['path'].endswith('/BATCH_RECEIPT.json'):
        out.append('close receipt does not belong to the batch')
    return out


EXTRA_READ = set()  # G3b only: exact paths added after their directory name passed its check


def named_files():
    """{absolute path: bound SHA} of the code files of the code dir, unitraj_root and c_dir."""
    return {f['path']: f['sha256'] for f in PAYLOAD['code_files']}


def exact_files():
    return {CONFIG['path'], DEPLOYED['path'], RECEIPT['path'], OUT + '/' + CHECKER['name'], *named_files(), *(f['path'] for f in BOUND_INPUTS), *EXTRA_READ}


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


def guard(path):
    """The only way to a file: the name is judged as text against the list, then the path is verified component by component.
    Returns the path of a regular file or raises."""
    problems = identity_problems()
    if problems:
        raise Refused('identity: %s' % problems)
    if not isinstance(path, str) or not path.startswith('/') or os.path.normpath(path) != path:
        raise Refused('not a normal absolute path: %r' % (path,))
    name = os.path.split(path)[1]
    if name in NEVER_READ or path == OUT + '/' + H5['name']:
        raise Refused('never read here: %s' % path)
    if path not in exact_files():
        raise Refused('not on the read list: %s' % path)
    s = check_components(path)
    if not stat.S_ISREG(s.st_mode):
        raise Refused('not a regular file: %s' % path)
    return path


def same_file(expect, st):
    if (expect.st_dev, expect.st_ino) != (st.st_dev, st.st_ino):
        raise Refused('the file changed between its check and its open')


# ---------------------------------------------------------------- bounded reads (mode 'rb' only)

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


def text_of(path, cap=TEXT_CAP):
    data, meta = read_capped(path, cap)
    meta['text'] = data.decode('utf-8', 'replace')
    return meta


def safe_capped(path, cap=TEXT_CAP):
    guard(path)
    data, meta = read_capped(path, cap, os.lstat(path))
    meta['state'] = PRESENT
    meta['sha256_whole_file'] = meta['sha256_retrieved'] if meta['complete'] else None
    return data, meta


def safe_sha(path, cap=SHA_CAP):
    """Whole-file SHA-256 of one guarded file, or no SHA.  The read stops at the size seen before the open, itself <= cap;
    unbuffered, so bytes_read is what was really read.  A file that grew, shrank or was rewritten during the read, or whose
    read failed, gets sha256 None; bytes_read is always reported."""
    guard(path)
    s = os.lstat(path)
    out = {'path': path, 'exists': True, 'state': PRESENT, 'size': s.st_size, 'mtime_ns': s.st_mtime_ns, 'mode': oct(s.st_mode),
           'sha_cap_bytes': cap, 'cap_hit': False}
    if s.st_size > cap:
        out.update(sha256=None, complete=False, cap_hit=True, bytes_read=0, sha_state=NOT_CHECKED, incomplete_reason='over_cap')
        return out
    h, got = hashlib.sha256(), 0
    try:
        with open(path, 'rb', buffering=0) as fh:
            same_file(s, os.fstat(fh.fileno()))
            while got < s.st_size:
                block = fh.read(min(1 << 20, s.st_size - got))
                if not block:
                    break
                got += len(block)
                h.update(block)
            after = os.fstat(fh.fileno())
    except OSError as exc:
        out.update(err(exc), sha256=None, complete=False, bytes_read=got, sha_state=FAILED, incomplete_reason='read_failed')
        return out
    if after.st_size != s.st_size or after.st_mtime_ns != s.st_mtime_ns or got != s.st_size:
        out.update(state=FAILED, sha256=None, complete=False, bytes_read=got, size_after_read=after.st_size, sha_state=FAILED,
                   incomplete_reason='changed_during_read')
        return out
    out.update(sha256=h.hexdigest(), complete=True, bytes_read=got, sha_state='complete', incomplete_reason=None)
    return out



def stat_identity(s):
    return {'dev': s.st_dev, 'ino': s.st_ino, 'size': s.st_size, 'mtime_ns': s.st_mtime_ns, 'ctime_ns': s.st_ctime_ns}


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


# ---------------------------------------------------------------- tree_state (cross_stage_ledger.py L84-110, read-only)

def canonical_json(value):  # cross_stage_ledger.py L60
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def tree_state(root_text, limit=TREE_ENTRY_LIMIT):
    """The source body, except: a symlink or the entry limit raises / returns without a SHA instead of hashing what is left, and a
    directory pathlib's walk could not list (it skips those silently) also means no SHA."""
    import pathlib
    problems = identity_problems()
    if problems:
        raise Refused('identity: %s' % problems)
    if root_text != OUT:
        raise Refused('not the bound product root: %s' % root_text)
    if not stat.S_ISDIR(check_components(root_text).st_mode):
        raise Refused('not a directory: %s' % root_text)
    root = pathlib.Path(root_text)
    rows = []
    logical = allocated = files = 0
    walker = root.rglob("*")
    path = root
    try:
        while path is not None:
            if len(rows) >= limit:
                return {'state': NOT_CHECKED, 'complete': False, 'cap_hit': True, 'tree': None, 'tree_state_sha256': None, 'entry_limit': limit,
                        'entries_examined': len(rows), 'reason': 'entry limit reached; no SHA from a truncated set', 'rows': rows[:TREE_ROWS]}
            if path.is_symlink():
                raise Refused('symlink in residual tree: %s' % path)
            st = path.stat()
            blocks = getattr(st, "st_blocks", None)
            alloc = int(blocks * 512 if blocks is not None else (st.st_size if path.is_file() else 0))
            relative = "." if path == root else path.relative_to(root).as_posix()
            kind = "f" if path.is_file() else "d" if path.is_dir() else "o"
            rows.append((relative, kind, int(st.st_size), alloc, int(st.st_mtime_ns)))
            allocated += alloc
            if path.is_file():
                files += 1
                logical += int(st.st_size)
            path = next(walker, None)
    except FileNotFoundError as exc:  # the root was there a moment ago: an entry vanished during the walk
        return {'state': FAILED, 'complete': False, 'cap_hit': False, 'tree': None, 'tree_state_sha256': None, 'error': repr(exc),
                'reason': 'an entry vanished during the walk; no SHA from a partial set', 'rows': rows[:TREE_ROWS]}
    unlisted = []
    for row in rows:
        if row[1] == 'd':
            try:
                with os.scandir(root_text if row[0] == '.' else root_text + '/' + row[0]):
                    pass
            except OSError as exc:
                unlisted.append({'rel': row[0], 'error': repr(exc)})
    if unlisted:
        return {'state': FAILED, 'complete': False, 'cap_hit': False, 'tree': None, 'tree_state_sha256': None, 'unlisted_dirs': unlisted[:REC_ROWS],
                'reason': 'a directory could not be listed; no SHA from a partial set', 'rows': rows[:TREE_ROWS]}
    encoded = canonical_json(rows).encode("utf-8")
    tree = {"actual_allocated_bytes": allocated, "logical_file_bytes": logical, "file_count": files, "entry_count": len(rows),
            "tree_state_sha256": hashlib.sha256(encoded).hexdigest()}
    return {'state': PRESENT, 'complete': True, 'cap_hit': False, 'tree': tree, 'tree_state_sha256': tree['tree_state_sha256'],
            'expected_tree_state_sha256': EXPECTED_TREE, 'equal_to_expected': tree['tree_state_sha256'] == EXPECTED_TREE,
            'rows': rows[:TREE_ROWS], 'rows_cap_hit': len(rows) > TREE_ROWS, 'entry_limit': limit,
            'basis': 'stat walk (cross_stage_ledger._tree_state); no content read'}


# ---------------------------------------------------------------- commands (whitelist, argument lists, no shell)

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


# ---------------------------------------------------------------- process scan (remote_c2r_v4_1.py L271-572, own account only)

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


# ---------------------------------------------------------------- the isolation ledgers (remote_c2r_v4_1.py L129-148, L758-778)

def iso_walk(root):
    """The enumeration of remote_c2r_v4_1.py L760-764 (no scenarios directory, depth limit, the two suffixes, no link followed),
    with an entry limit, and with what that walk skipped silently written down: an unlistable directory, a link or a non-file
    under a ledger name.  Any of these leaves the enumeration incomplete."""
    if not stat.S_ISDIR(check_components(root).st_mode):
        raise Refused('not a directory: %s' % root)
    found, errors, refused, entries, hit, links, not_descended = [], [], [], 0, False, 0, 0
    stack = [root]
    while stack and not hit:
        base = stack.pop()
        depth = base[len(root):].count('/')
        try:
            with os.scandir(base) as it:
                for entry in it:
                    entries += 1
                    if entries > ISO_ENTRY_CAP or len(found) >= ISO_DB_CAP:
                        hit = True
                        break
                    full = base + '/' + entry.name
                    wanted = entry.name.endswith(ISO_SUFFIXES)
                    if entry.is_symlink():
                        links += 1
                        if wanted:
                            refused.append({'path': full, 'reason': 'symlink under a ledger name'})
                    elif entry.is_dir(follow_symlinks=False):
                        if entry.name in ISO_SKIP_DIRS or depth >= ISO_MAX_DEPTH:
                            not_descended += 1
                        else:
                            stack.append(full)
                    elif wanted:
                        if entry.is_file(follow_symlinks=False):
                            found.append(full)
                        else:
                            refused.append({'path': full, 'reason': 'not a regular file under a ledger name'})
        except OSError as exc:
            errors.append({'path': base, 'error': repr(exc)})
    return {'found': sorted(found), 'walk_errors': errors[:REC_ROWS], 'walk_errors_count': len(errors), 'refused': refused[:REC_ROWS], 'refused_count': len(refused),
            'entries_seen': entries, 'cap_hit': hit, 'symlinks_not_followed': links, 'dirs_not_descended': not_descended,
            'entry_cap': ISO_ENTRY_CAP, 'db_cap': ISO_DB_CAP, 'complete': not hit and not errors and not refused}


def side_stats(db):
    out = {}
    for s in ISO_SIDES:
        try:
            st = os.lstat(db + s)
            out[s] = [st.st_ino, st.st_size, st.st_mtime_ns] if not stat.S_ISLNK(st.st_mode) else {'error': 'symlink'}
        except FileNotFoundError:
            out[s] = None
        except OSError as exc:
            out[s] = {'error': repr(exc)}
    return out


def load_sqlite():
    import sqlite3
    return sqlite3


def side_view(stats):
    """The evidence about the read view, from the stat rows only.  An absent or empty -wal / -journal leaves no side data for the view
    to lack.  Non-empty leaves it unconfirmed: not a failure of the file, and not a statement that uncheckpointed commits exist."""
    pending = [s for s in ('-wal', '-journal') if isinstance(stats.get(s), list) and stats[s][1] > 0]
    return {'read_view': 'unconfirmed_side_data' if pending else 'no_side_data', 'side_files_nonempty': pending,
            'shm_without_wal': isinstance(stats.get('-shm'), list) and stats.get('-wal') is None}


def isolation_ledger(db):
    """mode=ro&immutable=1, fixed SELECTs.  SQLite takes such a file as unchanging: no locks and no change detection, so the stat rows
    before and after are the stability evidence.  active_held_reserved_sum is the full reservation of the ACTIVE / HELD rows, the reading
    the external in-flight rule takes; active_held_unwritten_sum is reported apart, never used."""
    out = {'path': db, 'stat_before': side_stats(db), 'open': 'mode=ro&immutable=1'}
    try:
        sqlite3 = load_sqlite()
        if not db.startswith(ISO + '/') or not db.endswith(ISO_SUFFIXES) or re.search(r'[?#%]', db):
            raise Refused('not an isolation ledger path this script opens: %s' % db)
        if not stat.S_ISREG(check_components(db).st_mode):
            raise Refused('not a regular file: %s' % db)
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
    out['stat_after'] = side_stats(db)
    out.update(side_view(out['stat_after']))
    return out


# ---------------------------------------------------------------- sections

def s_nvidia_smi(ctx):
    S = 'nvidia_smi'
    item(S, 'nvidia-smi', lambda: run_cmd(['nvidia-smi']))
    item(S, 'query-compute-apps', lambda: run_cmd(['nvidia-smi', '--query-compute-apps=pid,process_name,used_memory', '--format=csv']))


def s_binding(ctx):
    ctx['identity_problems'] = identity_problems()
    emit('binding', {'identity_ok': not ctx['identity_problems'], 'problems': ctx['identity_problems'], 'batch_id': BATCH['batch_id'],
                     'token': TOKEN, 'output_root_listed_by': 'payload', 'payload_sha256': PAYLOAD_SHA, 'remote_script_sha256': PAYLOAD.get('remote_script_sha256'), 'candidate': PAYLOAD['candidate'],
                     'candidate_note': 'label as given; the G0 adopted config (approval note item 1), adoption is not an acceptance'})


def s_identity_time(ctx):
    S = 'identity_time'

    def ident():
        import pwd
        uid = os.getuid()
        ctx['uid'] = uid
        return {'uid': uid, 'euid': os.geteuid(), 'user': pwd.getpwuid(uid).pw_name, 'hostname': socket.gethostname(), 'tool_version': TOOL_VERSION,
                'python': sys.version, 'pid': os.getpid(), 'python_localtime': time.strftime('%Y-%m-%dT%H:%M:%S%z %Z', time.localtime()),
                'time_ns': time.time_ns()}
    item(S, 'identity', ident)
    item(S, 'date', lambda: run_cmd(['date', '+%Y-%m-%dT%H:%M:%S%z %Z']))
    res = item(S, 'boot_id', lambda: text_of(BOOT_ID_FILE))
    ctx['boot_id'] = (res or {}).get('text', '').strip() or None


def s_history(ctx):
    S = 'history_files'

    def receipt():
        data, meta = safe_capped(RECEIPT['path'], BIG_CAP)
        meta.update(bound_sha256=RECEIPT['sha256'], equal_to_bound=meta['sha256_whole_file'] == RECEIPT['sha256'],
                    evidence_level='a SHA-bound historical receipt; its tree value is what the receipt recorded, not a current reading')
        if meta['equal_to_bound']:
            doc = json.loads(data.decode('utf-8'))
            step = next((s for s in doc.get('steps', []) if s.get('step') == 'close_held'), None)  # serial_driver.py L1045-1046, L1493
            meta['close_held'] = ctx['close'] = (step or {}).get('result') or {}
        return meta
    item(S, 'BATCH_RECEIPT.json', receipt)

    def checker():
        path = OUT + '/' + CHECKER['name']
        data, meta = safe_capped(path, TEXT_CAP)
        meta.update(bound_sha256=CHECKER['sha256'], equal_to_bound=meta['sha256_whole_file'] == CHECKER['sha256'],
                    evidence_level='from the writer historical calculation; not an independent acceptance')
        if meta['equal_to_bound']:
            target = (json.loads(data.decode('utf-8')).get('batches') or [{}])[0].get('target_artifact') or {}
            meta.update(target_artifact=target, bound_target_sha256=CHECKER['target_sha256'],
                        target_equal=target.get('sha256') == CHECKER['target_sha256'], target_path_equal=target.get('path') == OUT + '/' + H5['name'])
            ctx['checker_ok'] = meta['target_equal'] and meta['target_path_equal']
        return meta
    item(S, CHECKER['name'], checker)


def s_ledger_status(ctx):
    S = 'ledger_status'
    cfg = ctx.get('cfg')
    if cfg is None:
        emit(S, {'skipped': True, 'state': NOT_CHECKED, 'reason': 'the server config was not read as the bound config'})
        return 'skipped'
    if cfg.get('endpoint') != PAYLOAD['endpoint']:
        emit(S, {'skipped': True, 'state': NOT_CHECKED, 'reason': 'config endpoint differs from the bound endpoint', 'config_endpoint': cfg.get('endpoint')})
        return 'skipped'
    path = PAYLOAD['endpoint']['path']
    if not stat.S_ISSOCK(check_components(path).st_mode):
        raise Refused('ledger endpoint is not a socket: %s' % path)
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.settimeout(60)
    s.connect(path)
    s.sendall(STATUS_REQUEST)
    line = s.makefile('rb').readline(RPC_CAP)
    s.close()
    hit = not line.endswith(b'\n')
    resp = json.loads(line)
    result = resp.get('result') or {}
    res = result.get('reservations')
    rows = [r for r in res if r.get('token') == TOKEN] if isinstance(res, list) else []
    active = [r for r in res if r.get('state') in ('ACTIVE', 'HELD')] if isinstance(res, list) else []
    states = {}
    for r in res if isinstance(res, list) else []:
        states[r.get('state')] = states.get(r.get('state'), 0) + 1
    if hit:
        row_state = NOT_CHECKED
    elif resp.get('ok') is not True or not isinstance(res, list):
        row_state = FAILED
    else:
        row_state = PRESENT if rows else ABSENT
    emit(S, {'item': 'status', 'request': STATUS_REQUEST.decode('ascii'), 'response_bytes': len(line), 'response_sha256': sha(line), 'response_cap_bytes': RPC_CAP,
             'cap_hit': hit or len(active) > RESERVATION_ROWS, 'complete': not hit and resp.get('ok') is True and isinstance(res, list) and len(active) <= RESERVATION_ROWS,
             'head_or_tail': 'head', 'ok': resp.get('ok'), 'stages': result.get('stages'), 'inflight_unwritten_bytes': result.get('inflight_unwritten_bytes'),
             'reserve_free_bytes': result.get('reserve_free_bytes'), 'current_free_bytes': result.get('current_free_bytes'), 'schema': result.get('schema'),
             'active_held_rows': active[:RESERVATION_ROWS], 'active_held_rows_total': len(active), 'reservation_rows_total': len(res) if isinstance(res, list) else None,
             'reservation_state_counts': states, 'token': TOKEN, 'token_rows': rows, 'token_row_state': row_state,
             'note': 'all stage summaries, in-flight, every ACTIVE / HELD row and the row of this token; other rows counted, not output'})


def s_isolation(ctx):
    S = 'isolation_ledgers'
    scan = ctx.get('scan')
    walk = item(S, 'enumeration', lambda: iso_walk(ISO), root=ISO, rule='remote_c2r_v4_1.py L760-764')
    if walk is None or scan is None:
        emit(S, {'item': 'summary', 'complete': False, 'state': NOT_CHECKED, 'fresh_active_held_reserved_total': None,
                 'reason': 'enumeration failed' if walk is None else 'process scan failed', 'opened': 0, 'files': None})
        return 'incomplete'
    wanted = {db + s for db in walk['found'] for s in ISO_SIDES}
    refs = [{'pid': r['pid'], 'path': h['path']} for k in ('references', 'project_processes') for r in scan[k]
            for h in r.get('hits', []) if h['path'] in wanted]
    refs += [{'pid': r['pid'], 'path': p} for r in scan['ledger_daemons'] for p in r['fd_targets'] if p in wanted]
    held = {r['path'] for r in refs}
    total, unwritten, opened, problems, unconfirmed = 0, 0, 0, [], []
    for db in walk['found']:
        if not scan['ok'] or held & {db + s for s in ISO_SIDES}:  # remote_c2r_v4_1.py L774-775
            row = {'path': db, 'open': 'NOT_OPENED_ACTIVE_REFERENCE_OR_SCAN_NOT_CLEAN'}
            problems.append(db)
        else:
            row = isolation_ledger(db)
            opened += 1
            if 'error' in row or row['stat_before'] != row['stat_after'] or any(isinstance(v, dict) for v in row['stat_before'].values()):
                problems.append(db)
            if row['read_view'] != 'no_side_data':
                unconfirmed.append(db)
            total += row.get('active_held_reserved_sum', 0)
            unwritten += row.get('active_held_unwritten_sum', 0)
        emit(S, dict(row, item='ledger'))
    done = walk['complete'] and scan['ok'] and not refs and not problems and opened == len(walk['found'])
    try:
        versions = {'sqlite_version': load_sqlite().sqlite_version, 'python': sys.version}
    except Exception as exc:
        versions = {'sqlite_version': None, 'error': repr(exc)}
    usable = done and not unconfirmed
    emit(S, {'item': 'summary', 'complete': usable, 'read_complete': done, 'view_unconfirmed_files': unconfirmed[:REC_ROWS], 'view_unconfirmed_count': len(unconfirmed), **versions,
             'state': PRESENT if done else NOT_CHECKED, 'files': len(walk['found']), 'opened': opened,
             'proc_refs': refs[:REC_ROWS], 'problem_files': problems[:REC_ROWS], 'problem_count': len(problems), 'scan_ok': scan['ok'],
             'fresh_active_held_reserved_total': total if usable else None, 'reserved_of_opened_files_so_far': total,
             'unwritten_of_opened_files_not_used': unwritten,
             'note': 'the external rule takes the full reservation of ACTIVE / HELD; the unwritten figure is not that reading; '
                     'reserved_of_opened_files_so_far is of the views read, not a total when a view is unconfirmed'})


def s_free_bytes(ctx):
    def fn():
        root = PAYLOAD['project_root']
        if not stat.S_ISDIR(check_components(root).st_mode):
            raise Refused('not a directory: %s' % root)
        v = os.statvfs(root)  # serial_driver.py L1312-1314
        return {'path': root, 'state': PRESENT, 'f_bavail': v.f_bavail, 'f_frsize': v.f_frsize, 'free_bytes': v.f_bavail * v.f_frsize, 'f_bfree_x_f_frsize': v.f_bfree * v.f_frsize}
    item('free_bytes', 'statvfs', fn)


def path_state(path, want_kind):
    """Four-state existence of one path, no link followed, nothing created."""
    s = check_components(path)
    kind = 'dir' if stat.S_ISDIR(s.st_mode) else 'file' if stat.S_ISREG(s.st_mode) else 'other'
    return {'path': path, 'state': PRESENT, 'exists': True, 'kind': kind, 'kind_expected': want_kind, 'mode': oct(s.st_mode), 'mtime_ns': s.st_mtime_ns, 'size': s.st_size}


def s_acceptance(ctx):
    """serial_driver.py L1480, L1484-1487, L1596: control / acceptance / <token> / run-<ns>, and acceptance / ACCEPTANCE_<token>.json."""
    S = 'acceptance_dirs'
    accroot = CONTROL + '/acceptance'
    rows = (('control_root', CONTROL, 'dir', 'the control dir of the driver'),
            ('acceptance_root', accroot, 'dir', 'its existence says nothing about this batch: an earlier batch made it'),
            ('token_dir', accroot + '/' + TOKEN, 'dir', 'the directory this batch acceptance would create'),
            ('acceptance_record', accroot + '/ACCEPTANCE_%s.json' % TOKEN, 'file', 'the record this batch acceptance would write'))
    for role, path, kind, note in rows:
        def fn(path=path, kind=kind):
            try:
                return path_state(path, kind)
            except FileNotFoundError as exc:
                return dict(err(exc), path=path, exists=False)
        item(S, role, fn, note=note, role=role)


def s_code_files(ctx):
    S = 'code_files'
    for f in PAYLOAD['code_files']:
        def one(f=f):
            res = safe_sha(f['path'])
            res['equal_to_bound'] = res['sha256'] == f['sha256']
            return res
        item(S, 'named_sha', one, group=f['group'], rel=f['rel'], bound_sha256=f['sha256'])

    def dirs():
        code = PAYLOAD['code_dir']
        out = {}
        for rel, path in (('', code), ('ruling', code + '/ruling')):
            if not stat.S_ISDIR(check_components(path).st_mode):
                raise Refused('not a directory: %s' % path)
            names, hit = bounded_names(path)
            out[rel or '.'] = {'names': names, 'cap_hit': hit}
        return {'state': PRESENT, 'listing': out, 'complete': not any(v['cap_hit'] for v in out.values())}
    item(S, 'code_dir_listing', dirs)


def s_bound_inputs(ctx):
    """Plan v3 section 3.2: identities.json, the input files of the batch, the record of batch 0008.  Byte hashes only; nothing is parsed."""
    S = 'bound_inputs'
    for f in BOUND_INPUTS:
        def one(f=f):
            res = safe_sha(f['path'])
            res['equal_to_bound'] = res['sha256'] == f['sha256']
            return res
        item(S, 'named_sha', one, group=f['group'], rel=f['rel'], bound_sha256=f['sha256'])


def check_cgroup(value, uid):
    """CL v0.90 fix2 L578-583: a ControlGroup used as a path sits under this account's slice, without '..' or metacharacters."""
    prefix = '/user.slice/user-%d.slice' % uid
    return isinstance(value, str) and (value == prefix or value.startswith(prefix + '/')) and '..' not in value and not CG_BAD.search(value)


def filter_oomctl(text, uid):
    """remote_c2r_v4_1.py L636-649: the global header and the Path branches of this account's user@<uid>.service only."""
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


def props(text):
    return dict(line.split('=', 1) for line in text.splitlines() if '=' in line)


def cg_file(path):
    if not stat.S_ISREG(check_components(path).st_mode):
        raise Refused('not a regular file: %s' % path)
    data, meta = read_capped(path)
    return {'path': path, 'state': PRESENT, 'text': data.decode('utf-8', 'replace'), 'complete': meta['complete'], 'cap_hit': meta['cap_hit']}


def s_background(ctx, label):
    """Plan v3 section 3.2: registered only, never a criterion, no threshold, no journal or kernel log search.  Sources: remote_c2r_v4_1.py
    L664-697 (meminfo, pressure, oomctl dump) and CL v0.90 fix2 L694-715, L813-831 (lifecycle, cgroup counts of three levels)."""
    S = 'background_' + label
    uid = os.getuid()
    emit(S, {'item': 'scope', 'note': 'background only, not a criterion; a reading of this observation'})
    item(S, 'date', lambda: run_cmd(['date', '+%Y-%m-%dT%H:%M:%S %Z %z']))

    def meminfo():
        data, _ = read_capped('/proc/meminfo')
        rows = dict(l.split(':', 1) for l in data.decode('utf-8', 'replace').splitlines() if ':' in l)
        return {'state': PRESENT, 'meminfo_snapshot': {k: rows[k].strip() if k in rows else None for k in MEMINFO_KEYS}}
    item(S, 'meminfo', meminfo)
    item(S, 'host_pressure', lambda: text_of('/proc/pressure/memory'))
    item(S, 'user_service_pressure', lambda: cg_file('%s/user.slice/user-%d.slice/user@%d.service/memory.pressure' % (CG_ROOT, uid, uid)))

    def oom():
        res = run_cmd(['oomctl', 'dump'], cap=BIG_CAP)
        return {'returncode': res['returncode'], 'stderr': res['stderr'][-500:], 'cap_hit': res['cap_hit'], 'complete': res['complete'], **filter_oomctl(res['stdout'], uid)}
    item(S, 'oomctl', oom)
    template = {'user_slice': '/user.slice/user-%d.slice' % uid, 'user_service': '/user.slice/user-%d.slice/user@%d.service' % (uid, uid),
                'app_slice': '/user.slice/user-%d.slice/user@%d.service/app.slice' % (uid, uid)}
    argv = {'user_slice': ['systemctl', 'show', 'user-%d.slice' % uid], 'user_service': ['systemctl', 'show', 'user@%d.service' % uid], 'app_slice': ['systemctl', '--user', 'show', 'app.slice']}
    for level in ('user_slice', 'user_service', 'app_slice'):
        def life(level=level):
            res = run_cmd(argv[level] + ['-p', LIFECYCLE_PROPS])
            fields = props(res['stdout'])
            return {'returncode': res['returncode'], 'fields': fields, 'blank_fields': sorted(k for k in LIFECYCLE_PROPS.split(',') if not fields.get(k))}
        res = item(S, 'lifecycle_' + level, life)
        value = (res or {}).get('fields', {}).get('ControlGroup') or template[level]
        if not check_cgroup(value, uid):
            emit(S, {'item': 'cgroup_counts_' + level, 'state': NOT_CHECKED, 'reason': 'ControlGroup failed the inherited check', 'raw_value': value})
            continue
        for name in CG_FILES:
            item(S, 'cgroup_counts_' + level, lambda name=name, value=value: cg_file(CG_ROOT + value + '/' + name), file=name)

# ---------------------------------------------------------------- the own-session sshd gap (approval note CL v0.97 item 3)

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


# ---------------------------------------------------------------- criteria read from the rows (run_g2_preflight_fix1.py judge, kept row-based)

def find_rows(rows, section, item=None):
    return [r for r in rows if r.get('section') == section and (item is None or r.get('item') == item)]


def one(rows, section, item=None):
    found = find_rows(rows, section, item)
    return found[-1] if found else {}


class Crit:
    def __init__(self):
        self.rows = []

    def __call__(self, name, ok, **detail):
        self.rows.append({'criterion': name, 'ok': ok, **detail})

    def false(self):
        return [x['criterion'] for x in self.rows if x['ok'] is False]

    def unknown(self):
        return [x['criterion'] for x in self.rows if x['ok'] is None]


def acceptance_criteria(rows, c):
    acc = {r.get('role'): r for r in find_rows(rows, 'acceptance_dirs')}

    def acc_state(role):
        return (acc.get(role) or {}).get('state')

    def present_as(role, kind):
        st = acc_state(role)
        return True if st == 'present' and acc[role].get('kind') == kind else False if st in ('present', 'confirmed_absent') else None

    def absent(role):
        st = acc_state(role)
        return True if st == 'confirmed_absent' else False if st == 'present' else None
    c('acceptance_control_root_present', present_as('control_root', 'dir'), state=acc_state('control_root'))
    c('acceptance_root_present', present_as('acceptance_root', 'dir'), state=acc_state('acceptance_root'))
    c('acceptance_token_dir_absent', absent('token_dir'), state=acc_state('token_dir'))
    c('acceptance_record_absent', absent('acceptance_record'), state=acc_state('acceptance_record'))


def code_criteria(rows, c):
    named = find_rows(rows, 'code_files', 'named_sha')
    wrong = [r.get('rel') for r in named if r.get('sha256') is not None and r.get('sha256') != r.get('bound_sha256')]
    unread = [r.get('rel') for r in named if r.get('sha256') is None]
    want = len(PAYLOAD['code_files'])
    c('code_sha_equal', False if wrong else None if unread or len(named) != want else True, wrong=wrong, unread=unread, count=len(named), want=want)
    code_rows = [r for r in named if r.get('group') == 'code_dir']
    bad_mode = [r.get('rel') for r in code_rows if r.get('mode') is not None and r.get('mode') != '0o100444']
    c('code_mode_0444', False if bad_mode else None if any(r.get('mode') is None for r in code_rows) or not code_rows else True, wrong=bad_mode)
    lst = one(rows, 'code_files', 'code_dir_listing').get('listing')
    files = PAYLOAD['code_files']
    want_names = sorted(os.path.split(r['rel'])[1] for r in files if r['group'] == 'code_dir' and '/' not in r['rel'])
    want_ruling = sorted(os.path.split(r['rel'])[1] for r in files if r['group'] == 'code_dir' and r['rel'].startswith('ruling/'))
    if not lst:
        c('code_dir_exact_names', None)
    else:
        c('code_dir_exact_names', lst['.']['names'] == sorted(want_names + ['ruling']) and lst['ruling']['names'] == want_ruling and not lst['.']['cap_hit'], top=lst['.']['names'], ruling=lst['ruling']['names'])


def process_criteria(rows, c, labels):
    """One set of the three process criteria per scan; returns the gap evaluations, one per scan that needed one."""
    ident = one(rows, 'identity_time', 'identity')
    gaps = []
    for label in labels:
        scan = one(rows, label, 'scan')
        known = bool(scan) and 'error' not in scan
        ok, gap = process_columns(scan, ident.get('pid'), ident.get('euid'), PAYLOAD['account'], PAYLOAD['g2_accepted_identity']) if known and ident else (None, None)
        c(label + '_driver_rule', ok, gaps=(scan.get('coverage') or {}).get('gaps'), references=scan.get('driver_rule_references'), error=scan.get('error'),
          out_of_scope=(scan.get('coverage') or {}).get('out_of_scope_other_accounts'), note='this account only; the driver reads more than this and runs its own check')
        c(label + '_reviewed_rules', scan.get('ok') if known else None, stop_reasons=scan.get('stop_reasons'))
        c(label + '_no_h5_scope', None if not known else not scan.get('h5_scope_processes'), rows=scan.get('h5_scope_processes'))
        if gap is not None:
            gaps.append({'scan': label, 'criterion': label + '_driver_rule', **gap})
    return gaps


def three_columns(crit, allowed_unknown):
    """Tool result / evaluation under the named risk exceptions / whether to go on.  Nothing is rewritten: the tool column keeps every False and None.
    allowed_unknown maps a criterion to why it may stay None."""
    false, unknown = crit.false(), crit.unknown()
    outside = [u for u in unknown if u not in allowed_unknown]
    return {'tool_original': {'overall': 'STOP' if false else 'UNKNOWN_PRESENT' if unknown else 'ALL_CRITERIA_TRUE', 'false': false, 'unknown': unknown},
            'named_exception_evaluation': {'unknown_covered': {u: allowed_unknown[u] for u in unknown if u in allowed_unknown}, 'unknown_not_covered': outside, 'false': false},
            'allowed_to_continue': not false and not outside, 'criteria': crit.rows}


def own_gap_allowed(gaps):
    return {g['criterion']: 'own_session_sshd_gap_accepted (approval note item 3), identity %s' % json.dumps(g['identity'], sort_keys=True) for g in gaps if g['accepted']}
