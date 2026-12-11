"""CL v0.90 one-shot read-only check of C-2R batch train-s02-batch-0001, P1 second fix version (fix2 note 2dc70fd2..., fix note
bcac418d..., approval note bde2403f..., prompt fa3c3979...; earlier in this list wins).  Derived from
remote_c2r_0001_readonly_fix1.py (725c04ea...), which is kept as it was.  Sent on stdin to the server's  python -B -I -S -.

Output: one JSON line per row, {"section": <name>, "t_ns": ..., ...}, sections in the order of prompt section 3.
Every section and every item inside a section has its own try/except: an exception becomes {"error": repr(exc)} and
the run goes on.  The last row is {"section": "done"}.

Read-only by construction:
  * files are opened only with mode 'rb'; directories are only listed and lstat'ed;
  * every file of this batch goes through guard(), an allow-list of exact names: the run dir of this batch, the product
    root of this batch, and three exact files of the control dir.  The list is compared as text first; then every
    component from the root down is lstat'ed and any symlink is refused, so nothing on the list can authorize itself by
    where it points.  The files of NEVER_READ are never opened; other batches are never listed.  Paths quoted by the
    receipt are classified as text and never touched;
  * a read that failed is never written as absent: rows carry state = present / confirmed_absent / read_failed /
    not_checked;
  * LISTING_LIMIT caps the entries a listing outputs and records, not the names the directory reader may have passed
    over; named-file rows stop at NAMED_ROWS_CAP.  HASH_FILES_CAP and SHA_TOTAL_CAP bound the product named-file hash
    group only, not the whole script; every other read keeps its own cap.  Whatever lies beyond a cap is not checked;
  * a whole-file SHA is read with a hard byte limit and published only if the file did not change during the read; the
    bytes actually read count against the group budget, including a read that produced no SHA;
  * the identity constants are pinned by IDENTITY_SHA256; if they differ, every section bound to the batch is refused;
  * every command goes through run_cmd, which accepts only the WHITELIST prefixes, refuses FORBIDDEN_ARGS and passes
    an argument list (never a shell); values substituted into commands are the integer uid, a boot id matching
    BOOT_ID_RE and nothing else (ControlGroup values are used only as cgroup file paths, after check_cgroup);
  * the only socket send is the ledger request STATUS_REQUEST;
  * commands run to completion with no timeout, so the script never signals any process, not even its own children;
  * output is bounded: general text <= 64 KiB, logs by line count (and LOG_BYTES), BATCH_RECEIPT.json <= 2 MiB in base64
    parts of <= 64 KiB; every capped output carries complete / cap_hit / head_or_tail; filtered logs keep only matching
    lines (non-matching lines are counted, never stored)."""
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

TOOL_VERSION = 'cl-v0.90-fix2'
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
C = P + '/runtime/task_CL75_h5_serial'
H5 = P + '/data/h5'
BATCH = 'train-s02-batch-0001'
UNIT = 'h5-train-s02-batch-0001-202935bb'  # the shell_start identifier of the driver log, which carries no suffix
UNIT_FULL = UNIT + '.scope'  # d_parent.py L57 (--scope --unit=<unit>) and L69, L110, L140 (<unit>.scope)
RUN = 'run-1793357096154027779'
PRODUCT = 'train-s02-batch-0001-autobot-full'
TOKEN = '675f6a5dba724b13a7c382cb01884083'
RECEIPT_SHA256 = 'c8a2e2e08e4bf44a468ed1373bce69beb8943194e3dbad649d78ace16e6af8f1'
PLAN_SHA256 = 'f3734edfafd4f1f07dc22c5a89de1aef9f741a9983be27096d6ab8c363f7382b'
DRIVER_LOG = 'driver-run-train-s02-batch-0003-1793357095920211722'  # this run's log, named after its first batch
CONFIG_NAME = 'serial_config_c2r_v4_1.json'
CONFIG_SHA256 = '0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2'
IDENTITY_SHA256 = '9147d9ac1106159d073176a5d37818cfee60eb17d3a2715bb8d6a8a8b4da60fb'
ENDPOINT = {'kind': 'unix', 'path': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock'}
STATUS_REQUEST = b'{"op": "status"}\n'
PROC = '/proc'
MOUNTINFO = '/proc/self/mountinfo'
TIMEZONE_FILE = '/etc/timezone'
CG_ROOT = '/sys/fs/cgroup'

PRESENT, ABSENT, FAILED, NOT_CHECKED = 'present', 'confirmed_absent', 'read_failed', 'not_checked'

KIB = 1024
TEXT_CAP = 64 * KIB
BIG_CAP = 2048 * KIB
CHUNK = 64 * KIB
LOG_BYTES = 256 * KIB
SHA_CAP = 64 * 1024 * KIB
SHA_TOTAL_CAP = 256 * 1024 * KIB  # the product named-file hash group only; not a budget of the whole script
USER_LINES = 800
LOG_LINES = 400
DMESG_LINES = 200
LISTING_LIMIT = 5000
NAMED_ROWS_CAP = 32
HASH_FILES_CAP = 32
REFERENCE_ROWS = 300

NEVER_READ = ('0.h5', 'file_list.pkl', 'provenance.jsonl')
RUN_READ = ('BATCH_RECEIPT.json', 'plan_write.json', 'shell_write.stderr')
PRODUCT_TEXT = 'checker_plan.json'
PRODUCT_SHA_RE = re.compile(r'^(?:supervisor_receipt[^/]*\.json|checker\.[^/]*|gate_report\.json|expected_set\.json|verification\.json)$')
PRODUCT_NAMED = ('supervisor_receipt*.json', 'checker.*', 'gate_report.json', 'expected_set.json', 'verification.json')

FAIL_WINDOW = ('2026-10-30 23:52:21', '2026-10-31 00:01:32')
WINDOW = ('2026-10-30 23:45:00', '2026-10-31 00:10:00')
UNIT_RE = UNIT_FULL.replace('.', r'\.')
USER_PATTERN = UNIT_RE + '|oom|OOM|Out of memory|Killed|killed|SIGKILL|memory pressure'
KERNEL_PATTERN = 'oom|OOM|Out of memory|Killed process|oom_reaper|' + UNIT_RE
WIDE_PATTERN = USER_PATTERN + '|user@%d'
DMESG_PATTERN = 'oom|OOM|Out of memory|Killed process|oom_reaper'

WHITELIST = (('nvidia-smi',), ('date',), ('uname', '-r'), ('systemctl', 'show'),
             ('systemctl', '--user', 'show'), ('journalctl',), ('dmesg', '-T'))
FORBIDDEN_ARGS = ('kill', 'start', 'stop', 'restart', 'reload', 'reset-failed', 'daemon-reload', 'daemon-reexec',
                  'set-property', 'enable', 'disable', 'mask', 'unmask', 'isolate', 'edit', 'revert', 'freeze', 'thaw',
                  'clean', '--rotate', '--flush', '--sync', '--relinquish-var', '--smart-relinquish-var',
                  '--setup-keys', '--update-catalog', '--vacuum-size', '--vacuum-time', '--vacuum-files',
                  '-c', '-C', '--clear', '--read-clear', '-D', '-E', '--console-off', '--console-on', '-n',
                  '--console-level', '--follow', '-f', '-w')
BOOT_ID_RE = re.compile(r'^(?:[0-9a-f]{32}|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$')
CG_BAD = re.compile(r'[\s;&|`$<>(){}\[\]*?!~\'"\\#%^=,]')
G_UNSUPPORTED = re.compile(r'pattern|pcre|unrecognized option|invalid option', re.I)
LIST_ROW = re.compile(r'^\s*(-?\d+)\s+([0-9a-f]{32})\s+(.*)$')
STAMP = re.compile(r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})')
DMESG_TS = re.compile(r'^\[([A-Z][a-z]{2} [A-Z][a-z]{2} +\d{1,2} \d{2}:\d{2}:\d{2} \d{4})\]')

