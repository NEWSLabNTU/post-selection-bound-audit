"""CL v0.87 one-shot read-only forensics of C-2 batch train-s02-batch-0003 (prompt v2 63b8d8ce..., approval note
dea298ef...; where they differ the note wins).  Sent on stdin to the server's  python -B -I -S -.

Output: one JSON line per row, {"section": <name>, "t_ns": ..., ...}, sections in the order of prompt v2 section 3.2.
Every section and every item inside a section has its own try/except: an exception becomes {"error": repr(exc)} and
the run goes on.  The last row is {"section": "done"}.

Read-only by construction:
  * files are opened only with mode 'rb'; directories are only listed and lstat'ed; 0.h5 is only lstat'ed;
  * every command goes through run_cmd, which accepts only the WHITELIST prefixes, refuses FORBIDDEN_ARGS and passes
    an argument list (never a shell); values substituted into commands are the integer uid, a boot id matching
    BOOT_ID_RE and nothing else (ControlGroup values are used only as cgroup file paths, after check_cgroup);
  * the only socket send is the ledger request STATUS_REQUEST (same bytes as poll_c2.py line 75);
  * commands run to completion with no timeout, so the script never signals any process, not even its own children;
  * output is bounded: general text <= 64 KiB, logs by line count (and LOG_BYTES), BATCH_RECEIPT.json and the driver
    stdout log <= 2 MiB each in base64 parts of <= 64 KiB; every capped output carries complete / cap_hit /
    head_or_tail; filtered logs keep only matching lines (non-matching lines are counted, never stored)."""
import base64
import collections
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

