"""CL v0.96 fix1 G2 read-only preflight of the residual batch the payload names (fix1 note bdd6a1dc..., approval note bd0aa853...,
rulings aa8252f2..., prompt 872701c0...; earlier in this list wins).  Saved next to remote_g2_preflight.py (c860e6e2...), which is
kept as it was.  Derived from CL v0.90 remote_c2r_0001_readonly_fix2.py (607087f1...); the
process scan and the isolation-ledger read are ported from CL v0.88.1 remote_c2r_v4_1.py (fa71d0e8...).  Sent on stdin to the
server's  python -B -I -S - ; the runner prepends the line  PAYLOAD_B64 = '...' , generated from the bound candidate config, so
this file holds no batch identity of its own and a changed candidate changes the stdin SHA.

Output: one JSON line per row, {"section": <name>, "t_ns": ..., ...}.  Every section and item has its own try/except: an
exception becomes {"error": repr(exc)} and the run goes on.  The last row is {"section": "done"}.  Every reading is of this
observation only; nothing here says a state holds during a later run.  This script reports readings; the runner judges.

Read-only by construction:
  * files are opened only with mode 'rb'; directories are only listed and lstat'ed; the isolation ledgers are opened only by
    sqlite3 with mode=ro&immutable=1 and only the fixed SELECTs below; the production ledger only through RPC status;
  * every file goes through guard(), an allow-list of exact names built from the payload.  The list is compared as text first;
    then every component from the root down is lstat'ed and any symlink is refused.  file_list.pkl and provenance.jsonl are
    never opened (the tree walk only stats them); 0.h5 is opened only by h5_full_sha();
  * a read that failed is never written as absent: rows carry state = present / confirmed_absent / read_failed / not_checked;
  * a whole-file SHA is read with a hard byte limit and published only if the file did not change during the read;
  * the two files of the batch-6 reference are the one named exception to "no product of another batch": bytes hashed through
    h5_full_sha only, no H5 parsing, no deserialization; the reference H5 is its own read group;
  * 0.h5 is its own read group, with its own limit (the bound historical length, payload h5.bytes): no SHA unless size, inode
    and mtime are the same before, at open, after the read and at a final lstat and exactly that many bytes were read.  A size
    different from the bound one stops before the open; nothing is extended on the spot.  The group counts bytes read from
    disk; that is not ledger billing;
  * tree_state is the body of cross_stage_ledger._tree_state (L84-110) with pathlib of this interpreter: same rows, same order,
    no sorting.  At the entry limit no SHA is computed from the truncated set;
  * /proc: for every pid only stat and status (Uid line), to classify it; only for this account also cmdline, cgroup, and the
    links exe / cwd / root / fd/N through proc_link(), the only readlink here, limited to those names.  Other accounts are
    counted as out of scope, not read.  Unreadable, vanished and out of scope are recorded apart.  The one followed stat is
    ProcFS.exe_stat, for the parent of a (sd-pam) candidate only, after that parent is of this account and its exe link is on
    USER_MANAGER_EXES;
  * an isolation ledger read is a reading of the main-file view.  Whether a side file holds data that view lacks is not decided
    here: a non-empty -wal or -journal leaves that ledger unconfirmed, and the total is withheld; the file is not called bad;
  * the background rows (memory, pressure, oomd, lifecycle, cgroup counts) are never criteria;
  * commands go through run_cmd: WHITELIST prefixes, argument lists, no shell, no timeout, so nothing is ever signalled;
  * the only socket send is STATUS_REQUEST;
  * output is bounded; every capped output carries complete / cap_hit."""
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
TOOL_VERSION = 'cl-v0.96-g2-fix1'
BATCH = PAYLOAD['batch']
OUT = BATCH['output_root']
TOKEN = BATCH['token']
RECEIPT = BATCH['close_receipt']
EXPECTED_TREE = BATCH['expected_tree_state_sha256']
CONTROL = PAYLOAD['control_dir']
CONFIG = PAYLOAD['base_config']
CHECKER = PAYLOAD['checker_plan']
H5 = PAYLOAD['h5']
REFERENCE = PAYLOAD['reference']
BOUND_INPUTS = PAYLOAD['bound_inputs']
ISO = PAYLOAD['isolation_root']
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


def emit(section, row=None, **kw):
    out = {'section': section, 't_ns': time.time_ns()}
    if row:
        out.update(row)
    out.update(kw)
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
        out.append('batch fields differ from the candidate acceptance[1]')
    if not HEX32.match(TOKEN) or not HEX64.match(EXPECTED_TREE) or not HEX64.match(RECEIPT['sha256']):
        out.append('token or SHA not in the accepted format')
    if OUT != PAYLOAD['project_root'] + '/data/h5/' + BATCH['batch_id'] + '-autobot-full':
        out.append('product root does not belong to the batch')
    if os.path.split(os.path.split(RECEIPT['path'])[0])[0] != CONTROL + '/' + BATCH['batch_id'] or not RECEIPT['path'].endswith('/BATCH_RECEIPT.json'):
        out.append('close receipt does not belong to the batch')
    return out