SCOPE_PROPS = ('LoadState,ActiveState,SubState,Result,ControlGroup,InvocationID,Slice,MemoryMax,MemoryHigh,MemorySwapMax,'
               'MemoryCurrent,MemoryPeak,OOMPolicy,OOMScoreAdjust,ManagedOOMMemoryPressure,ManagedOOMMemoryPressureLimit,'
               'ManagedOOMSwap,RuntimeMaxUSec,TimeoutStopUSec,KillMode,KillSignal,FinalKillSignal,SendSIGKILL,TasksMax,'
               'CPUQuotaPerSecUSec')
LIFECYCLE_PROPS = 'ControlGroup,InvocationID,ActiveEnterTimestamp,ActiveEnterTimestampMonotonic,ActiveState'
CG_FILES = ('memory.events', 'memory.events.local', 'memory.swap.events')
CG_NOTES = {
    'memory.events': 'cumulative since this cgroup was created; includes descendants only if memory_localevents is absent',
    'memory.events.local': 'cumulative since this cgroup was created, this cgroup only',
    'memory.swap.events': 'cumulative since this cgroup was created'}
LIFECYCLE_NOTE = ('observation of this read only; an empty field stays empty; ActiveEnterTimestamp concerns the activation '
                  'of the unit and is auxiliary evidence, not a proof of cgroup or counter continuity; continuity since an '
                  'earlier read is not inferred from a current value')
STDERR_SCOPE = 'tail of the stderr log shared by the whole driver run (all its batches); not a log of batch %s alone'
STDOUT_SCOPE = 'lines of the stdout log of the whole driver run whose batch_id is %s; other lines counted, not kept'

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
    joined = '\n'.join((BATCH, UNIT, UNIT_FULL, RUN, PRODUCT, TOKEN, RECEIPT_SHA256, PLAN_SHA256, DRIVER_LOG, CONFIG_NAME))
    out = []
    if sha(joined.encode('utf-8')) != IDENTITY_SHA256:
        out.append('identity constants differ from the pinned IDENTITY_SHA256')
    if not re.match('^h5-' + re.escape(BATCH) + '-[0-9a-f]{8}$', UNIT) or UNIT_FULL != UNIT + '.scope':
        out.append('unit name does not belong to the batch')
    if PRODUCT != BATCH + '-autobot-full':
        out.append('product root does not belong to the batch')
    return out


def run_dir():
    return C + '/' + BATCH + '/' + RUN


def product_dir():
    return H5 + '/' + PRODUCT


def exact_files():
    return (C + '/' + DRIVER_LOG + '.stdout.log', C + '/' + DRIVER_LOG + '.stderr.log', C + '/' + CONFIG_NAME)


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
    """The only way to a file of this task under C or H5: the name is judged as text against the list, then the path is
    verified component by component.  Returns the path of a regular file or raises."""
    problems = identity_problems()
    if problems:
        raise Refused('identity: %s' % problems)
    if not isinstance(path, str) or not path.startswith('/') or os.path.normpath(path) != path:
        raise Refused('not a normal absolute path: %r' % (path,))
    parent, name = os.path.split(path)
    if name in NEVER_READ:
        raise Refused('never read: %s' % path)
    listed = (path in exact_files() or (parent == run_dir() and name in RUN_READ)
              or (parent == product_dir() and (name == PRODUCT_TEXT or PRODUCT_SHA_RE.match(name))))
    if not listed:
        raise Refused('not on the read list: %s' % path)
    s = check_components(path)
    if not stat.S_ISREG(s.st_mode):
        raise Refused('not a regular file: %s' % path)
    return path


def guard_dir(path):
    problems = identity_problems()
    if problems:
        raise Refused('identity: %s' % problems)
    if path not in (run_dir(), product_dir()):
        raise Refused('directory not on the read list: %s' % path)
    s = check_components(path)
    if not stat.S_ISDIR(s.st_mode):
        raise Refused('not a directory: %s' % path)
    return path


def presence(path):
    """Three-way existence of one path, without following it."""
    try:
        s = os.lstat(path)
    except FileNotFoundError:
        return {'state': ABSENT, 'exists': False}
    except OSError as exc:
        return dict(err(exc), exists=None)
    return {'state': PRESENT, 'exists': True, 'regular': stat.S_ISREG(s.st_mode)}


def same_file(expect, st):
    if (expect.st_dev, expect.st_ino) != (st.st_dev, st.st_ino):
        raise Refused('the file changed between its check and its open')


def reference_class(value):
    """Text only: no file system call of any kind."""
    norm = os.path.normpath(value)
    parent, name = os.path.split(norm)
    if parent == run_dir():
        return 'on_read_list' if name in RUN_READ else 'in_scope_not_on_read_list'
    if parent == product_dir():
        if name in NEVER_READ:
            return 'never_read'
        return 'on_read_list' if name == PRODUCT_TEXT or PRODUCT_SHA_RE.match(name) else 'in_scope_not_on_read_list'
    if norm in (run_dir(), product_dir()):
        return 'scope_root'
    return 'out_of_bounds_not_followed'


def receipt_references(data):
    """Every absolute path quoted by the receipt, classified; none is opened, followed or hashed for this table."""
    rows, counts, hit = [], {}, False
    stack = [('', json.loads(data.decode('utf-8')))]
    while stack:
        where, node = stack.pop()
        if isinstance(node, dict):
            stack.extend(('%s.%s' % (where, k), v) for k, v in sorted(node.items(), reverse=True))
        elif isinstance(node, list):
            stack.extend(('%s[%d]' % (where, i), v) for i, v in reversed(list(enumerate(node))))
        elif isinstance(node, str) and node.startswith('/') and len(node) < 4096 and '\n' not in node:
            cls = reference_class(node)
            counts[cls] = counts.get(cls, 0) + 1
            if len(rows) < REFERENCE_ROWS:
                rows.append({'at': where[:200], 'value': node[:300], 'class': cls})
            else:
                hit = True
    return {'references': rows, 'class_counts': counts, 'cap_hit': hit, 'complete': not hit, 'head_or_tail': 'head',
            'note': 'text classification only; none of these paths was opened because of this table'}


