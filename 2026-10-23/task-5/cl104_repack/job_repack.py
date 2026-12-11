#!/usr/bin/env python3
"""CL106r1 repack job: the detached job one start runner launches.  Phase pilot repacks the pilot root and compares the
real read path; phase rest repacks the other roots in roots-table order.  One reservation at a time.

argv: job_repack.py JOB_DIR   (JOB_DIR/job.json is the job payload the start runner wrote)
Writes only: JOB_DIR/{rows.jsonl, terminal.json, order_only.jsonl, order_only.stderr}, <write_domain>/{done,verify,pilot}/...,
and through repack_h5 one <out_base>/<root_id>/ per root.  Deletes nothing, signals nothing, never touches a GPU.

Ledger protocol: REPORT_CL106r1.md section 1 and the reviewer's rulings on it:
* task_id <task_prefix><root_id>-<attempt>; component h5_trainorder_repack; stage autobot_h5.
* socket.setdefaulttimeout(120) in main(): ledger_client.py b048aabe sets no timeout of its own and never resets one
  (checked again at load: the client source must not contain settimeout or setblocking).
* reserve raises or times out: no retry; one status, row by task_id: ACTIVE with the same output_root, bytes, stage
  and component -> take its token; no row -> stopped_reserve_unconfirmed; any other row -> stopped_reserve_mismatch.
* after the reservation, authorize_write(0, R) as the old driver did (cl83_driver_v4_1/serial_driver.py:856-857).
* repack in this process with --max-allocated-bytes R - 256 MiB.  repack_h5 (CL104r2 a099173c) checks before every write
  (U + bound + C <= limit) and raises OverrunStop before the limit is crossed.  OverrunStop or any other error: close every
  HDF5 file, measure; <= R -> hold (terminal held); > R -> stopped_overrun_unbillable, no hold.
* verify --root counts only together with --order-only on the same roots table and manifest (CL104r2 item 13): the job
  runs --order-only in its precheck and records it in every root's progress row and done record.
* commit raises or times out: one status, row by token: COMMITTED -> success; ACTIVE -> stopped_commit_unconfirmed
  (no hold); anything else -> stopped_commit_state_unexpected.
CL106r3 (PROMPT_CL104r4_CL106r3 part B): reconcile writes the identity file before its log row; a second deadline check
right before reserve(); flock on write_domain/repack.process.lock for the process; repack_h5 output kept on failure and
occupancy around closing in every record; a zero-sample read is inconclusive, never an error.
CL106r2 (PROMPT_CL104r3_CL106r2_fix_local.md part B): the reservation identity is written to
<write_domain>/reservations/reservation_<root>.json before anything else and rides on every later terminal; a failure with
no output root makes it empty and holds that; the deadline is checked before every reservation; one exclusive lock per
phase start (<write_domain>/repack.lock.<lock_tag>); pilot validity; done records bind the roots table and manifest SHAs.
Terminal states: stopped_locked, stopped_precheck, deadline_before_<root_id>, stopped_budget_gate, stopped_reservation_busy,
stopped_reserve_unconfirmed, stopped_reserve_mismatch, stopped_reservation_record_failed, held, stopped_hold_unconfirmed,
stopped_zero_output_unsettled, stopped_overrun_unbillable, stopped_commit_unconfirmed, stopped_commit_state_unexpected,
verify_failed, deadline_after_<root_id>, pilot_completed, pilot_inconclusive, completed_verified, error.
COMMITTED only says the space is billed; it does not say the data is accepted."""
import contextlib
import ctypes
import hashlib
import importlib
import io
import json
import os
import socket
import subprocess
import sys
import time

MIB, GIB = 1 << 20, 1 << 30
CLIENT_TIMEOUT_S = 120
CHUNK = 16 << 20


class Stop(Exception):
    """The job ends in this terminal state; detail says why."""

    def __init__(self, state, **detail):
        super().__init__(state)
        self.state, self.detail = state, detail


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(CHUNK), b''):
            digest.update(block)
    return digest.hexdigest()


def write_new(path, data):
    with open(path, 'xb') as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())


def json_bytes(obj):
    return (json.dumps(obj, sort_keys=True, indent=1, default=repr) + '\n').encode('utf-8')


def tree_state(root):
    """The root itself and every entry below it, st_blocks x 512, as the ledger's _tree_state counts (81af7620 :84-110)."""
    rows, total = [], 0
    for base, dirs, names in os.walk(root):
        dirs.sort()
        for name in [''] + sorted(dirs) + sorted(names) if base == root else sorted(dirs) + sorted(names):
            path = os.path.join(base, name) if name else base
            st = os.lstat(path)
            if os.path.islink(path):
                raise RuntimeError('symlink in %s: %s' % (root, path))
            total += st.st_blocks * 512
            rows.append((os.path.relpath(path, root), st.st_size, st.st_blocks * 512, st.st_mtime_ns))
    return {'allocated_bytes': total, 'entries': len(rows), 'state_sha256': sha_bytes(json.dumps(rows).encode('utf-8'))}


def sha256_manifest(root):
    """Same definition as d_parent.sha256_manifest (1f6d777b :32-40), the commit sha256 of the old driver."""
    digest = hashlib.sha256()
    files = []
    for base, _dirs, names in os.walk(root):
        files += [os.path.join(base, n) for n in names]
    for path in sorted(files, key=lambda p: os.path.relpath(p, root).replace(os.sep, '/')):
        digest.update(os.path.relpath(path, root).replace(os.sep, '/').encode('utf-8') + b'\0')
        with open(path, 'rb') as fh:
            for block in iter(lambda: fh.read(1 << 20), b''):
                digest.update(block)
    return digest.hexdigest()