TOOL_VERSION = 'cl-v0.87'
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
C = P + '/runtime/task_CL75_h5_serial'
H5 = P + '/data/h5'
BATCH = 'train-s02-batch-0003'
UNIT = 'h5-train-s02-batch-0003-22dd2d1e'
RUN = 'run-1793324090858532204'
PRODUCT = 'train-s02-batch-0003-autobot-full'
COMPARE_PRODUCTS = ('train-s02-batch-0002-autobot-full', 'dev-v1-autobot-full')
DRIVER_LOG = 'driver-run-train-s02-batch-0002-1793324090620804401'
RECEIPT_SHA256 = '9af605d4580b977043d7dc200d2f4f20b50b3c68da20d610a1b36abc128c957f'
TOKENS = ('5e3dbde305b14ebca3652c817aadcb1c', '611e9a08aea748da82d08b5ffd6a941d', '973eb53b534e4845af2ae608751484f2')
CONFIG_NAME = 'serial_config_c2_v4_1.json'
ENDPOINT = {'kind': 'unix', 'path': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock'}
STATUS_REQUEST = b'{"op": "status"}\n'
NON_TERMINAL = ('ACTIVE', 'HELD')  # d_parent.py L171, serial_driver.py L843, poll_c2.py L79
PROC = '/proc'
CG_ROOT = '/sys/fs/cgroup'

KIB = 1024
TEXT_CAP = 64 * KIB
BIG_CAP = 2048 * KIB
CHUNK = 64 * KIB
LOG_BYTES = 256 * KIB
USER_LINES = 800
LOG_LINES = 400
DMESG_LINES = 200
MAPS_CAP = 16384 * KIB
LISTING_LIMIT = 5000

FAIL_WINDOW = ('2026-10-30 10:54:18', '2026-10-30 11:17:01')
WINDOW = ('2026-10-30 10:00:00', '2026-10-30 11:40:00')
NARROW = ('2026-10-30 11:10:00', '2026-10-30 11:20:00')
USER_PATTERN = UNIT + '|oom|OOM|Out of memory|Killed|killed|SIGKILL|memory pressure'
KERNEL_PATTERN = 'oom|OOM|Out of memory|Killed process|oom_reaper|' + UNIT
NARROW_PATTERN = UNIT + '|oom|OOM|Out of memory|Killed|SIGKILL|memory pressure|user@%d'
DMESG_PATTERN = 'oom|OOM|Out of memory|Killed process|oom_reaper'

WHITELIST = (('nvidia-smi',), ('date',), ('timedatectl', 'show'), ('uname', '-r'), ('unshare', '--version'),
             ('systemd-run', '--version'), ('systemctl', '--version'), ('systemctl', 'show'),
             ('systemctl', '--user', 'show'), ('systemctl', '--user', 'list-units'), ('journalctl',),
             ('oomctl', 'dump'), ('dmesg', '-T'), ('free', '-b'))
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
USER_MANAGER_PROPS = ('Version,DefaultOOMPolicy,DefaultOOMScoreAdjust,DefaultMemoryPressureThresholdUSec,'
                      'DefaultMemoryPressureWatch,DefaultTimeoutStopUSec,DefaultTasksMax')
APP_SLICE_PROPS = ('LoadState,ActiveState,ControlGroup,MemoryMax,MemoryHigh,MemorySwapMax,MemoryCurrent,'
                   'ManagedOOMMemoryPressure,ManagedOOMMemoryPressureLimit,ManagedOOMSwap,OOMPolicy,TasksMax')
USER_SERVICE_PROPS = ('LoadState,ActiveState,SubState,ControlGroup,MemoryMax,MemoryHigh,MemorySwapMax,MemoryCurrent,'
                      'ManagedOOMMemoryPressure,ManagedOOMMemoryPressureLimit,ManagedOOMSwap,OOMPolicy,OOMScoreAdjust,'
                      'TasksMax')
USER_SLICE_PROPS = ('LoadState,ActiveState,ControlGroup,MemoryMax,MemoryHigh,MemorySwapMax,ManagedOOMMemoryPressure,'
                    'ManagedOOMMemoryPressureLimit,ManagedOOMSwap,TasksMax')
CONF_SOURCES = (('/etc/systemd/oomd.conf', None), ('/etc/systemd/oomd.conf.d', ''),
                ('/usr/lib/systemd/system/user@.service.d', '.conf'), ('/etc/systemd/system/user@.service.d', '.conf'),
                ('/usr/lib/systemd/system/user-.slice.d', '.conf'), ('/etc/systemd/system/user-.slice.d', '.conf'))
CG_FILES = ('memory.events', 'memory.events.local', 'memory.oom.group', 'memory.max', 'memory.high', 'memory.swap.max',
            'memory.swap.events', 'memory.current', 'memory.peak', 'memory.pressure', 'memory.stat', 'pids.max',
            'pids.events')
CG_NOTES = {
    'memory.events': 'cumulative since this cgroup was created, includes descendants; no pre-failure baseline',
    'memory.events.local': 'cumulative since this cgroup was created, this cgroup only; no pre-failure baseline',
    'memory.swap.events': 'cumulative since this cgroup was created; no pre-failure baseline',
    'pids.events': 'cumulative since this cgroup was created; no pre-failure baseline',
    'memory.pressure': 'avg10/avg60/avg300 = rolling averages at observation time; total = cumulative stall us',
    'memory.current': 'snapshot at observation time', 'memory.peak': 'peak since this cgroup was created',
    'memory.stat': 'snapshot at observation time (some fields cumulative counters)',
    'memory.max': 'setting at observation time', 'memory.high': 'setting at observation time',
    'memory.swap.max': 'setting at observation time', 'memory.oom.group': 'setting at observation time',
    'pids.max': 'setting at observation time', 'cgroup.procs': 'line count only (no PIDs), snapshot',
    '/proc/pressure/*': 'avg = rolling averages at observation time; total = cumulative stall us since boot',
    '/proc/meminfo': 'snapshot', '/proc/loadavg': 'snapshot', '/proc/sys/vm/overcommit_memory': 'setting'}

ITEM_ERRORS = collections.Counter()


def emit(section, row=None, **kw):
    out = {'section': section, 't_ns': time.time_ns()}
    if row:
        out.update(row)
    out.update(kw)
    sys.stdout.write(json.dumps(out, sort_keys=True, ensure_ascii=True, default=repr) + '\n')
    sys.stdout.flush()


def err(exc):
    out = {'error': repr(exc)}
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
        ITEM_ERRORS[section] += 1
        row.update(err(exc))
        emit(section, row)
        return None
    if res is not None:
        row.update(res)
    emit(section, row)
    return res


def sha(data):
    return hashlib.sha256(data).hexdigest()


# ---------------------------------------------------------------- bounded reads (mode 'rb' only)

def read_capped(path, cap=TEXT_CAP, part='head'):
    with open(path, 'rb') as fh:
        st = os.fstat(fh.fileno())
        regular = stat.S_ISREG(st.st_mode)
        if part == 'tail' and regular and st.st_size > cap:
            fh.seek(st.st_size - cap)
            data, hit = fh.read(cap), True
        else:
            data = fh.read(cap + 1)
            hit = len(data) > cap
            data = data[:cap]
            if part == 'tail' and hit:  # not a regular file: only its head can be bounded
                part = 'head'
    return data, {'path': path, 'size': st.st_size if regular else None, 'regular': regular, 'cap_bytes': cap,
                  'retrieved_bytes': len(data), 'complete': not hit, 'cap_hit': hit, 'head_or_tail': part,
                  'sha256_retrieved': sha(data)}


def text_of(path, cap=TEXT_CAP, part='head'):
    data, meta = read_capped(path, cap, part)
    meta['text'] = data.decode('utf-8', 'replace')
    return meta


def head_lines(path, n, cap=TEXT_CAP):
    data, meta = read_capped(path, cap, 'head')
    lines = data.split(b'\n')
    if lines and lines[-1] == b'':
        lines.pop()
    elif not meta['complete'] and lines:
        lines.pop()  # cut by the cap: the last piece is not a whole line
    got = lines[:n]
    ok = len(got) == n or meta['complete']
    meta.update(lines_requested=n, lines=[l.decode('utf-8', 'replace') for l in got], lines_returned=len(got),
                bytes_cap_hit=meta['cap_hit'], cap_hit=not ok, complete=ok)
    return meta


def tail_lines(path, n, cap=TEXT_CAP):
    data, meta = read_capped(path, cap, 'tail')
    lines = data.split(b'\n')
    if lines and lines[-1] == b'':
        lines.pop()
    if not meta['complete'] and lines:
        lines.pop(0)  # the read started inside a line
    got = lines[-n:] if n else []
    ok = len(got) == n or meta['complete']
    meta.update(lines_requested=n, lines=[l.decode('utf-8', 'replace') for l in got], lines_returned=len(got),
                bytes_cap_hit=meta['cap_hit'], cap_hit=not ok, complete=ok)
    return meta


def chunked(section, name, path, part):
    """<= BIG_CAP of one named file as base64 parts of <= CHUNK bytes, plus a header and a closing summary."""
    data, meta = read_capped(path, BIG_CAP, part)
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


def walk_listing(root):
    os.lstat(root)  # a missing root raises here instead of yielding nothing
    rows, errors, hit = [], [], False
    for base, dirs, files in os.walk(root, onerror=errors.append):
        dirs.sort()
        for name in sorted(dirs) + sorted(files):
            full = os.path.join(base, name)
            try:
                s = os.lstat(full)
                rows.append({'rel': os.path.relpath(full, root), 'type': kind_of(s.st_mode), 'size': s.st_size,
                             'mtime_ns': s.st_mtime_ns})
            except OSError as exc:
                rows.append({'rel': os.path.relpath(full, root), **err(exc)})
            if len(rows) >= LISTING_LIMIT:
                hit = True
                break
        if hit:
            break
    return {'root': root, 'entries': rows, 'walk_errors': [repr(e) for e in errors], 'cap_hit': hit,
            'complete': not hit and not errors, 'head_or_tail': 'head'}


def names_of(path):
    names = sorted(os.listdir(path))
    hit = len(names) > LISTING_LIMIT
    return {'path': path, 'names': names[:LISTING_LIMIT], 'count': len(names), 'cap_hit': hit, 'complete': not hit,
            'head_or_tail': 'head'}


def name_size(path):
    names = sorted(os.listdir(path))
    rows = []
    for name in names[:LISTING_LIMIT]:
        s = os.lstat(os.path.join(path, name))
        rows.append([name, s.st_size, kind_of(s.st_mode)])
    hit = len(names) > LISTING_LIMIT
    return {'path': path, 'entries': rows, 'count': len(names), 'cap_hit': hit, 'complete': not hit, 'head_or_tail': 'head'}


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
    proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            close_fds=True, env=env)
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
    """Approval note item 4: a ControlGroup used as a path must sit under /user.slice/user-<uid>.slice (the slice itself
    or below it), contain no '..', no whitespace and no shell metacharacters."""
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