# ---------------------------------------------------------------- bounded reads (mode 'rb' only)

def read_capped(path, cap=TEXT_CAP, part='head', expect=None):
    with open(path, 'rb') as fh:
        st = os.fstat(fh.fileno())
        if expect is not None:
            same_file(expect, st)
        is_regular = stat.S_ISREG(st.st_mode)
        if part == 'tail' and is_regular and st.st_size > cap:
            fh.seek(st.st_size - cap)
            data, hit = fh.read(cap), True
        else:
            data = fh.read(cap + 1)
            hit = len(data) > cap
            data = data[:cap]
            if part == 'tail' and hit:  # not a regular file: only its head can be bounded
                part = 'head'
        after = os.fstat(fh.fileno())
    # a guarded file that moved during the read is never reported as complete, so no whole-file SHA comes from it
    changed = (expect is not None and is_regular
               and (after.st_size != st.st_size or after.st_mtime_ns != st.st_mtime_ns or (not hit and len(data) != st.st_size)))
    return data, {'path': path, 'size': st.st_size if is_regular else None, 'regular': is_regular, 'cap_bytes': cap,
                  'retrieved_bytes': len(data), 'complete': not hit and not changed, 'cap_hit': hit, 'head_or_tail': part,
                  'changed_during_read': changed, 'sha256_retrieved': sha(data)}


def text_of(path, cap=TEXT_CAP, part='head'):
    data, meta = read_capped(path, cap, part)
    meta['text'] = data.decode('utf-8', 'replace')
    return meta


def safe_capped(path, cap=TEXT_CAP, part='head'):
    guard(path)
    data, meta = read_capped(path, cap, part, os.lstat(path))
    meta['state'] = PRESENT
    return data, meta


def safe_text(path, cap=TEXT_CAP, part='head'):
    data, meta = safe_capped(path, cap, part)
    meta['text'] = data.decode('utf-8', 'replace')
    meta['sha256_whole_file'] = meta['sha256_retrieved'] if meta['complete'] else None
    return meta


def safe_sha(path, cap=SHA_CAP):
    """Whole-file SHA-256 of one guarded file, or no SHA.  The read stops at the size seen before the open, itself <= cap,
    so a file growing on the same inode cannot extend it; unbuffered, so bytes_read is what was really read.  A file that
    grew, shrank or was rewritten during the read, or whose read failed, gets sha256 None; bytes_read is always reported."""
    guard(path)
    s = os.lstat(path)
    out = {'path': path, 'exists': True, 'state': PRESENT, 'size': s.st_size, 'mtime_ns': s.st_mtime_ns, 'sha_cap_bytes': cap,
           'head_or_tail': None, 'cap_hit': False}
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
    changed = (after.st_size != s.st_size or after.st_mtime_ns != s.st_mtime_ns or got != s.st_size)
    if changed:
        out.update(state=FAILED, sha256=None, complete=False, bytes_read=got, size_after_read=after.st_size, sha_state=FAILED,
                   incomplete_reason='changed_during_read')
        return out
    out.update(sha256=h.hexdigest(), complete=True, bytes_read=got, sha_state='complete', incomplete_reason=None)
    return out


def chunked(section, name, path, part):
    """<= BIG_CAP of one named file as base64 parts of <= CHUNK bytes, plus a header and a closing summary."""
    data, meta = safe_capped(path, BIG_CAP, part)
    parts = max(1, (len(data) + CHUNK - 1) // CHUNK)
    head = dict(meta)
    head.update(item=name, kind='chunked_header', parts=parts, chunk_bytes=CHUNK, mtime_ns=os.lstat(path).st_mtime_ns)
    emit(section, head)
    for i in range(parts):
        piece = data[i * CHUNK:(i + 1) * CHUNK]
        emit(section, {'item': name, 'part': i + 1, 'parts': parts, 'offset_in_retrieved': i * CHUNK,
                       'bytes': len(piece), 'sha256': sha(piece), 'b64': base64.b64encode(piece).decode('ascii'),
                       'complete': meta['complete'], 'cap_hit': meta['cap_hit'], 'head_or_tail': meta['head_or_tail']})
    return data, meta


def kind_of(mode):
    if stat.S_ISLNK(mode):
        return 'symlink'
    if stat.S_ISDIR(mode):
        return 'dir'
    if stat.S_ISREG(mode):
        return 'file'
    if stat.S_ISSOCK(mode):
        return 'socket'
    return 'other'


def stat_row(name, s):
    return {'name': name, 'type': kind_of(s.st_mode), 'size': s.st_size, 'blocks_x512': s.st_blocks * 512,
            'mtime_ns': s.st_mtime_ns, 'ctime_ns': s.st_ctime_ns, 'mode': oct(s.st_mode), 'nlink': s.st_nlink,
            'symlink': stat.S_ISLNK(s.st_mode)}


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


def walk_listing(root):
    """Recursive lstat listing that descends only into real directories and stops at LISTING_LIMIT entries in all."""
    guard_dir(root)
    rows, errors, hit, stack = [], [], False, ['']
    while stack and not hit:
        rel_dir = stack.pop()
        base = root + '/' + rel_dir if rel_dir else root
        try:
            names, hit = bounded_names(base)
        except OSError as exc:
            if not rel_dir:
                raise
            errors.append(repr(exc))
            continue
        for name in names:
            rel = rel_dir + '/' + name if rel_dir else name
            try:
                s = os.lstat(root + '/' + rel)
                rows.append({'rel': rel, 'type': kind_of(s.st_mode), 'size': s.st_size, 'mtime_ns': s.st_mtime_ns})
                if stat.S_ISDIR(s.st_mode):
                    stack.append(rel)
            except OSError as exc:
                rows.append({'rel': rel, **err(exc)})
            if len(rows) >= LISTING_LIMIT:
                hit = hit or len(stack) > 0 or name != names[-1]
                break
    return {'root': root, 'state': PRESENT, 'entries': rows, 'walk_errors': errors, 'cap_hit': hit,
            'complete': not hit and not errors, 'head_or_tail': 'head', 'entries_unexamined': 'unknown' if hit else 0}


# ---------------------------------------------------------------- commands (whitelist, argument lists, no shell)

def allowed(argv):
    if not argv or not all(isinstance(a, str) for a in argv):
        return False
    if any(a in FORBIDDEN_ARGS or a.split('=', 1)[0] in FORBIDDEN_ARGS for a in argv):
        return False
    return any(tuple(argv[:len(w)]) == w for w in WHITELIST)


class LineSink:
    """Keeps at most max_lines / max_bytes of stdout lines (head); with keep, only lines for which keep(text) is true
    are kept -- the others are counted and dropped, never stored or emitted."""

    def __init__(self, max_lines, max_bytes, keep):
        self.max_lines, self.max_bytes, self.keep = max_lines, max_bytes, keep
        self.buf, self.lines, self.kept_bytes = b'', [], 0
        self.total_lines = self.total_bytes = self.matched = self.dropped = 0

    def feed(self, chunk):
        self.total_bytes += len(chunk)
        self.buf += chunk
        pieces = self.buf.split(b'\n')
        self.buf = pieces.pop()
        for raw in pieces:
            self.line(raw)
        if len(self.buf) > BIG_CAP:  # one endless line: bound memory
            self.line(self.buf)
            self.buf = b''

    def line(self, raw):
        self.total_lines += 1
        text = raw.decode('utf-8', 'replace')
        if self.keep is not None and not self.keep(text):
            return
        self.matched += 1
        size = len(raw) + 1
        if (self.max_lines is not None and len(self.lines) >= self.max_lines) or self.kept_bytes + size > self.max_bytes:
            self.dropped += 1
            return
        self.lines.append(text)
        self.kept_bytes += size

    def result(self):
        if self.buf:
            self.line(self.buf)
            self.buf = b''
        hit = self.dropped > 0
        return {'lines': self.lines, 'stdout_lines_total': self.total_lines, 'stdout_bytes_total': self.total_bytes,
                'lines_matched': self.matched if self.keep is not None else None, 'lines_kept': len(self.lines),
                'line_cap': self.max_lines, 'byte_cap': self.max_bytes, 'cap_hit': hit, 'complete': not hit,
                'head_or_tail': 'head', 'script_filter': self.keep is not None}


def run_cmd(argv, max_lines=None, max_bytes=TEXT_CAP, keep=None):
    if not allowed(argv):
        raise ValueError('command not in the whitelist: %r' % (argv,))
    env = dict(os.environ)
    env['LC_ALL'] = 'C'
    env['SYSTEMD_PAGER'] = ''
    try:
        proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                close_fds=True, env=env)
    except FileNotFoundError as exc:  # a missing program is a failed read, not a statement about the thing it would read
        raise RuntimeError('command not found: %s' % argv[0]) from exc
    sink = LineSink(max_lines, max_bytes, keep)
    err_buf, err_total = b'', 0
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
            elif key.data == 'out':
                sink.feed(data)
            else:
                err_total += len(data)
                if len(err_buf) < TEXT_CAP:
                    err_buf += data[:TEXT_CAP - len(err_buf)]
    sel.close()
    rc = proc.wait()
    proc.stdout.close()
    proc.stderr.close()
    out = {'argv': argv, 'returncode': rc}
    out.update(sink.result())
    out.update(stderr=err_buf.decode('utf-8', 'replace'), stderr_bytes=err_total, stderr_cap_hit=err_total > TEXT_CAP)
    return out