def reservation_for(orig, percent, fixed):
    """orig + (orig x percent%, rounded up to whole MiB) + fixed."""
    part = -(-orig * percent // 100)
    return orig + -(-part // MIB) * MIB + fixed


def budget_gate(status, stage, reservation, floor):
    u = status['stages'][stage]
    projected = u['committed_bytes'] + u['reserved_bytes'] + u['fixed_overhead_bytes'] + reservation
    disk = status['current_free_bytes'] - status['inflight_unwritten_bytes'] - reservation
    return {'stage': stage, 'cap_bytes': u['cap_bytes'], 'committed_bytes': u['committed_bytes'], 'reserved_bytes': u['reserved_bytes'],
            'fixed_overhead_bytes': u['fixed_overhead_bytes'], 'reservation_bytes': reservation, 'projected_bytes': projected,
            'current_free_bytes': status['current_free_bytes'], 'inflight_unwritten_bytes': status['inflight_unwritten_bytes'],
            'free_after_bytes': disk, 'floor_bytes': floor, 'ok': projected <= u['cap_bytes'] and disk >= floor}


def close_occupancy(row):
    """r3 B4: occupancy before and after closing 0.h5, as repack_h5 reports it (None when it reported nothing)."""
    if not isinstance(row, dict):
        return None
    return {k: row.get(k) for k in ('u_before_close', 'u_after_close', 'final_used_bytes', 'final_over_limit')}


def close_h5():
    """Close every HDF5 file still open in this process; returns how many were open."""
    import h5py
    ids = h5py.h5f.get_obj_ids(h5py.h5f.OBJ_ALL, h5py.h5f.OBJ_FILE)
    for fid in ids:
        h5py.File(fid).close()
    left = h5py.h5f.get_obj_count(h5py.h5f.OBJ_ALL, h5py.h5f.OBJ_FILE)
    if left:
        raise RuntimeError('%d HDF5 files still open after closing' % left)
    return len(ids)


def resident_fraction(path):
    """Share of the file's pages in the page cache, by mincore(2) over a read-only shared mapping (ctypes)."""
    libc = ctypes.CDLL(None, use_errno=True)
    libc.mmap.restype = ctypes.c_void_p
    libc.mmap.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_long]
    libc.munmap.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
    libc.mincore.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.POINTER(ctypes.c_ubyte)]
    size = os.path.getsize(path)
    page = os.sysconf('SC_PAGE_SIZE')
    pages = (size + page - 1) // page
    if pages == 0:
        return {'path': path, 'bytes': 0, 'pages': 0, 'resident_pages': 0, 'fraction': 0.0}
    fd = os.open(path, os.O_RDONLY)
    try:
        addr = libc.mmap(None, size, 1, 1, fd, 0)  # PROT_READ, MAP_SHARED
        if addr is None or addr == ctypes.c_void_p(-1).value:
            raise OSError(ctypes.get_errno(), 'mmap %s' % path)
        try:
            vec = (ctypes.c_ubyte * pages)()
            if libc.mincore(addr, size, vec) != 0:
                raise OSError(ctypes.get_errno(), 'mincore %s' % path)
            resident = sum(b & 1 for b in bytes(vec))
        finally:
            libc.munmap(addr, size)
    finally:
        os.close(fd)
    return {'path': path, 'bytes': size, 'pages': pages, 'resident_pages': resident, 'fraction': resident / pages}


def cached_kib():
    try:
        with open('/proc/meminfo', 'rb') as fh:
            text = fh.read().decode('ascii', 'replace')
    except OSError:
        return None
    rows = [line.split() for line in text.splitlines() if line.startswith('Cached:')]
    return int(rows[0][1]) if rows else None


def load_client(led):
    """ledger_client.py from its server directory, unchanged, after its SHA and the no-timeout-reset check."""
    path = os.path.join(led['client_dir'], 'ledger_client.py')
    with open(path, 'rb') as fh:
        data = fh.read()
    if sha_bytes(data) != led['client_sha256']:
        raise RuntimeError('%s: SHA-256 %s, expected %s' % (path, sha_bytes(data), led['client_sha256']))
    for word in ('settimeout', 'setblocking'):
        if word in data.decode('utf-8'):
            raise RuntimeError('%s contains %s: the default timeout could be reset' % (path, word))
    sys.path.insert(0, led['client_dir'])
    module = importlib.import_module('ledger_client')
    if os.path.realpath(module.__file__) != os.path.realpath(path):
        raise RuntimeError('ledger_client imported from %s, not %s' % (module.__file__, path))
    return module.LedgerClient(led['endpoint'])