def named_files():
    """{absolute path: bound SHA} of the code files of the code dir, unitraj_root and c_dir."""
    return {f['path']: f['sha256'] for f in PAYLOAD['code_files']}


def exact_files():
    return {CONFIG['path'], RECEIPT['path'], OUT + '/' + CHECKER['name'], *named_files(), *(f['path'] for f in BOUND_INPUTS)}


def long_reads():
    """{absolute path: read limit}: the only files h5_full_sha opens.  Paths and SHAs are the bound config's; each limit is its bound size."""
    return {OUT + '/' + H5['name']: H5['bytes'], REFERENCE['h5']['path']: REFERENCE['h5']['bytes'], REFERENCE['file_list']['path']: REFERENCE['file_list']['bytes']}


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
    if name in NEVER_READ or name == H5['name']:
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


def h5_full_sha(path, limit, section='h5_long_read'):
    """One bound whole-file read (approval note item 3, fix1 note item 1): no content is output, only digest, byte count and stat."""
    if long_reads().get(path) != limit:
        raise Refused('not a bound long read: %s %r' % (path, limit))
    problems = identity_problems()
    if problems:
        raise Refused('identity: %s' % problems)
    before = check_components(path)
    if not stat.S_ISREG(before.st_mode):
        raise Refused('not a regular file: %s' % path)
    out = {'path': path, 'state': PRESENT, 'bound_bytes': limit, 'limit_bytes': limit, 'bytes_read': 0, 'sha256': None, 'complete': False,
           'stat_before': stat_identity(before), 'bytes_scope': 'bytes read from disk in this group; not ledger billing'}
    if before.st_size != limit:
        out.update(sha_state=NOT_CHECKED, incomplete_reason='size_differs_from_bound_before_read',
                   note='stopped before the open; the limit is not extended on the spot')
        return out
    h = hashlib.sha256()
    try:
        with open(path, 'rb', buffering=0) as fh:
            opened = os.fstat(fh.fileno())
            out['stat_at_open'] = stat_identity(opened)
            same_file(before, opened)
            length = min(opened.st_size, limit)
            next_mark = H5_PROGRESS
            while out['bytes_read'] < length:
                block = fh.read(min(H5_BLOCK, length - out['bytes_read']))
                if not block:
                    break
                out['bytes_read'] += len(block)
                h.update(block)
                if out['bytes_read'] >= next_mark:
                    emit(section, {'item': 'progress', 'bytes_read': out['bytes_read'], 'path': path})
                    next_mark += H5_PROGRESS
            after = os.fstat(fh.fileno())
        final = check_components(path)
    except OSError as exc:
        out.update(err(exc), sha_state=FAILED, incomplete_reason='read_failed')
        return out
    except Refused as exc:
        out.update(err(exc), state=FAILED, sha_state=FAILED, incomplete_reason='changed_during_read')
        return out
    out.update(stat_after=stat_identity(after), stat_final_lstat=stat_identity(final))
    keys = ('dev', 'ino', 'size', 'mtime_ns')
    views = [stat_identity(s) for s in (before, opened, after, final)]
    if any(v[k] != views[0][k] for v in views for k in keys) or out['bytes_read'] != limit:
        out.update(state=FAILED, sha_state=FAILED, incomplete_reason='changed_during_read')
        return out
    out.update(sha256=h.hexdigest(), complete=True, sha_state='complete', incomplete_reason=None)
    return out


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
    out = {'own_uid': own_uid, 'self_pid': me, 'own_session': [], 'own_session_confirmation': confirmation,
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
        rec = {'pid': pid, 'comm': st['comm'], 'state': st['state'], 'ppid': st['ppid'], 'start_ticks': st['start_ticks'], 'uids': uids}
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
                     'token': TOKEN, 'output_root_listed_by': 'payload', 'candidate': PAYLOAD['candidate'],
                     'candidate_note': 'label as given: carried in stdin only, never written to the server, not read through load_config'})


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
    item(S, 'boot_id', lambda: text_of(BOOT_ID_FILE))


def s_base_config(ctx):
    S = 'base_config'

    def read():
        data, meta = safe_capped(CONFIG['path'], CONFIG_CAP)
        meta.update(bound_sha256=CONFIG['sha256'], equal_to_bound=meta['sha256_whole_file'] == CONFIG['sha256'])
        if not meta['equal_to_bound']:
            return meta
        cfg = json.loads(data.decode('utf-8'))
        ctx['cfg'] = cfg
        acc = cfg.get('acceptance')
        meta.update(acceptance=acc, acceptance_batch_ids=[a.get('batch_id') for a in acc] if isinstance(acc, list) else None,
                    external_inflight_bytes=cfg.get('external_inflight_bytes'), endpoint=cfg.get('endpoint'), project_root=cfg.get('project_root'),
                    control_dir=cfg.get('control_dir'), code_dir=cfg.get('code_dir'), python=cfg.get('python'))
        return meta
    item(S, 'server_config', read)
    emit(S, {'item': 'load_config', 'state': NOT_CHECKED, 'executed': False,
             'reason': 'not executed: the driver module is not imported here and the candidate is not deployed (G1 not done)'})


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