# ---------------------------------------------------------------- sections (prompt v2 section 3.2 order)

def s_nvidia_smi(ctx):
    S = 'nvidia_smi'
    item(S, 'nvidia-smi', lambda: run_cmd(['nvidia-smi']))
    item(S, 'query-compute-apps', lambda: run_cmd(['nvidia-smi', '--query-compute-apps=pid,process_name,used_memory',
                                                   '--format=csv']))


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
    item(S, 'timedatectl', lambda: run_cmd(['timedatectl', 'show']))
    item(S, '/etc/timezone', lambda: text_of('/etc/timezone') if os.path.lexists('/etc/timezone') else {'exists': False})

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
    item(S, '/etc/os-release', lambda: text_of('/etc/os-release'))
    item(S, 'systemctl_version', lambda: run_cmd(['systemctl', '--version']))
    item(S, 'unshare_version', lambda: run_cmd(['unshare', '--version']))
    item(S, 'systemd_run_version', lambda: run_cmd(['systemd-run', '--version']))

    def self_cgroup():
        meta = text_of(PROC + '/self/cgroup')
        ctx['self_cgroup'] = meta['text']
        return meta
    item(S, '/proc/self/cgroup', self_cgroup)
    item(S, '/proc/swaps', lambda: text_of(PROC + '/swaps'))
    item(S, 'free', lambda: run_cmd(['free', '-b']))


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
               'rule': 'prompt v2 3.2 #3 + approval note item 1: current boot if it started before the window start '
                       'and no readable list-boots shows a later boot (the current boot must appear in a readable '
                       'list); otherwise the one listed boot covering the window; otherwise undetermined',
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