def journal(argv, pattern, max_lines):
    """journalctl with -g; if this journalctl has no pattern support, the same query without -g, filtered here."""
    res = run_cmd(argv + ['-g', pattern], max_lines=max_lines, max_bytes=LOG_BYTES)
    if res['returncode'] != 0 and G_UNSUPPORTED.search(res['stderr']):
        first = {'argv': res['argv'], 'returncode': res['returncode'], 'stderr': res['stderr']}
        regex = re.compile(pattern)
        res = run_cmd(argv, max_lines=max_lines, max_bytes=LOG_BYTES, keep=lambda t: bool(regex.search(t)))
        res['g_fallback'] = {'first_attempt': first, 'filter': 're.search(pattern) on the whole output line, '
                             'case-sensitive (journalctl -g smart-case is case-sensitive for this pattern; -g matches '
                             'MESSAGE only, this filter the whole line)'}
    return res


# ---------------------------------------------------------------- helpers for substituted values

def boot_hex(raw):
    if raw is None or not BOOT_ID_RE.match(raw):
        return None
    return raw.replace('-', '')


def check_cgroup(value, uid):
    """Inherited rule: a ControlGroup used as a path must sit under /user.slice/user-<uid>.slice (the slice itself or
    below it), contain no '..', no whitespace and no shell metacharacters."""
    prefix = '/user.slice/user-%d.slice' % uid
    return (isinstance(value, str) and (value == prefix or value.startswith(prefix + '/')) and '..' not in value
            and not CG_BAD.search(value))


def props(lines):
    out = {}
    for line in lines:
        if '=' in line:
            k, v = line.split('=', 1)
            out[k] = v
    return out


def local_epoch(text):
    return time.mktime(time.strptime(text, '%Y-%m-%d %H:%M:%S'))


def local_text(epoch):
    return time.strftime('%Y-%m-%dT%H:%M:%S%z', time.localtime(epoch)) + ('.%06d' % int((epoch % 1) * 1e6))


def parse_events(text):
    return {k: v for k, v in (line.split(None, 1) for line in text.splitlines() if len(line.split(None, 1)) == 2)}


# ---------------------------------------------------------------- sections (prompt section 3 order)

def s_nvidia_smi(ctx):
    S = 'nvidia_smi'
    item(S, 'nvidia-smi', lambda: run_cmd(['nvidia-smi']))
    item(S, 'query-compute-apps', lambda: run_cmd(['nvidia-smi', '--query-compute-apps=pid,process_name,used_memory',
                                                   '--format=csv']))


def s_binding(ctx):
    ctx['identity_problems'] = identity_problems()
    emit('binding', {'identity_ok': not ctx['identity_problems'], 'problems': ctx['identity_problems'], 'batch_id': BATCH,
                     'unit_identifier': UNIT, 'unit_full_name': UNIT_FULL, 'run_tag': RUN, 'product': PRODUCT,
                     'token': TOKEN, 'receipt_sha256': RECEIPT_SHA256, 'identity_sha256': IDENTITY_SHA256,
                     'window': list(WINDOW), 'failure_window': list(FAIL_WINDOW)})