def s_tree_before(ctx):
    ctx['tree_before'] = item('tree_before', 'tree_state', lambda: tree_state(OUT))


def s_processes(ctx):
    def fn():
        res = scan_processes(ProcFS(), os.getpid(), os.geteuid(), PAYLOAD['project_root'], PAYLOAD['target_roots'],
                             PAYLOAD['ledger_daemon_argv'], PAYLOAD['watch_names'], OUT)
        ctx['scan'] = {k: res[k] for k in ('ok', 'references', 'project_processes', 'ledger_daemons')}
        return bound_rec_lists(res)
    item('process_scan', 'scan', fn, scope='this account only', proc_items_read='stat, status for every pid; cmdline, cgroup, links exe cwd root fd/N for this account; parent stat of (sd-pam)')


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


def s_reference_read(ctx):
    """The batch-6 reference: file_list.pkl and 0.h5, byte hashes through the long-read function, nothing parsed or deserialized."""
    S = 'reference_read'
    for key in ('file_list', 'h5'):
        ref = REFERENCE[key]
        res = item(S, key, lambda ref=ref: h5_full_sha(ref['path'], ref['bytes'], S), bound_sha256=ref['sha256'], scope='named exception: another batch; bytes hashed only')
        if res is not None and res.get('sha256') is not None:
            emit(S, {'item': key + '_comparison', 'sha256': res['sha256'], 'bound_sha256': ref['sha256'], 'equal': res['sha256'] == ref['sha256']})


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


def s_h5_long_read(ctx):
    S = 'h5_long_read'
    tree = ctx.get('tree_before') or {}
    why = []
    if tree.get('equal_to_expected') is not True:
        why.append('the tree before the read is not complete and equal to the bound value')
    if ctx.get('checker_ok') is not True:
        why.append('checker_plan is not the bound one, or its target differs from the bound target')
    if why:
        emit(S, {'item': '0.h5', 'state': NOT_CHECKED, 'sha256': None, 'complete': False, 'bytes_read': 0, 'sha_state': NOT_CHECKED,
                 'incomplete_reason': 'stop_condition_before_read', 'why': why})
        return 'not_read'
    res = item(S, '0.h5', lambda: h5_full_sha(OUT + '/' + H5['name'], H5['bytes']))
    if res is not None and res.get('sha256') is not None:
        emit(S, {'item': 'comparison', 'sha256': res['sha256'], 'bound_target_sha256': CHECKER['target_sha256'], 'equal': res['sha256'] == CHECKER['target_sha256'],
                 'evidence_level': 'equal means the bytes are those the writer hashed then; not an independent content acceptance'})


def s_tree_after(ctx):
    item('tree_after', 'tree_state', lambda: tree_state(OUT))


BATCH_BOUND = ('base_config', 'history_files', 'tree_before', 'process_scan', 'ledger_status', 'isolation_ledgers', 'free_bytes', 'acceptance_dirs',
               'code_files', 'bound_inputs', 'reference_read', 'h5_long_read', 'tree_after')
SECTIONS = (('nvidia_smi', s_nvidia_smi), ('binding', s_binding), ('identity_time', s_identity_time), ('background_start', lambda ctx: s_background(ctx, 'start')), ('base_config', s_base_config),
            ('history_files', s_history), ('tree_before', s_tree_before), ('process_scan', s_processes), ('ledger_status', s_ledger_status),
            ('isolation_ledgers', s_isolation), ('free_bytes', s_free_bytes), ('acceptance_dirs', s_acceptance), ('code_files', s_code_files),
            ('bound_inputs', s_bound_inputs), ('reference_read', s_reference_read), ('h5_long_read', s_h5_long_read), ('tree_after', s_tree_after),
            ('background_end', lambda ctx: s_background(ctx, 'end')))


def main():
    ctx, outcome = {}, []
    for name, fn in SECTIONS:
        if name in BATCH_BOUND and ctx.get('identity_problems'):
            emit(name, {'refused': True, 'state': NOT_CHECKED, 'reason': 'payload identity problems', 'problems': ctx['identity_problems']})
            outcome.append([name, 'refused'])
            continue
        try:
            outcome.append([name, fn(ctx) or 'ran'])
        except Exception as exc:
            emit(name, err(exc))
            outcome.append([name, 'error'])
    emit('done', {'sections': outcome, 'item_errors': dict(ITEM_ERRORS), 'tool_version': TOOL_VERSION})


if __name__ == '__main__':
    main()