def file_tail_or_stat(full):
    s = os.lstat(full)
    if not stat.S_ISREG(s.st_mode):
        return {'stat': stat_row(os.path.basename(full), s)}
    meta = text_of(full, TEXT_CAP, 'tail')
    meta['stat'] = stat_row(os.path.basename(full), s)
    return meta


def s_batch_control_dir(ctx):
    S = 'batch_control_dir'
    bdir = C + '/' + BATCH
    rdir = bdir + '/' + RUN
    item(S, 'listing', lambda: walk_listing(bdir))

    def receipt():
        data, meta = chunked(S, 'BATCH_RECEIPT.json', rdir + '/BATCH_RECEIPT.json', 'head')
        whole = meta['sha256_retrieved'] if meta['complete'] else None
        return {'kind': 'sha_check', 'registered_sha256': RECEIPT_SHA256, 'sha256_whole_file': whole,
                'equal_to_registered': whole == RECEIPT_SHA256, 'complete': meta['complete'], 'cap_hit': meta['cap_hit'],
                'head_or_tail': meta['head_or_tail']}
    item(S, 'BATCH_RECEIPT.json', receipt)
    res = item(S, 'run_dir_names', lambda: names_of(rdir))
    for name in (res or {}).get('names', []):
        if name != 'BATCH_RECEIPT.json':
            item(S, 'run_dir_file', lambda full=rdir + '/' + name: file_tail_or_stat(full), name=name)
    item(S, 'C_top_names', lambda: names_of(C))
    item(S, 'batch_0002_top_names', lambda: names_of(C + '/train-s02-batch-0002'))


def s_driver_logs(ctx):
    S = 'driver_logs'

    def stdout_log():
        data, meta = chunked(S, DRIVER_LOG + '.stdout.log', C + '/' + DRIVER_LOG + '.stdout.log', 'tail')
        return {'kind': 'chunked_done', 'complete': meta['complete'], 'cap_hit': meta['cap_hit'],
                'head_or_tail': meta['head_or_tail'], 'sha256_retrieved': meta['sha256_retrieved'],
                'lines_in_retrieved': data.count(b'\n')}
    item(S, DRIVER_LOG + '.stdout.log', stdout_log)
    item(S, DRIVER_LOG + '.stderr.log', lambda: text_of(C + '/' + DRIVER_LOG + '.stderr.log', TEXT_CAP, 'tail'))

    def progress():
        data, meta = read_capped(C + '/progress.jsonl', BIG_CAP, 'head')
        lines = data.split(b'\n')
        if lines and lines[-1] == b'':
            lines.pop()
        meta.update(total_lines=len(lines) if meta['complete'] else None, lines_retrieved=len(lines),
                    line_14=lines[13].decode('utf-8', 'replace') if len(lines) >= 14 else None,
                    line_15=lines[14].decode('utf-8', 'replace') if len(lines) >= 15 else None)
        return meta
    item(S, 'progress.jsonl', progress)


def s_product(ctx):
    S = 'product_0003'
    pdir = H5 + '/' + PRODUCT

    def table():
        d = os.lstat(pdir)
        names = sorted(os.listdir(pdir))
        rows = [stat_row(name, os.lstat(pdir + '/' + name)) for name in names[:LISTING_LIMIT]]
        files = [r for r in rows if r['type'] == 'file']
        hit = len(names) > LISTING_LIMIT
        return {'dir': stat_row(PRODUCT, d), 'entries': rows, 'entry_count': len(rows), 'file_count': len(files),
                'cap_hit': hit, 'complete': not hit, 'head_or_tail': 'head',
                'logical_bytes_sum_files': sum(r['size'] for r in files),
                'blocks_x512_sum_files': sum(r['blocks_x512'] for r in files), 'dir_blocks_x512': d.st_blocks * 512,
                'note': 'stat only; 0.h5 and the other files are not read here'}
    item(S, 'stat_table', table)
    item(S, 'native.log head', lambda: head_lines(pdir + '/native.log', 20))
    item(S, 'native.log tail', lambda: tail_lines(pdir + '/native.log', 120))
    item(S, 'writer_identity.json', lambda: text_of(pdir + '/writer_identity.json'))
    item(S, 'provenance.jsonl tail', lambda: tail_lines(pdir + '/provenance.jsonl', 2, 8 * KIB))
    for name in COMPARE_PRODUCTS:
        item(S, 'compare_listing', lambda name=name: name_size(H5 + '/' + name), product=name)