def s_identity_time(ctx):
    S = 'identity_time'

    def ident():
        import pwd
        uid = os.getuid()
        ctx['uid'] = uid
        return {'uid': uid, 'euid': os.geteuid(), 'user': pwd.getpwuid(uid).pw_name, 'hostname': socket.gethostname(),
                'tool_version': TOOL_VERSION, 'python': sys.version, 'pid': os.getpid(),
                'python_localtime': time.strftime('%Y-%m-%dT%H:%M:%S%z %Z', time.localtime()),
                'tzname': list(time.tzname), 'utc_offset_s': -time.timezone, 'dst_offset_s': -time.altzone,
                'daylight': time.daylight}
    item(S, 'identity', ident)
    item(S, 'date', lambda: run_cmd(['date', '+%Y-%m-%dT%H:%M:%S%z %Z']))

    def timezone():
        found = presence(TIMEZONE_FILE)
        return dict(text_of(TIMEZONE_FILE), state=PRESENT, exists=True) if found['state'] == PRESENT else found
    item(S, '/etc/timezone', timezone)

    def boot():
        meta = text_of(PROC + '/sys/kernel/random/boot_id')
        ctx['boot_id_raw'] = meta['text'].strip()
        return meta
    item(S, 'boot_id', boot)

    def uptime():
        meta = text_of(PROC + '/uptime')
        now = time.time()
        ctx['uptime'] = float(meta['text'].split()[0])
        ctx['now_at_uptime'] = now
        meta.update(read_at_unix=now, boot_start_unix=now - ctx['uptime'], boot_start_local=local_text(now - ctx['uptime']))
        return meta
    item(S, 'uptime', uptime)
    item(S, 'uname', lambda: run_cmd(['uname', '-r']))

    def self_cgroup():
        meta = text_of(PROC + '/self/cgroup')
        ctx['self_cgroup'] = meta['text']
        return meta
    item(S, '/proc/self/cgroup', self_cgroup)


def mountinfo_cgroup2():
    data, meta = read_capped(MOUNTINFO, BIG_CAP)
    rows = []
    lines = data.decode('utf-8', 'replace').splitlines()
    for line in lines:
        left, sep, right = line.partition(' - ')
        fields, tail = left.split(), right.split()
        if sep and len(tail) >= 3 and tail[0] == 'cgroup2':
            rows.append({'line': line, 'mount_point': fields[4] if len(fields) > 4 else None,
                         'mount_options': fields[5] if len(fields) > 5 else None, 'super_options': tail[2]})
    present = None
    if rows and meta['complete']:
        present = any('memory_localevents' in (r['mount_options'] or '').split(',')
                      or 'memory_localevents' in r['super_options'].split(',') for r in rows)
    meta.pop('sha256_retrieved', None)
    meta.update(state=PRESENT, cgroup2_lines=rows, mountinfo_lines_total=len(lines), memory_localevents_present=present,
                note='current observation only; says nothing about the mount options at an earlier read; other mount '
                     'lines are counted, not kept')
    return meta


def s_comparability(ctx):
    S = 'comparability'
    item(S, 'mountinfo_cgroup2', mountinfo_cgroup2)
    uid = ctx.get('uid')
    cg = ctx.setdefault('control_groups', {})

    def lifecycle(name, argv):
        def fn():
            res = run_cmd(argv)
            fields = props(res['lines'])
            value = fields.get('ControlGroup')
            res.update(fields=fields, blank_fields=sorted(k for k in LIFECYCLE_PROPS.split(',') if not fields.get(k)),
                       note=LIFECYCLE_NOTE, control_group_value=value, state=PRESENT if res['returncode'] == 0 else FAILED)
            if value:
                ok = uid is not None and check_cgroup(value, uid)
                res['control_group_check'] = 'pass' if ok else 'fail'
                cg[name] = {'value': value, 'ok': ok}
            return res
        return fn
    if uid is None:
        emit(S, {'item': 'lifecycle_user_slice', 'skipped': True, 'state': NOT_CHECKED, 'reason': 'uid unavailable'})
        emit(S, {'item': 'lifecycle_user_service', 'skipped': True, 'state': NOT_CHECKED, 'reason': 'uid unavailable'})
    else:
        item(S, 'lifecycle_user_slice', lifecycle('user_slice', ['systemctl', 'show', 'user-%d.slice' % uid, '-p',
                                                                 LIFECYCLE_PROPS]))
        item(S, 'lifecycle_user_service', lifecycle('user_service', ['systemctl', 'show', 'user@%d.service' % uid, '-p',
                                                                     LIFECYCLE_PROPS]))
    item(S, 'lifecycle_app_slice', lifecycle('app_slice', ['systemctl', '--user', 'show', 'app.slice', '-p', LIFECYCLE_PROPS]))


def s_boot_binding(ctx):
    S = 'boot_binding'
    ctx['failure_boot'], ctx['failure_boot_is_current'] = 'undetermined', False
    lists = {}
    for name, argv in (('user', ['journalctl', '--user', '--list-boots', '--no-pager']),
                       ('system', ['journalctl', '--list-boots', '--no-pager'])):
        res = item(S, 'list_boots_' + name, lambda argv=argv: run_cmd(argv, max_lines=LOG_LINES, max_bytes=LOG_BYTES))
        if res is not None and res['returncode'] == 0 and not res['cap_hit']:
            rows = []
            for line in res['lines']:
                m = LIST_ROW.match(line)
                if m:
                    rows.append({'idx': int(m.group(1)), 'boot_id': m.group(2), 'stamps': STAMP.findall(m.group(3))})
            lists[name] = rows

    def decide():
        out = {'window_server_clock': list(FAIL_WINDOW), 'lists_readable': sorted(lists), 'list_rows': lists,
               'rule': 'inherited: current boot if it started before the window start and no readable list-boots shows '
                       'a later boot (the current boot must appear in a readable list); otherwise the one listed boot '
                       'covering the window; otherwise undetermined, and every query depending on it is skipped',
               'failure_boot': 'undetermined', 'failure_boot_is_current': False}
        cur = boot_hex(ctx.get('boot_id_raw'))
        out['current_boot_id'] = cur
        if cur is None:
            out['reason'] = 'boot_id unreadable or not in the accepted format: %r' % ctx.get('boot_id_raw')
            return out
        if 'uptime' not in ctx:
            out['reason'] = '/proc/uptime unreadable'
            return out
        start = ctx['now_at_uptime'] - ctx['uptime']
        w0, w1 = local_epoch(FAIL_WINDOW[0]), local_epoch(FAIL_WINDOW[1])
        out.update(current_boot_start_unix=start, current_boot_start_local=local_text(start), window_start_unix=w0,
                   window_end_unix=w1)
        if not lists or not any(lists.values()):
            out['reason'] = 'no list-boots output readable and parsable'
            return out
        if not any(r['boot_id'] == cur for rows in lists.values() for r in rows):
            out['reason'] = 'the current boot does not appear in any readable list-boots output'
            return out
        if start < w0:
            later, unparsed = [], []
            for name, rows in lists.items():
                for r in rows:
                    if r['boot_id'] == cur:
                        continue
                    if not r['stamps']:
                        unparsed.append([name, r['boot_id']])
                    elif local_epoch(r['stamps'][0]) > start:
                        later.append([name, r['boot_id'], r['stamps'][0]])
            out.update(later_boots=later, unparsed_rows=unparsed)
            if unparsed:
                out['reason'] = 'list-boots rows without parsable timestamps'
            elif later:
                out['reason'] = 'a later boot is listed'
            else:
                out.update(failure_boot=cur, failure_boot_is_current=True,
                           reason='current boot started before the window start; no later boot listed')
        else:
            covering = set()
            for rows in lists.values():
                for r in rows:
                    if len(r['stamps']) >= 2 and local_epoch(r['stamps'][0]) <= w0 and local_epoch(r['stamps'][-1]) >= w1:
                        covering.add(r['boot_id'])
            out['covering_boots'] = sorted(covering)
            if len(covering) == 1:
                fb = covering.pop()
                out.update(failure_boot=fb, failure_boot_is_current=fb == cur, reason='the one listed boot covering the window')
            else:
                out['reason'] = 'current boot started after the window start and %d listed boots cover it' % len(covering)
        return out
    res = item(S, 'determination', decide)
    if res is not None:
        ctx['failure_boot'], ctx['failure_boot_is_current'] = res['failure_boot'], res['failure_boot_is_current']