class Job:
    def __init__(self, cfg, client=None, clock=time.monotonic, sleep=time.sleep):
        self.cfg, self.client, self.clock, self.sleep = cfg, client, clock, sleep
        self.led = cfg['ledger']
        self.jd, self.wd = cfg['job_dir'], cfg['write_domain']
        self.where = {'root': None, 'step': 'start'}
        self.orig, self.t0, self.order_only = {}, clock(), None
        self.current_reservation = None  # r2 B1: the identity every later terminal carries, until the root is done
        self.process_lock = None  # r3 B3: fd holding flock(LOCK_EX) on write_domain/repack.process.lock

    # --- records -------------------------------------------------------------------------------------------------
    def log(self, kind, **row):
        row = dict(row, kind=kind, t_unix=time.time(), elapsed_s=round(self.clock() - self.t0, 3))
        with open(os.path.join(self.jd, 'rows.jsonl'), 'ab') as fh:
            fh.write((json.dumps(row, sort_keys=True, default=repr) + '\n').encode('utf-8'))
            fh.flush()
            os.fsync(fh.fileno())
        return row

    def log_quiet(self, kind, **row):
        """A log row that must not change the outcome when the log cannot be written (failure paths)."""
        try:
            self.log(kind, **row)
        except Exception:
            pass

    def at(self, root, step):
        self.where = {'root': root, 'step': step}

    def done_path(self, rid):
        return os.path.join(self.wd, 'done', rid + '.json')

    def task_id(self, rid):
        return '%s%s-%s' % (self.led['task_prefix'], rid, self.cfg['attempt'])

    def status(self):
        return self.client.status()

    def row_by(self, status, key, value):
        rows = [r for r in status['reservations'] if r.get(key) == value]
        if len(rows) > 1:
            raise Stop('stopped_reserve_mismatch', reason='%d ledger rows with %s %s' % (len(rows), key, value))
        return rows[0] if rows else None

    # --- the run -------------------------------------------------------------------------------------------------
    def run(self):
        try:
            return self._run()
        finally:
            if self.process_lock is not None:  # r3 B3: released with the process; closed here so an in-process caller can go on
                os.close(self.process_lock)
                self.process_lock = None

    def _run(self):
        try:
            roots, todo = self.precheck()
            for n, root in enumerate(todo):
                self.one_root(root)
                if self.cfg['phase'] == 'rest' and n + 1 < len(todo) and self.clock() - self.t0 >= self.cfg['deadline_s']:
                    raise Stop('deadline_after_' + root['root_id'], remaining=[r['root_id'] for r in todo[n + 1:]],
                               deadline_s=self.cfg['deadline_s'])
            detail = {'note': 'COMMITTED is space only; acceptance needs the user-signed freeze equivalence record'}
            if self.cfg['phase'] == 'pilot':
                self.at(self.cfg['pilot_root'], 'pilot_compare')
                result = self.pilot_compare(roots)
                state = 'pilot_completed' if result['valid'] else 'pilot_inconclusive'  # r2 B5(c)
                detail['invalid_reasons'] = result['invalid_reasons']
            else:
                state = 'completed_verified'
            self.end(state, **detail)
            return 0
        except Stop as stop:
            self.end(stop.state, **stop.detail)
            return 0
        except Exception as exc:
            self.end('error', where=self.where, error='%s: %s' % (type(exc).__name__, exc))
            raise

    def end(self, state, **detail):
        record = {'state': state, 'phase': self.cfg['phase'], 'where': self.where, 'detail': detail, 't_unix': time.time(),
                  'elapsed_s': round(self.clock() - self.t0, 3), 'reservation': self.current_reservation}
        write_new(os.path.join(self.jd, 'terminal.json'), json_bytes(record))  # first: a failing log must not cost the terminal
        try:
            self.log('terminal', state=state)
        except Exception:  # the terminal file is already written and fsynced
            pass

    def acquire_process_lock(self):
        """r3 B3: an exclusive flock(LOCK_EX|LOCK_NB) on the shared write_domain/repack.process.lock for the life of the job
        process; held by anyone else -> stopped_locked.  The file is opened, never truncated or removed."""
        import fcntl
        path = os.path.join(self.wd, 'repack.process.lock')
        fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            os.close(fd)
            raise Stop('stopped_locked', lock='repack.process.lock', reason='held by another process: %r' % exc)
        self.process_lock = fd
        return {'process_lock': path, 'pid': os.getpid()}

    def acquire_lock(self):
        """r2 B4: one exclusive lock per phase start, write_domain/repack.lock.<lock_tag>, never removed.  Every other
        phase's lock must name a job that already wrote its terminal file."""
        mine = 'repack.lock.' + self.cfg['lock_tag']
        for name in sorted(os.listdir(self.wd)):
            if not name.startswith('repack.lock') or name == mine:
                continue
            try:
                with open(os.path.join(self.wd, name), 'rb') as fh:
                    other = json.loads(fh.read().decode('utf-8'))
                ended = os.path.isfile(os.path.join(other['job_dir'], 'terminal.json'))
            except (OSError, ValueError, KeyError, TypeError) as exc:
                raise Stop('stopped_locked', lock=name, reason='unreadable lock: %r' % exc)
            if not ended:
                raise Stop('stopped_locked', lock=name, reason='its job has no terminal file', other=other)
        identity = {'lock': mine, 'phase': self.cfg['phase'], 'job_dir': self.jd, 'deploy_dir': self.cfg['deploy_dir'], 'pid': os.getpid(),
                    't_unix': time.time()}
        try:
            fd = os.open(os.path.join(self.wd, mine), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o444)
        except FileExistsError:
            raise Stop('stopped_locked', lock=mine, reason='this lock already exists')
        try:
            os.write(fd, json_bytes(identity))
            os.fsync(fd)
        finally:
            os.close(fd)
        return identity

    # --- 2.1 -----------------------------------------------------------------------------------------------------
    def precheck(self):
        c = self.cfg
        self.at(None, 'precheck')
        for sub in ('done', 'verify', 'pilot', 'reservations'):
            os.makedirs(os.path.join(self.wd, sub), exist_ok=True)
        self.log('process_lock', **self.acquire_process_lock())
        self.log('lock', **self.acquire_lock())  # the per-start lock file stays as the record
        try:
            smi = subprocess.run(c['nvidia_smi'], stdin=subprocess.DEVNULL, capture_output=True, timeout=120)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise Stop('stopped_precheck', reason='nvidia-smi could not run: %r' % exc)
        self.log('nvidia_smi', returncode=smi.returncode, stdout=smi.stdout.decode('utf-8', 'replace')[-4000:],
                 stderr=smi.stderr.decode('utf-8', 'replace')[-2000:])
        if smi.returncode != 0:
            raise Stop('stopped_precheck', reason='nvidia-smi returned %d' % smi.returncode)
        try:
            if self.client is None:
                self.client = load_client(self.led)
            st = self.status()
        except Exception as exc:
            raise Stop('stopped_precheck', reason='ledger client or status', error='%s: %s' % (type(exc).__name__, exc))
        self.log('ledger_status', stage=st['stages'].get(self.led['stage']), current_free_bytes=st['current_free_bytes'],
                 inflight_unwritten_bytes=st['inflight_unwritten_bytes'],
                 non_terminal=[r for r in st['reservations'] if r['state'] in ('ACTIVE', 'HELD')])
        with open(c['roots_table'], 'rb') as fh:
            table_bytes = fh.read()
        if sha_bytes(table_bytes) != c['roots_table_sha256']:
            raise Stop('stopped_precheck', reason='roots table SHA %s' % sha_bytes(table_bytes))
        roots = json.loads(table_bytes.decode('utf-8'))['roots']
        got = sha_file(c['manifest'])
        if got != c['manifest_sha256']:
            raise Stop('stopped_precheck', reason='manifest SHA %s, expected %s' % (got, c['manifest_sha256']))
        for r in roots:
            self.at(r['root_id'], 'precheck_original')
            h5, fl = os.path.join(r['h5_dir'], '0.h5'), os.path.join(r['h5_dir'], 'file_list.pkl')
            row = {'root_id': r['root_id'], 'h5_allocated': os.stat(h5).st_blocks * 512, 'file_list_allocated': os.stat(fl).st_blocks * 512,
                   'h5_bytes': os.path.getsize(h5)}
            row.update(h5_sha_equal=sha_file(h5) == r['artifact_sha256'], file_list_sha_equal=sha_file(fl) == r['file_list_sha256'])
            self.log('original', **row)
            if not (row['h5_sha_equal'] and row['file_list_sha_equal']):
                raise Stop('stopped_precheck', reason='root %s: original SHA differs from the roots table' % r['root_id'])
            self.orig[r['root_id']] = row['h5_allocated'] + row['file_list_allocated']
        self.at(None, 'verify_order_only')
        rc, out = self.verify(['--order-only'], os.path.join(self.jd, 'order_only'))
        self.log('order_only', returncode=rc, **out)
        if rc != 0:
            raise Stop('stopped_precheck', reason='verify_repack --order-only returned %d' % rc)
        # CL104r2: --root passing does not cover the order; it counts only with --order-only passing on the same inputs.
        self.order_only = dict(out, returncode=rc, passed=True, roots_table_sha256=c['roots_table_sha256'], manifest_sha256=c['manifest_sha256'])
        self.at(None, 'precheck_outputs')
        ids = [r['root_id'] for r in roots]
        if c['pilot_root'] not in ids:
            raise Stop('stopped_precheck', reason='pilot root %s is not in the roots table' % c['pilot_root'])
        phase_roots = [r for r in roots if (r['root_id'] == c['pilot_root']) == (c['phase'] == 'pilot')]
        existing = sorted(os.listdir(c['out_base']))
        for name in existing:
            problem = self.recorded_problem(name, st, ids)
            if problem:
                raise Stop('stopped_precheck', reason='existing %s: %s' % (os.path.join(c['out_base'], name), problem))
        todo = []
        for r in phase_roots:
            if r['root_id'] in existing:
                continue
            if os.path.lexists(self.done_path(r['root_id'])):
                raise Stop('stopped_precheck', reason='root %s: a done record without its directory' % r['root_id'])
            if self.row_by(st, 'task_id', self.task_id(r['root_id'])) is not None:
                raise Stop('stopped_precheck', reason='task_id %s is already in the ledger' % self.task_id(r['root_id']))
            todo.append(r)
        self.log('precheck_passed', phase=c['phase'], skipped=[r['root_id'] for r in phase_roots if r['root_id'] in existing],
                 todo=[r['root_id'] for r in todo])
        return roots, todo

    def recorded_problem(self, name, status, ids):
        """An existing output directory is allowed only as a root this job recorded COMMITTED and verified."""
        if name not in ids:
            return 'not a root of the roots table'
        try:
            with open(self.done_path(name), 'rb') as fh:
                rec = json.loads(fh.read().decode('utf-8'))
        except FileNotFoundError:
            return 'not recorded by this job as COMMITTED and verified'
        if rec.get('verify_passed') is not True:
            return 'the record does not say verified'
        bound = (self.cfg['roots_table_sha256'], self.cfg['manifest_sha256'])  # r2 B6
        if (rec.get('roots_table_sha256'), rec.get('manifest_sha256')) != bound:
            return 'the record names roots table / manifest %s / %s, bound %s / %s' % (
                rec.get('roots_table_sha256'), rec.get('manifest_sha256'), bound[0], bound[1])
        row = self.row_by(status, 'token', rec.get('token'))
        out = os.path.realpath(os.path.join(self.cfg['out_base'], name))
        if not row or row['state'] != 'COMMITTED' or row['task_id'] != rec.get('task_id') or row['output_root'] != out:
            return 'ledger row %r does not match the record' % (row,)
        return None

    # --- 2.2 -----------------------------------------------------------------------------------------------------
    def reservation(self, orig):
        m = self.cfg['margin']
        return reservation_for(orig, m['percent'], m['fixed_bytes'])

    def limit(self, reservation):
        return reservation - self.cfg['margin']['limit_headroom_bytes']

    def one_root(self, r):
        c, rid = self.cfg, r['root_id']
        out = os.path.join(c['out_base'], rid)
        task_id, reservation = self.task_id(rid), self.reservation(self.orig[rid])
        limit, steps = self.limit(reservation), {}
        if self.clock() - self.t0 >= c['deadline_s']:  # r2 B3: before every reservation, the first one too
            raise Stop('deadline_before_' + rid, deadline_s=c['deadline_s'], elapsed_s=round(self.clock() - self.t0, 3))
        t = self.clock()
        self.at(rid, 'status_gate')
        st = self.status()
        gate = budget_gate(st, self.led['stage'], reservation, self.led['floor_bytes'])
        self.log('budget_gate', root_id=rid, **gate)
        if not gate['ok']:
            raise Stop('stopped_budget_gate', root=rid, gate=gate)
        busy = [x for x in st['reservations'] if x['task_id'].startswith(self.led['task_prefix']) and x['state'] in ('ACTIVE', 'HELD')]
        if busy:
            raise Stop('stopped_reservation_busy', root=rid, rows=busy)
        steps['status_s'], t = self.clock() - t, self.clock()
        if self.clock() - self.t0 >= c['deadline_s']:  # r3 B2: again right before reserve(), after the status read
            raise Stop('deadline_before_' + rid, deadline_s=c['deadline_s'], elapsed_s=round(self.clock() - self.t0, 3), after='status')
        self.at(rid, 'reserve')
        reconciled = None
        try:
            res = self.client.reserve(task_id=task_id, stage=self.led['stage'], component=self.led['component'], output_root=out,
                                      bytes_requested=reservation)
            token, how = res['token'], 'reply'
        except Exception as exc:
            reconciled = self.reconcile_reserve(task_id, out, reservation, exc)  # r3 B1: returns, logs nothing
            token, how = reconciled['row']['token'], 'status'
        steps['reserve_s'], t = self.clock() - t, self.clock()
        identity = {'root_id': rid, 'task_id': task_id, 'token': token, 'reservation_bytes': reservation, 'output_root': out,
                    'confirmed_by': how}
        self.at(rid, 'reservation_record')
        try:  # r2 B1: the identity is on disk before anything else happens
            write_new(os.path.join(self.wd, 'reservations', 'reservation_%s.json' % rid), json_bytes(identity))
        except Exception as exc:
            raise Stop('stopped_reservation_record_failed', root=rid, token=token, task_id=task_id, reservation_bytes=reservation,
                       error='%s: %s' % (type(exc).__name__, exc))
        self.current_reservation = identity
        try:
            if reconciled is not None:  # r3 B1: logged only after the identity file is on disk
                self.log('reserve_reconciled', task_id=task_id, reserve_error=reconciled['reserve_error'], row=reconciled['row'])
            self.log('reserved', limit_bytes=limit, **identity)
            self.at(rid, 'authorize_write')
            self.client.authorize_write(token=token, actual_written_bytes=0, next_write_bytes=reservation)  # serial_driver.py:856-857
            self.at(rid, 'repack')
            row = self.repack(rid, limit)
            steps['repack_s'], t = self.clock() - t, self.clock()
            self.at(rid, 'measure')
            first = tree_state(out)
            self.sleep(c['settle_s'])
            second = tree_state(out)
            if first != second:
                raise RuntimeError('root %s: the new tree changed between two snapshots' % rid)
            actual = second['allocated_bytes']
            if actual > reservation:
                raise RuntimeError('root %s: %d B allocated, reservation %d B' % (rid, actual, reservation))
            manifest = sha256_manifest(out)
            file_list_alloc = os.lstat(os.path.join(out, 'file_list.pkl')).st_blocks * 512
            steps['measure_s'], t = self.clock() - t, self.clock()
        except Exception as exc:
            self.write_failure(rid, token, out, reservation, exc)
        self.at(rid, 'commit')
        try:
            commit = self.client.commit(token=token, actual_allocated_bytes=actual, artifact_path=out, sha256=manifest)
            how = 'reply'
        except Exception as exc:
            commit, how = self.reconcile_commit(rid, token, exc), 'status'
        steps['commit_s'], t = self.clock() - t, self.clock()
        self.log('committed', root_id=rid, token=token, actual_bytes=actual, manifest_sha256=manifest, confirmed_by=how, result=commit)
        self.at(rid, 'verify_root')
        rc, vout = self.verify(['--root', rid], os.path.join(self.wd, 'verify', rid))
        steps['verify_s'] = self.clock() - t
        progress = {'root_id': rid, 'task_id': task_id, 'token': token, 'reservation_bytes': reservation, 'limit_bytes': limit,
                    'roots_table_sha256': c['roots_table_sha256'], 'manifest_sha256': c['manifest_sha256'],
                    'actual_bytes': actual, 'steps_s': {k: round(v, 3) for k, v in steps.items()},
                    'repack': {k: row.get(k) for k in ('samples', 'src_h5_bytes', 'new_h5_bytes', 'new_h5_sha256', 'sha_check_s',
                                                       'sha_check_read_mb_s', 'copy_s', 'copy_write_mb_s', 'hdf5_version', 'limit_bytes',
                                                       'gate_checks', 'max_used_bytes', 'max_check_bytes', 'final_used_bytes',
                                                       'u_before_close', 'u_after_close', 'new_file_list_bytes')},
                    'file_list_allocated_bytes': file_list_alloc, 'occupancy_close': close_occupancy(row),
                    'order_only_same_inputs': self.order_only,
                    'repack_mb_s': round(row['new_h5_bytes'] / 1e6 / steps['repack_s'], 2) if steps['repack_s'] else None,
                    'verify': dict(vout, returncode=rc, passed=rc == 0), 'ledger': 'COMMITTED (space only, not data acceptance)'}
        self.log('root_end', **progress)
        if rc != 0:
            raise Stop('verify_failed', root=rid, verify=progress['verify'], kept=out)
        write_new(self.done_path(rid), json_bytes(dict(progress, verify_passed=True)))
        self.current_reservation = None

    def reconcile_reserve(self, task_id, out, reservation, exc):
        error = '%s: %s' % (type(exc).__name__, exc)
        try:
            st = self.status()
        except Exception as e2:
            raise Stop('stopped_reserve_unconfirmed', task_id=task_id, reserve_error=error, status_error=repr(e2))
        row = self.row_by(st, 'task_id', task_id)
        if row is None:
            raise Stop('stopped_reserve_unconfirmed', task_id=task_id, reserve_error=error, written_bytes=0)
        want = {'state': 'ACTIVE', 'output_root': os.path.realpath(out), 'reserved_bytes': reservation,
                'stage': self.led['stage'], 'component': self.led['component']}
        diff = {k: [row.get(k), v] for k, v in want.items() if row.get(k) != v}
        if diff:
            raise Stop('stopped_reserve_mismatch', task_id=task_id, reserve_error=error, row=row, differs=diff)
        return {'row': row, 'reserve_error': error}

    def reconcile_commit(self, rid, token, exc):
        error = '%s: %s' % (type(exc).__name__, exc)
        try:
            row = self.row_by(self.status(), 'token', token)
        except Stop:
            raise
        except Exception as e2:
            raise Stop('stopped_commit_unconfirmed', root=rid, token=token, commit_error=error, status_error=repr(e2))
        state = row and row['state']
        if state == 'COMMITTED':
            self.log('commit_reconciled', root_id=rid, commit_error=error, row=row)
            return {'reconciled_row': row}
        if state == 'ACTIVE':
            raise Stop('stopped_commit_unconfirmed', root=rid, token=token, commit_error=error, row=row)
        raise Stop('stopped_commit_state_unexpected', root=rid, token=token, commit_error=error, row=row)

    def write_failure(self, rid, token, out, reservation, exc):
        """OverrunStop or any error after the reservation: close HDF5, measure, then hold only if it fits.  r2 B2: with no
        output root yet, an empty one is made first, so the hold has a root and close_held can work on it later.
        repack_h5 f2eab39b (CL104r3): ProfileStop comes before anything is written, and OverrunStop can come before the
        root directory exists (C + 1 MiB > limit): both take the empty-root-and-hold path.  OverrunStop with
        final_over_limit comes after the files are written and kept: measured, held only if <= R."""
        closed = close_h5()
        made_empty = False
        if not os.path.isdir(out):
            try:
                os.mkdir(out)
                made_empty = True
            except Exception as e2:
                raise Stop('stopped_zero_output_unsettled', root=rid, token=token, reservation_bytes=reservation,
                           error='%s: %s' % (type(exc).__name__, exc), mkdir_error='%s: %s' % (type(e2).__name__, e2))
        actual = tree_state(out)['allocated_bytes']
        detail = {'root': rid, 'token': token, 'reservation_bytes': reservation, 'actual_bytes': actual, 'step': self.where['step'],
                  'error': '%s: %s' % (type(exc).__name__, exc), 'error_type': type(exc).__name__,
                  'overrun_stop': type(exc).__name__ == 'OverrunStop', 'profile_stop': type(exc).__name__ == 'ProfileStop',
                  'h5_files_closed': closed, 'kept': out, 'empty_root_made': made_empty,
                  'overrun_result': getattr(exc, 'result', None),  # r3 B4: OverrunStop.result (final_over_limit: the whole row)
                  'occupancy_close': close_occupancy(getattr(exc, 'result', None))}
        self.log_quiet('write_failure', **detail)
        if actual > reservation:
            raise Stop('stopped_overrun_unbillable', **detail)
        try:
            held = self.client.hold(token=token, actual_written_bytes=actual, reason=detail['error'][:1000])
        except Exception as e2:
            try:
                row = self.row_by(self.status(), 'token', token)
            except Exception as e3:
                row = 'status unavailable: %r' % e3
            raise Stop('stopped_hold_unconfirmed', hold_error='%s: %s' % (type(e2).__name__, e2), ledger_row=row, **detail)
        raise Stop('held', hold=held, **detail)

    def repack(self, rid, limit):
        """r3 B4: on any error, repack_h5's stdout and stderr are kept in <job_dir>/repack_<root>.out, then the error goes on."""
        import repack_h5
        c, out, err = self.cfg, io.StringIO(), io.StringIO()
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                repack_h5.main([c['roots_table'], c['roots_table_sha256'], c['manifest'], c['manifest_sha256'], c['out_base'],
                                '--root', rid, '--max-allocated-bytes', str(limit)])
        except Exception as exc:
            text = '# error %s: %s\n# stdout\n%s# stderr\n%s' % (type(exc).__name__, exc, out.getvalue(), err.getvalue())
            try:
                write_new(os.path.join(self.jd, 'repack_%s.out' % rid), text.encode('utf-8'))
            except Exception as e2:
                exc.repack_out_error = repr(e2)
            raise
        rows = [json.loads(line) for line in out.getvalue().splitlines()]
        return next(r for r in rows if r.get('root_id') == rid)

    def verify(self, mode, stem):
        c = self.cfg
        argv = [c['python'], '-B', c['verify_script'], c['roots_table'], c['roots_table_sha256'], c['manifest'], c['manifest_sha256'],
                c['out_base']] + mode
        with open(stem + '.jsonl', 'xb') as out, open(stem + '.stderr', 'xb') as err:
            rc = subprocess.run(argv, stdin=subprocess.DEVNULL, stdout=out, stderr=err).returncode
        with open(stem + '.jsonl', 'rb') as fh:
            data = fh.read()
        lines = data.decode('utf-8', 'replace').splitlines()
        return rc, {'argv': argv, 'output': stem + '.jsonl', 'output_sha256': sha_bytes(data), 'last_line': lines[-1] if lines else None}

    # --- 2.3 -----------------------------------------------------------------------------------------------------
    def evict(self, roots):
        """Read other roots' 0.h5 in table order, whole files, until evict_bytes have been read."""
        want, done, files = self.cfg['pilot']['evict_bytes'], 0, []
        t0 = time.perf_counter()
        for r in roots:
            if done >= want:
                break
            path = os.path.join(r['h5_dir'], '0.h5')
            n = 0
            with open(path, 'rb') as fh:
                for block in iter(lambda: fh.read(CHUNK), b''):
                    n += len(block)
            done += n
            files.append({'path': path, 'bytes': n})
        s = time.perf_counter() - t0
        return {'files': files, 'read_bytes': done, 'wanted_bytes': want, 'reached': done >= want, 'seconds': s,
                'mb_s': done / 1e6 / s if s else None}

    def pilot_compare(self, roots):
        p, rid = self.cfg['pilot'], self.cfg['pilot_root']
        root = next(r for r in roots if r['root_id'] == rid)
        new_dir = os.path.join(self.cfg['out_base'], rid)
        new_h5, old_h5 = os.path.join(new_dir, '0.h5'), os.path.join(root['h5_dir'], '0.h5')
        others = [r for r in roots if r['root_id'] != rid]
        keys = self.manifest_keys(rid, p['samples'])
        result = {'root_id': rid, 'samples': len(keys), 'resident_limit': p['resident_limit']}
        for label, h5, override in (('new', new_h5, {'h5_dir': new_dir, 'train_data_path': 'data/%s/%s' % (rid, os.path.basename(self.cfg['out_base']))}),
                                    ('old', old_h5, {})):
            self.at(rid, 'evict_before_' + label)
            result['evict_before_' + label] = self.log('evict', before=label, **self.evict(others))
            resident = {'new': resident_fraction(new_h5), 'old': resident_fraction(old_h5)}
            resident['both_below_limit'] = all(resident[k]['fraction'] < p['resident_limit'] for k in ('new', 'old'))
            result['resident_before_' + label] = self.log('resident', before=label, **resident)
            self.at(rid, 'loader_' + label)
            just_before = lambda path=h5: resident_fraction(path)  # r2 B5(a): measured right before the timed loop starts
            result['pass_' + label] = self.log('loader_pass', file=label, **self.loader_pass(rid, override, h5, keys, just_before))
        reasons = []  # r2 B5(a)-(c)
        if len(keys) != p['samples']:
            reasons.append('the manifest gives %d keys of %s, not %d' % (len(keys), rid, p['samples']))
        for label in ('new', 'old'):
            run = result['pass_' + label]
            at_start = (run.get('resident_at_start') or {}).get('fraction')
            if at_start is None or at_start >= p['resident_limit']:
                reasons.append('%s file: %r resident when the timing started (limit %s)' % (label, at_start, p['resident_limit']))
            if run.get('samples') != p['samples'] or run.get('in_request_order') is not True:
                reasons.append('%s file: %r samples read, in request order %r; %d requested' % (
                    label, run.get('samples'), run.get('in_request_order'), p['samples']))
        result.update(valid=not reasons, invalid_reasons=reasons, primary_metric='samples_per_s',
                      mb_s_note='reference only: estimated from each file\'s own size per sample')
        result['close_increment'] = self.close_increment(rid)  # r2 B5(e)
        write_new(os.path.join(self.wd, 'pilot', 'throughput.json'), json_bytes(result))
        return result

    def close_increment(self, rid):
        """r2 B5(e), as ruled after CL104 added u_before_close / u_after_close (repack_h5 07667b93): the 0.h5 closing
        increment is u_after_close - u_before_close; the file_list occupancy is reported apart."""
        with open(self.done_path(rid), 'rb') as fh:
            done = json.loads(fh.read().decode('utf-8'))
        rep = done['repack']
        before, after, final = rep.get('u_before_close'), rep.get('u_after_close'), rep.get('final_used_bytes')
        if None in (before, after, final):
            raise RuntimeError('root %s: repack output lacks u_before_close / u_after_close / final_used_bytes' % rid)
        return {'u_before_close': before, 'u_after_close': after, 'close_increment_bytes': after - before,
                'basis': 'U (repack_h5.used_bytes) after the last flush with 0.h5 open, and after close and fsync',
                'file_list': {'allocated_bytes': done['file_list_allocated_bytes'], 'size_bytes': rep.get('new_file_list_bytes'),
                              'final_minus_u_after_close_bytes': final - after}}

    def manifest_keys(self, rid, n):
        keys = []
        with open(self.cfg['manifest'], 'rb') as fh:
            for line in fh:
                row = json.loads(line)
                if row['root_id'] == rid:
                    keys.append(row['record_key'])
                    if len(keys) == n:
                        break
        return keys

    def loader_pass(self, rid, override, h5_path, keys, just_before):
        """The rev10 read path as io_diag (cl102_postrun/io_diag.py:85-144): config, load_runtime, bound sources, read
        layout, model config, IdentityTrackingDataset, build_loader; root rid alone, its manifest order, SequentialSampler."""
        p = self.cfg['pilot']
        if p['entry_src'] not in sys.path:
            sys.path.insert(0, p['entry_src'])
        import entry_config
        import entry_determinism
        import entry_launcher
        import entry_samples
        import train_entry
        if train_entry.sha256_file(p['config']) != p['config_sha256']:
            raise RuntimeError('rev10 config %s SHA differs' % p['config'])
        with open(p['config'], 'rb') as fh:
            values = entry_config.resolve(json.loads(fh.read().decode('utf-8')), 'train')
        entry_launcher.check_code(p['entry_src'], values['entry_code_sha256'])
        found = [r for r in values['train_roots'] if r['root_id'] == rid]
        if len(found) != 1:
            raise RuntimeError('train_roots: %d entries for %s' % (len(found), rid))
        os.environ.update(values['required_process_env'])
        os.environ['CUDA_VISIBLE_DEVICES'] = ''  # no GPU is read
        rt = train_entry.load_runtime(values)
        train_entry.check_bound_sources(values)
        one = dict(values, train_roots=[dict(found[0], **override)], load_num_workers=p['workers'])
        train_entry.check_read_layout(one)
        cfg = train_entry.resolve_model_config(rt, one)
        entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)
        dataset = rt.build_dataset(cfg, val=False)
        where = {k: i for i, k in enumerate(dataset.data_loaded_keys)}
        indices = [where[k] for k in keys]
        if keys and os.path.realpath(dataset.data_loaded[keys[0]]['h5_path']) != os.path.realpath(h5_path):
            raise RuntimeError('the dataset reads %s, not %s' % (dataset.data_loaded[keys[0]]['h5_path'], h5_path))
        generator = rt.torch.Generator()
        generator.manual_seed(values['seed'])
        timed = _Timed(entry_samples.IdentityTrackingDataset(dataset))
        loader = train_entry.build_loader(rt, one, timed, indices, generator)
        sampler, batch = type(loader.sampler).__name__, loader.batch_size
        if sampler != 'SequentialSampler' or batch != p['batch'] or loader.num_workers != p['workers']:
            raise RuntimeError('loader %s batch %s workers %s' % (sampler, batch, loader.num_workers))
        cached0, seen, each = cached_kib(), [], []
        at_start = just_before()
        start = time.perf_counter()
        for out in loader:
            seen.extend(out['batch']['cl89_sample_indices'])
            each.extend(out['getitem_s'])
        wall = time.perf_counter() - start
        cached1 = cached_kib()
        n_file = len(dataset)
        dataset.close_files()
        getattr(type(dataset)._get_file, 'cache_clear', lambda: None)()
        return dict(pass_summary(seen, indices, each, wall, os.path.getsize(h5_path), n_file), h5_path=h5_path, sampler=sampler,
                    batch=batch, workers=p['workers'], resident_at_start=at_start, cached_kib_before=cached0, cached_kib_after=cached1,
                    cached_kib_delta=None if None in (cached0, cached1) else cached1 - cached0)