def proc_uid(pid):
    with open('%s/%d/status' % (PROC, pid), 'rb') as fh:
        for line in fh.read(TEXT_CAP).split(b'\n'):
            if line.startswith(b'Uid:'):
                return int(line.split()[1])
    return None


def under(path, roots):
    return any(path == r or path.startswith(r + '/') for r in roots)


def s_own_processes(ctx):
    S = 'own_processes_and_references'
    uid = ctx['uid']
    roots = (H5 + '/' + PRODUCT, C + '/' + BATCH)
    others = vanished = own = 0
    for name in sorted((n for n in os.listdir(PROC) if n.isdigit()), key=int):
        pid = int(name)
        try:
            ruid = proc_uid(pid)
        except OSError:
            vanished += 1
            continue
        if ruid != uid:
            others += 1  # other users: out of scope, nothing else is read
            continue
        own += 1

        def one(pid=pid):
            base = '%s/%d' % (PROC, pid)
            rec, unreadable = {'pid': pid}, {}
            raw = read_capped(base + '/stat')[0].decode('utf-8', 'replace')
            rec['comm'] = raw[raw.find('(') + 1:raw.rfind(')')]
            rest = raw[raw.rfind(')') + 2:].split()
            rec.update(state=rest[0], ppid=int(rest[1]), starttime=int(rest[19]))
            rec['cgroup'] = read_capped(base + '/cgroup')[0].decode('utf-8', 'replace').strip()
            refs = []
            try:
                for fd in sorted(os.listdir(base + '/fd'), key=lambda x: int(x) if x.isdigit() else -1):
                    try:
                        target = os.readlink(base + '/fd/' + fd)
                    except OSError as exc:
                        unreadable.setdefault('fd_readlink', []).append([fd, exc.strerror])
                        continue
                    if under(target.replace(' (deleted)', ''), roots):
                        refs.append({'via': 'fd', 'fd': fd, 'target': target})
            except OSError as exc:
                unreadable['fd'] = repr(exc)
            try:
                maps, mmeta = read_capped(base + '/maps', MAPS_CAP)
                if mmeta['cap_hit']:
                    unreadable['maps_cap_hit'] = True
                for line in maps.decode('utf-8', 'replace').split('\n'):
                    fields = line.split(None, 5)
                    if len(fields) == 6 and under(fields[5].replace(' (deleted)', ''), roots):
                        refs.append({'via': 'maps', 'path': fields[5]})
            except OSError as exc:
                unreadable['maps'] = repr(exc)
            rec['references'] = refs
            rec['cgroup_contains_unit'] = UNIT in rec['cgroup']
            if refs or rec['cgroup_contains_unit']:
                rec['cmdline'] = [a.decode('utf-8', 'replace') for a in read_capped(base + '/cmdline')[0].split(b'\0') if a]
            rec['unreadable'] = unreadable
            return rec
        item(S, 'process', one)
    return {'own_process_count': own, 'other_users': 'out_of_scope', 'other_user_process_count': others,
            'vanished_or_unreadable_status': vanished, 'scanned_roots': list(roots),
            'note': 'own = Uid (real) in /proc/<pid>/status equals os.getuid(); cmdline only for processes with a '
                    'reference or whose cgroup contains the unit name; this script process is included'}


def oomctl_filtered(uid):
    res = run_cmd(['oomctl', 'dump'], max_bytes=4096 * KIB)
    lines = res.pop('lines')
    own = 'user-%d.slice' % uid
    kept, others, heading, branch_indent, keep_branch = [], collections.Counter(), None, None, False
    for line in lines:
        body = line.lstrip()
        indent = len(line) - len(body)
        if body.startswith('Path:'):
            branch_indent, keep_branch = indent, own in body
            if keep_branch:
                kept.append(line)
            else:
                others[str(heading)] += 1
            continue
        if branch_indent is not None and indent > branch_indent:
            if keep_branch:
                kept.append(line)
            continue
        branch_indent, keep_branch = None, False
        if indent == 0 and body.endswith(':'):
            heading = body
        kept.append(line)
    text = '\n'.join(kept)
    hit = len(text.encode('utf-8')) > TEXT_CAP
    res.update(kept_lines=kept if not hit else [], kept_text_head=text[:TEXT_CAP] if hit else None,
               other_branch_counts=dict(others), filter='global header lines plus "Path:" branches containing %s; '
               'other branches counted per heading, content not kept' % own, kept_cap_hit=hit)
    return res