def cg_files(path):
    out = {'path': path, 'files': {}}
    for name in CG_FILES:
        f = path + '/' + name
        found = presence(f)
        if found['state'] != PRESENT:
            out['files'][name] = found
            continue
        if not found['regular']:
            out['files'][name] = {'state': NOT_CHECKED, 'exists': True, 'refused': True, 'error': 'not a regular file'}
            continue
        try:
            meta = text_of(f)
            out['files'][name] = {'state': PRESENT, 'exists': True, 'text': meta['text'], 'parsed': parse_events(meta['text']),
                                  'complete': meta['complete'], 'cap_hit': meta['cap_hit'], 'head_or_tail': meta['head_or_tail']}
        except OSError as exc:
            out['files'][name] = err(exc)
    return out


def s_cgroup_counts(ctx):
    S = 'cgroup_counts'
    uid = ctx['uid']
    template = {'user_slice': '/user.slice/user-%d.slice' % uid,
                'user_service': '/user.slice/user-%d.slice/user@%d.service' % (uid, uid),
                'app_slice': '/user.slice/user-%d.slice/user@%d.service/app.slice' % (uid, uid)}
    self_cg = [l[3:] for l in (ctx.get('self_cgroup') or '').splitlines() if l.startswith('0::')]
    emit(S, {'item': 'path_basis', 'template': template, 'self_cgroup_v2': self_cg,
             'self_under_user_slice': bool(self_cg) and check_cgroup(self_cg[0], uid),
             'control_groups_from_comparability': ctx.get('control_groups'), 'notes': CG_NOTES})
    for level in ('user_slice', 'user_service', 'app_slice'):
        got = (ctx.get('control_groups') or {}).get(level)
        if got is not None and not got['ok']:
            emit(S, {'item': level, 'skipped': True, 'state': NOT_CHECKED, 'reason': 'ControlGroup failed the inherited check',
                     'raw_value': got['value']})
            continue
        rel, source = (got['value'], 'ControlGroup') if got else (template[level], 'template_uid')
        item(S, level, lambda rel=rel: cg_files(CG_ROOT + rel), path_source=source,
             equals_template=rel == template[level])


def s_batch_control_dir(ctx):
    S = 'batch_control_dir'
    rdir = run_dir()
    item(S, 'listing', lambda: walk_listing(rdir))

    def receipt():
        data, meta = chunked(S, 'BATCH_RECEIPT.json', rdir + '/BATCH_RECEIPT.json', 'head')
        whole = meta['sha256_retrieved'] if meta['complete'] else None
        if meta['complete']:
            ctx['receipt_bytes'] = data
        return {'kind': 'sha_check', 'registered_sha256': RECEIPT_SHA256, 'sha256_whole_file': whole,
                'equal_to_registered': whole == RECEIPT_SHA256, 'complete': meta['complete'], 'cap_hit': meta['cap_hit'],
                'head_or_tail': meta['head_or_tail']}
    item(S, 'BATCH_RECEIPT.json', receipt)

    def plan():
        res = safe_sha(rdir + '/plan_write.json')
        res.update(registered_sha256=PLAN_SHA256, equal_to_registered=res['sha256'] == PLAN_SHA256)
        return res
    item(S, 'plan_write.json', plan)
    item(S, 'shell_write.stderr', lambda: safe_text(rdir + '/shell_write.stderr', TEXT_CAP, 'tail'))
    item(S, 'shell_write.stderr sha', lambda: safe_sha(rdir + '/shell_write.stderr'))
    if ctx.get('receipt_bytes') is None:
        emit(S, {'item': 'receipt_references', 'skipped': True, 'state': NOT_CHECKED,
                 'reason': 'BATCH_RECEIPT.json not completely retrieved'})
    else:
        item(S, 'receipt_references', lambda: receipt_references(ctx['receipt_bytes']))


def s_driver_logs(ctx):
    S = 'driver_logs'

    def stdout_log():
        data, meta = safe_capped(C + '/' + DRIVER_LOG + '.stdout.log', BIG_CAP, 'tail')
        lines = data.split(b'\n')
        if lines and lines[-1] == b'':
            lines.pop()
        if meta['cap_hit'] and lines:
            lines.pop(0)  # the read started inside a line
        kept, kept_bytes, other, bad, dropped = [], 0, 0, 0, 0
        for raw in lines:
            try:
                row = json.loads(raw)
            except ValueError:
                bad += 1
                continue
            if not isinstance(row, dict) or row.get('batch_id') != BATCH:
                other += 1
                continue
            if len(kept) >= LOG_LINES or kept_bytes + len(raw) + 1 > LOG_BYTES:
                dropped += 1
                continue
            kept.append(raw.decode('utf-8', 'replace'))
            kept_bytes += len(raw) + 1
        meta.update(lines=kept, lines_kept=len(kept), lines_other_batches_or_no_batch=other, lines_unparsable=bad,
                    lines_dropped_over_cap=dropped, filter='json batch_id equals %s; other lines counted, not kept' % BATCH,
                    complete=meta['complete'] and not dropped, cap_hit=meta['cap_hit'] or bool(dropped),
                    scope=STDOUT_SCOPE % BATCH, unexamined_head='unknown' if meta['cap_hit'] else None,
                    note='the WRITE shell has no stdout file of its own: its stdout is a pipe to the driver (d_parent.py '
                         'L97), which logs part of it here (serial_driver.py L412-415)')
        return meta
    item(S, DRIVER_LOG + '.stdout.log', stdout_log)
    item(S, DRIVER_LOG + '.stderr.log', lambda: dict(safe_text(C + '/' + DRIVER_LOG + '.stderr.log', TEXT_CAP, 'tail'),
                                                     scope=STDERR_SCOPE % BATCH))


def s_unit_state(ctx):
    item('unit_state', 'scope', lambda: run_cmd(['systemctl', '--user', 'show', UNIT_FULL, '-p', SCOPE_PROPS]))


def name_matches(pattern, name):
    regex = '^' + re.escape(pattern).replace(r'\*', '[^/]*') + '$'
    return bool(re.match(regex, name))