def pass_summary(seen, indices, each, wall, file_bytes, file_samples):
    """One timed read, summarised.  r3 B5: zero samples read gives null rates and percentiles, never an exception; the
    validity rule (exact count, request order) then marks the pass invalid."""
    each = sorted(each)
    pick = (lambda q: each[min(len(each) - 1, int(q * len(each)))]) if each else (lambda q: None)
    rate = len(seen) / wall if wall and seen else None
    est = file_bytes / file_samples * len(seen) if file_samples else None
    return {'samples': len(seen), 'requested': len(indices), 'in_request_order': list(seen) == list(indices), 'wall_s': wall,
            'samples_per_s': rate, 'mb_s_estimated': est / 1e6 / wall if wall and est else None,
            'mb_s_basis': 'reference only: this file\'s bytes / its samples x samples read',
            'getitem_p50_s': pick(0.5), 'getitem_p90_s': pick(0.9)}


class _Timed:
    """As io_diag Timed: __getitem__ time measured where it runs (the worker), returned with the item."""

    def __init__(self, tracking):
        self.tracking = tracking

    def __getitem__(self, idx):
        t0 = time.perf_counter()
        item = self.tracking[idx]
        return time.perf_counter() - t0, item

    def collate(self, items):
        return {'batch': self.tracking.collate([item for _s, item in items]), 'getitem_s': [s for s, _item in items]}


def main(argv=None):
    argv = sys.argv if argv is None else argv
    job_dir = argv[1]
    with open(os.path.join(job_dir, 'job.json'), 'rb') as fh:
        cfg = json.loads(fh.read().decode('utf-8'))
    if os.path.realpath(cfg['job_dir']) != os.path.realpath(job_dir):
        raise SystemExit('job.json names job_dir %s, argv %s' % (cfg['job_dir'], job_dir))
    socket.setdefaulttimeout(CLIENT_TIMEOUT_S)  # ruling 2: every ledger socket gets 120 s; the client sets none itself
    sys.path.insert(0, cfg['deploy_dir'])
    return Job(cfg).run()


if __name__ == '__main__':
    sys.exit(main())