def read_conf_sources():
    out, budget = [], TEXT_CAP
    for path, suffix in CONF_SOURCES:
        if suffix is None:
            files = [path] if os.path.lexists(path) else []
            if not files:
                out.append({'path': path, 'exists': False})
        else:
            if not os.path.isdir(path):
                out.append({'path': path, 'exists': False})
                continue
            files = [os.path.join(path, n) for n in sorted(os.listdir(path)) if n.endswith(suffix)]
            if not files:
                out.append({'path': path, 'exists': True, 'files': []})
        for f in files:
            try:
                if budget <= 0:
                    out.append({'path': f, 'skipped': 'combined 64 KiB budget used up', 'cap_hit': True})
                    continue
                meta = text_of(f, budget)
                budget -= meta['retrieved_bytes']
                out.append(meta)
            except OSError as exc:
                out.append(dict({'path': f}, **err(exc)))
    return {'files': out, 'combined_cap_bytes': TEXT_CAP}


def s_unit_and_manager(ctx):
    S = 'unit_and_manager'
    uid = ctx.get('uid')
    item(S, 'scope', lambda: run_cmd(['systemctl', '--user', 'show', UNIT + '.scope', '-p', SCOPE_PROPS]))
    item(S, 'list_units', lambda: run_cmd(['systemctl', '--user', 'list-units', '--all', '--no-pager', 'h5-*']))
    item(S, 'user_manager', lambda: run_cmd(['systemctl', '--user', 'show', '-p', USER_MANAGER_PROPS]))
    cg = ctx.setdefault('control_groups', {})

    def with_cg(name, argv):
        def fn():
            res = run_cmd(argv)
            value = props(res['lines']).get('ControlGroup')
            res['control_group_value'] = value
            if value:
                ok = uid is not None and check_cgroup(value, uid)
                res['control_group_check'] = 'pass' if ok else 'fail'
                cg[name] = {'value': value, 'ok': ok}
            return res
        return fn
    item(S, 'app_slice', with_cg('app_slice', ['systemctl', '--user', 'show', 'app.slice', '-p', APP_SLICE_PROPS]))
    if uid is None:
        emit(S, {'item': 'user_service', 'skipped': True, 'reason': 'uid unavailable'})
        emit(S, {'item': 'user_slice', 'skipped': True, 'reason': 'uid unavailable'})
    else:
        item(S, 'user_service', with_cg('user_service', ['systemctl', 'show', 'user@%d.service' % uid, '-p',
                                                         USER_SERVICE_PROPS]))
        item(S, 'user_slice', with_cg('user_slice', ['systemctl', 'show', 'user-%d.slice' % uid, '-p',
                                                     USER_SLICE_PROPS]))
    item(S, 'system_manager', lambda: run_cmd(['systemctl', 'show', '-p', 'Version,DefaultOOMPolicy,DefaultOOMScoreAdjust']))
    item(S, 'systemd_oomd_service', lambda: run_cmd(['systemctl', 'show', 'systemd-oomd.service', '-p',
                                                     'LoadState,ActiveState,SubState,ExecMainStartTimestamp']))
    if uid is None:
        emit(S, {'item': 'oomctl_dump', 'skipped': True, 'reason': 'uid unavailable'})
    else:
        item(S, 'oomctl_dump', lambda: oomctl_filtered(uid))
    item(S, 'config_files', read_conf_sources)


def cg_files(path):
    out = {'path': path, 'files': {}}
    for name in CG_FILES:
        f = path + '/' + name
        if not os.path.lexists(f):
            out['files'][name] = {'exists': False}
            continue
        try:
            meta = text_of(f)
            out['files'][name] = {'text': meta['text'], 'complete': meta['complete'], 'cap_hit': meta['cap_hit'],
                                  'head_or_tail': meta['head_or_tail']}
        except OSError as exc:
            out['files'][name] = err(exc)
    try:
        data, meta = read_capped(path + '/cgroup.procs', BIG_CAP)
        out['files']['cgroup.procs'] = {'line_count': data.count(b'\n'), 'complete': meta['complete'],
                                        'cap_hit': meta['cap_hit'], 'head_or_tail': 'head'}
    except OSError as exc:
        out['files']['cgroup.procs'] = err(exc)
    return out