def s_product(ctx):
    S = 'product_0001'
    pdir = product_dir()
    listing = {'state': NOT_CHECKED, 'names': [], 'complete': False, 'reason': 'listing not attempted'}

    def entry_row(name):
        try:
            return stat_row(name, os.lstat(pdir + '/' + name))
        except OSError as exc:
            return {'name': name, **err(exc)}

    def table():
        try:
            guard_dir(pdir)
            d = os.lstat(pdir)
            names, hit = bounded_names(pdir)
        except Exception as exc:
            listing.update(state=state_of(exc), reason=repr(exc))
            raise
        listing.update(state=PRESENT, names=names, complete=not hit, reason=None)
        rows = [entry_row(name) for name in names]
        files = [r for r in rows if r.get('type') == 'file']
        whole = not hit and all('error' not in r for r in rows)
        logical, blocks = sum(r['size'] for r in files), sum(r['blocks_x512'] for r in files)
        return {'state': PRESENT, 'dir': stat_row(PRODUCT, d), 'entries': rows, 'entry_count': len(rows), 'file_count': len(files),
                'cap_hit': hit, 'complete': not hit, 'head_or_tail': 'head', 'entries_unexamined': 'unknown' if hit else 0,
                'logical_bytes_sum_files': logical if whole else None, 'blocks_x512_sum_files': blocks if whole else None,
                'logical_bytes_sum_examined': logical, 'blocks_x512_sum_examined': blocks, 'dir_blocks_x512': d.st_blocks * 512,
                'note': 'lstat only; contents are read only for the named files below'}
    item(S, 'stat_table', table)
    item(S, PRODUCT_TEXT, lambda: safe_text(pdir + '/' + PRODUCT_TEXT))
    files_hashed, bytes_read, bytes_hashed, not_hashed = 0, 0, 0, 0
    incomplete, reason_counts = [], {}

    def note_incomplete(name, reason):
        reason_counts[reason] = reason_counts.get(reason, 0) + 1
        if len(incomplete) < NAMED_ROWS_CAP:
            incomplete.append({'name': name, 'reason': reason})

    def hash_one(name, cap):
        try:
            res = safe_sha(pdir + '/' + name, cap)
        except Exception as exc:
            refused = isinstance(exc, Refused)
            return dict(err(exc), sha256=None, complete=False, bytes_read=0, sha_state=NOT_CHECKED if refused else FAILED,
                        incomplete_reason='refused' if refused else 'read_failed')
        if res['incomplete_reason'] == 'over_cap':
            res['incomplete_reason'] = 'over_remaining_budget' if res['size'] <= SHA_CAP else 'over_file_cap'
        return res

    for pattern in PRODUCT_NAMED:
        if listing['state'] != PRESENT:  # no listing: nothing is known about the names, unless the root is confirmed absent
            emit(S, {'item': 'named_presence', 'pattern': pattern, 'state': listing['state'], 'matches': [],
                     'exists': False if listing['state'] == ABSENT else None, 'complete': listing['state'] == ABSENT,
                     'reason': listing['reason']})
            continue
        matches = [n for n in listing['names'] if name_matches(pattern, n)]
        if matches:
            state, exists = PRESENT, True
        elif listing['complete']:
            state, exists = ABSENT, False
        else:
            state, exists = NOT_CHECKED, None  # not among the entries examined; the rest of the directory is unknown
        emit(S, {'item': 'named_presence', 'pattern': pattern, 'state': state, 'exists': exists,
                 'matches': matches[:NAMED_ROWS_CAP], 'matches_in_examined_entries': len(matches),
                 'complete': listing['complete'] and len(matches) <= NAMED_ROWS_CAP,
                 'entries_unexamined': 0 if listing['complete'] else 'unknown'})
        for name in matches:
            if files_hashed >= HASH_FILES_CAP or bytes_read >= SHA_TOTAL_CAP:
                not_hashed += 1
                note_incomplete(name, 'hash_group_limit_reached')
                continue
            res = item(S, 'named_sha', lambda name=name: hash_one(name, min(SHA_CAP, SHA_TOTAL_CAP - bytes_read)),
                       name=name, pattern=pattern)
            files_hashed += 1
            bytes_read += res['bytes_read']
            if res['sha_state'] == 'complete':
                bytes_hashed += res['bytes_read']
            else:
                note_incomplete(name, res['incomplete_reason'])
    if listing['state'] == PRESENT:
        listing_whole, listing_problem = listing['complete'], None if listing['complete'] else 'listing_truncated'
    else:  # a root confirmed absent leaves nothing to check; any other state leaves everything unknown
        listing_whole, listing_problem = listing['state'] == ABSENT, None if listing['state'] == ABSENT else 'listing_' + listing['state']
    emit(S, {'item': 'named_hash_summary', 'files_attempted': files_hashed, 'bytes_read': bytes_read, 'bytes_hashed': bytes_hashed,
             'matched_not_hashed': not_hashed, 'state_of_not_hashed': NOT_CHECKED if not_hashed else None,
             'incomplete': incomplete, 'incomplete_reason_counts': reason_counts, 'listing_problem': listing_problem,
             'files_cap': HASH_FILES_CAP, 'bytes_cap': SHA_TOTAL_CAP,
             'bytes_cap_scope': 'this named-file hash group only; not a budget of the whole script',
             'complete': not reason_counts and listing_whole})


def s_journal_user(ctx):
    S = 'journal_user'
    boot = ctx.get('failure_boot', 'undetermined')
    if boot == 'undetermined':
        emit(S, {'skipped': True, 'state': NOT_CHECKED, 'reason': 'failure_boot undetermined'})
        return 'skipped'
    base = ['journalctl', '--user', '--boot=' + boot, '--no-pager']
    since = ['--since', WINDOW[0], '--until', WINDOW[1]]
    item(S, 'window_unit_or_keywords', lambda: journal(base + ['-o', 'short-iso-precise'] + since, USER_PATTERN, USER_LINES),
         boot=boot)
    item(S, 'unit_json', lambda: run_cmd(base + ['-o', 'json', '--user-unit=' + UNIT_FULL] + since,
                                         max_lines=LOG_LINES, max_bytes=LOG_BYTES), boot=boot)


class DmesgFilter:
    def __init__(self, w0, w1, pattern):
        self.w0, self.w1, self.pattern = w0, w1, re.compile(pattern)
        self.parsed = self.unparsed = 0
        self.first_stamp = None
        self.first_unparsed = False

    def __call__(self, text):
        m = DMESG_TS.match(text)
        ts = None
        if m:
            try:
                ts = time.mktime(time.strptime(' '.join(m.group(1).split()), '%a %b %d %H:%M:%S %Y'))
            except ValueError:
                ts = None
        if ts is None:
            if self.parsed == 0 and self.unparsed == 0:
                self.first_unparsed = True
            self.unparsed += 1
            return False
        if self.first_stamp is None:
            self.first_stamp = m.group(1)
        self.parsed += 1
        return self.w0 <= ts <= self.w1 and bool(self.pattern.search(text[m.end():]))

    def summary(self):
        why = None
        if self.parsed == 0:
            why = 'no line had a parsable timestamp'
        elif self.first_unparsed:
            why = 'the earliest buffered line had no parsable timestamp'
        elif self.unparsed:
            why = '%d lines without a parsable timestamp' % self.unparsed
        return {'timestamps_parsed': self.parsed, 'timestamps_unparsed': self.unparsed,
                'earliest_buffer_timestamp': self.first_stamp, 'unreliable': why}


def s_journal_system(ctx):
    S = 'journal_system'
    boot = ctx.get('failure_boot', 'undetermined')
    if boot == 'undetermined':
        emit(S, {'skipped': True, 'state': NOT_CHECKED, 'reason': 'failure_boot undetermined'})
        return 'skipped'
    uid = ctx.get('uid')
    base = ['journalctl', '--boot=' + boot, '--no-pager']
    since = ['--since', WINDOW[0], '--until', WINDOW[1]]
    item(S, 'kernel_keywords', lambda: journal(base + ['-k', '-o', 'short-iso-precise'] + since, KERNEL_PATTERN,
                                               LOG_LINES), boot=boot)
    item(S, 'systemd_oomd', lambda: journal(base + ['-u', 'systemd-oomd', '-o', 'short-iso-precise'] + since, USER_PATTERN,
                                            LOG_LINES), boot=boot)
    if uid is None:
        emit(S, {'item': 'user_manager_unit', 'skipped': True, 'reason': 'uid unavailable'})
        emit(S, {'item': 'window_keywords', 'skipped': True, 'reason': 'uid unavailable'})
    else:
        item(S, 'user_manager_unit', lambda: journal(base + ['_SYSTEMD_UNIT=user@%d.service' % uid, '-o', 'short-iso-precise']
                                                     + since, USER_PATTERN, LOG_LINES), boot=boot)
        item(S, 'window_keywords', lambda: journal(base + ['-o', 'short-iso-precise'] + since, WIDE_PATTERN % uid, LOG_LINES),
             boot=boot)

    def dmesg():
        note = ('dmesg -T wall-clock times are derived from the kernel clock and may be shifted by suspend/resume; they '
                'are not a precise time proof, and the earliest buffered timestamp alone does not prove that the '
                'window is complete in the buffer')
        if not ctx.get('failure_boot_is_current'):
            return {'skipped': True, 'state': NOT_CHECKED, 'note': note,
                    'reason': 'failure boot is not confirmed to be the current boot (inherited rule 2)'}
        flt = DmesgFilter(local_epoch(WINDOW[0]), local_epoch(WINDOW[1]), DMESG_PATTERN)
        res = run_cmd(['dmesg', '-T'], max_lines=DMESG_LINES, max_bytes=LOG_BYTES, keep=flt)
        res.update(flt.summary())
        res['note'] = note
        if res['returncode'] == 0 and res['unreliable']:
            res.update(lines=[], skipped=True, state=NOT_CHECKED, reason='timestamp parsing unreliable: ' + res['unreliable'])
        return res
    item(S, 'dmesg', dmesg, boot=boot)


def s_ledger_status(ctx):
    S = 'ledger_status'
    data, meta = safe_capped(C + '/' + CONFIG_NAME, BIG_CAP * 4)
    if not meta['complete'] or sha(data) != CONFIG_SHA256:
        emit(S, {'skipped': True, 'state': NOT_CHECKED, 'reason': 'config larger than the read cap or not the bound config',
                 'config': meta, 'bound_config_sha256': CONFIG_SHA256})
        return 'skipped'
    ep = json.loads(data.decode('utf-8')).get('endpoint')
    if ep != ENDPOINT:
        emit(S, {'skipped': True, 'state': NOT_CHECKED, 'reason': 'config endpoint differs from the bound endpoint',
                 'config_endpoint': ep, 'bound_endpoint': ENDPOINT, 'config_sha256': meta['sha256_retrieved']})
        return 'skipped'
    if not stat.S_ISSOCK(check_components(ENDPOINT['path']).st_mode):
        raise Refused('ledger endpoint is not a socket: %s' % ENDPOINT['path'])
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.settimeout(60)
    s.connect(ENDPOINT['path'])
    s.sendall(STATUS_REQUEST)
    line = s.makefile('rb').readline(64 * 1024 * KIB)
    s.close()
    resp = json.loads(line)
    result = resp.get('result') or {}
    res = result.get('reservations') or []
    hit = not line.endswith(b'\n')
    rows = [r for r in res if r.get('token') == TOKEN]
    if hit:
        row_state = NOT_CHECKED
    elif resp.get('ok') is not True:
        row_state = FAILED
    else:
        row_state = PRESENT if rows else ABSENT
    emit(S, {'request': STATUS_REQUEST.decode('ascii'), 'response_bytes': len(line), 'response_sha256': sha(line),
             'response_cap_bytes': 64 * 1024 * KIB, 'cap_hit': hit, 'complete': not hit, 'head_or_tail': 'head',
             'config_sha256': meta['sha256_retrieved'], 'ok': resp.get('ok'),
             'stages_autobot_h5': (result.get('stages') or {}).get('autobot_h5'),
             'token': TOKEN, 'token_rows': rows, 'token_row_state': row_state,
             'note': 'only the row of this token and the autobot_h5 summary are output'})


BATCH_BOUND = ('batch_control_dir', 'driver_logs', 'unit_state', 'product_0001', 'journal_user', 'journal_system',
               'ledger_status')
SECTIONS = (('nvidia_smi', s_nvidia_smi), ('binding', s_binding), ('identity_time', s_identity_time),
            ('comparability', s_comparability), ('boot_binding', s_boot_binding), ('cgroup_counts', s_cgroup_counts),
            ('batch_control_dir', s_batch_control_dir), ('driver_logs', s_driver_logs), ('unit_state', s_unit_state),
            ('product_0001', s_product), ('journal_user', s_journal_user), ('journal_system', s_journal_system),
            ('ledger_status', s_ledger_status))


def main():
    ctx, outcome = {}, []
    for name, fn in SECTIONS:
        if name in BATCH_BOUND and ctx.get('identity_problems'):
            emit(name, {'refused': True, 'state': NOT_CHECKED, 'reason': 'identity constants not as pinned',
                        'problems': ctx['identity_problems']})
            outcome.append([name, 'refused'])
            continue
        try:
            outcome.append([name, fn(ctx) or 'ran'])
        except Exception as exc:
            emit(name, err(exc))
            outcome.append([name, 'error'])
    emit('done', {'sections': outcome, 'item_errors': dict(ITEM_ERRORS), 'tool_version': TOOL_VERSION,
                  'failure_boot': ctx.get('failure_boot'), 'failure_boot_is_current': ctx.get('failure_boot_is_current')})


if __name__ == '__main__':
    main()