def s_cgroup_memory(ctx):
    S = 'cgroup_memory'
    uid = ctx['uid']
    template = {'user_slice': '/user.slice/user-%d.slice' % uid,
                'user_service': '/user.slice/user-%d.slice/user@%d.service' % (uid, uid),
                'app_slice': '/user.slice/user-%d.slice/user@%d.service/app.slice' % (uid, uid)}
    self_cg = [l[3:] for l in (ctx.get('self_cgroup') or '').splitlines() if l.startswith('0::')]
    emit(S, {'item': 'path_basis', 'template': template, 'self_cgroup_v2': self_cg,
             'self_under_user_slice': bool(self_cg) and check_cgroup(self_cg[0], uid),
             'control_groups_from_unit_and_manager': ctx.get('control_groups'), 'notes': CG_NOTES})
    for level in ('user_slice', 'user_service', 'app_slice'):
        got = (ctx.get('control_groups') or {}).get(level)
        if got is not None and not got['ok']:
            emit(S, {'item': level, 'skipped': True, 'reason': 'ControlGroup failed the approval note item 4 check',
                     'raw_value': got['value']})
            continue
        rel, source = (got['value'], 'ControlGroup') if got else (template[level], 'template_uid')
        item(S, level, lambda rel=rel: cg_files(CG_ROOT + rel), path_source=source,
             equals_template=rel == template[level])
    app = (ctx.get('control_groups') or {}).get('app_slice')
    app_rel = app['value'] if app and app['ok'] else template['app_slice']
    scope = CG_ROOT + app_rel + '/' + UNIT + '.scope'

    def scope_dir():
        if not os.path.lexists(scope):
            return {'path': scope, 'exists': False}
        res = cg_files(scope)
        res['exists'] = True
        return res
    item(S, 'unit_scope', scope_dir)
    for name in ('/proc/pressure/memory', '/proc/pressure/io', '/proc/pressure/cpu', '/proc/meminfo', '/proc/loadavg',
                 '/proc/sys/vm/overcommit_memory'):
        item(S, name, lambda name=name: text_of(PROC + name[len('/proc'):]))


def s_journal_user(ctx):
    S = 'journal_user'
    boot = ctx.get('failure_boot', 'undetermined')
    if boot == 'undetermined':
        emit(S, {'skipped': True, 'reason': 'failure_boot undetermined'})
        return 'skipped'
    base = ['journalctl', '--user', '--boot=' + boot, '--no-pager']
    since = ['--since', WINDOW[0], '--until', WINDOW[1]]
    first = item(S, 'window_unit_or_keywords', lambda: journal(base + ['-o', 'short-iso-precise'] + since, USER_PATTERN,
                                                               USER_LINES), boot=boot)
    item(S, 'unit_json', lambda: run_cmd(base + ['-o', 'json', '--user-unit=' + UNIT + '.scope'] + since,
                                         max_lines=LOG_LINES, max_bytes=LOG_BYTES), boot=boot)

    def keywords():
        if first is not None and first.get('g_fallback'):
            kept = first['lines'][:LOG_LINES]
            hit = first['cap_hit'] or len(first['lines']) > LOG_LINES
            return {'reused_from': 'window_unit_or_keywords', 'note': '-g unavailable: the script-filtered output of '
                    'the first query is reused', 'lines': kept, 'cap_hit': hit, 'complete': not hit,
                    'head_or_tail': 'head'}
        return journal(base + ['-o', 'short-iso-precise'] + since, USER_PATTERN, LOG_LINES)
    item(S, 'keywords', keywords, boot=boot)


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
        emit(S, {'skipped': True, 'reason': 'failure_boot undetermined'})
        return 'skipped'
    uid = ctx.get('uid')
    base = ['journalctl', '--boot=' + boot, '--no-pager']
    since = ['--since', WINDOW[0], '--until', WINDOW[1]]
    item(S, 'kernel_keywords', lambda: journal(base + ['-k', '-o', 'short-iso-precise'] + since, KERNEL_PATTERN,
                                               LOG_LINES), boot=boot)
    item(S, 'systemd_oomd', lambda: run_cmd(base + ['-u', 'systemd-oomd', '-o', 'short-iso-precise'] + since,
                                            max_lines=LOG_LINES, max_bytes=LOG_BYTES), boot=boot)
    if uid is None:
        emit(S, {'item': 'user_manager_unit', 'skipped': True, 'reason': 'uid unavailable'})
        emit(S, {'item': 'narrow_keywords', 'skipped': True, 'reason': 'uid unavailable'})
    else:
        item(S, 'user_manager_unit', lambda: run_cmd(base + ['_SYSTEMD_UNIT=user@%d.service' % uid, '-o',
                                                             'short-iso-precise'] + since, max_lines=LOG_LINES,
                                                     max_bytes=LOG_BYTES), boot=boot)
        item(S, 'narrow_keywords', lambda: journal(base + ['-o', 'short-iso-precise', '--since', NARROW[0], '--until',
                                                           NARROW[1]], NARROW_PATTERN % uid, LOG_LINES), boot=boot)

    def dmesg():
        note = ('dmesg -T wall-clock times are derived from the kernel clock and may be shifted by suspend/resume; they '
                'are not a precise time proof, and the earliest buffered timestamp alone does not prove that the '
                'window is complete in the buffer')
        if not ctx.get('failure_boot_is_current'):
            return {'skipped': True, 'reason': 'failure boot is not confirmed to be the current boot (approval note '
                    'item 2)', 'note': note}
        flt = DmesgFilter(local_epoch(WINDOW[0]), local_epoch(WINDOW[1]), DMESG_PATTERN)
        res = run_cmd(['dmesg', '-T'], max_lines=DMESG_LINES, max_bytes=LOG_BYTES, keep=flt)
        res.update(flt.summary())
        res['note'] = note
        if res['returncode'] == 0 and res['unreliable']:
            res.update(lines=[], skipped=True, reason='timestamp parsing unreliable: ' + res['unreliable'])
        return res
    item(S, 'dmesg', dmesg, boot=boot)


def s_ledger_status(ctx):
    S = 'ledger_status'
    data, meta = read_capped(C + '/' + CONFIG_NAME, BIG_CAP * 4)
    if not meta['complete']:
        emit(S, {'skipped': True, 'reason': 'config larger than the read cap', 'config': meta})
        return 'skipped'
    ep = json.loads(data.decode('utf-8')).get('endpoint')
    if ep != ENDPOINT:
        emit(S, {'skipped': True, 'reason': 'config endpoint differs from the bound endpoint', 'config_endpoint': ep,
                 'bound_endpoint': ENDPOINT, 'config_sha256': meta['sha256_retrieved']})
        return 'skipped'
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.settimeout(60)
    s.connect(ENDPOINT['path'])
    s.sendall(STATUS_REQUEST)
    line = s.makefile('rb').readline(64 * 1024 * KIB)
    s.close()
    resp = json.loads(line)
    result = resp.get('result') or {}
    res = result.get('reservations') or []
    counts = collections.Counter(r.get('state') for r in res if r.get('state') in NON_TERMINAL)
    hit = not line.endswith(b'\n')
    emit(S, {'request': STATUS_REQUEST.decode('ascii'), 'response_bytes': len(line), 'response_sha256': sha(line),
             'response_cap_bytes': 64 * 1024 * KIB, 'cap_hit': hit, 'complete': not hit, 'head_or_tail': 'head',
             'config_sha256': meta['sha256_retrieved'], 'ok': resp.get('ok'),
             'inflight_unwritten_bytes': result.get('inflight_unwritten_bytes'),
             'stages_autobot_h5': (result.get('stages') or {}).get('autobot_h5'),
             'token_rows': {t: [r for r in res if r.get('token') == t] for t in TOKENS},
             'non_terminal_counts_by_state': dict(counts),
             'non_terminal_definition': 'state in %s (d_parent.py L171, poll_c2.py L79); row contents not output'
                                        % (NON_TERMINAL,)})


SECTIONS = (('nvidia_smi', s_nvidia_smi), ('identity_time', s_identity_time), ('boot_binding', s_boot_binding),
            ('batch_control_dir', s_batch_control_dir), ('driver_logs', s_driver_logs), ('product_0003', s_product),
            ('own_processes_and_references', s_own_processes), ('unit_and_manager', s_unit_and_manager),
            ('cgroup_memory', s_cgroup_memory), ('journal_user', s_journal_user), ('journal_system', s_journal_system),
            ('ledger_status', s_ledger_status))


def main():
    ctx, outcome = {}, []
    for name, fn in SECTIONS:
        try:
            summary = fn(ctx)
            if isinstance(summary, dict):
                emit(name, dict(summary, item='summary'))
                summary = None
            outcome.append([name, summary or 'ran'])
        except Exception as exc:
            emit(name, err(exc))
            outcome.append([name, 'error'])
    emit('done', {'sections': outcome, 'item_errors': dict(ITEM_ERRORS), 'tool_version': TOOL_VERSION,
                  'failure_boot': ctx.get('failure_boot'), 'failure_boot_is_current': ctx.get('failure_boot_is_current')})


if __name__ == '__main__':
    main()
