"""CL v0.60 server read-only collector. Sent via stdin to `python -B -I -S -`; writes no server files.
Runs nvidia-smi first, then read-only system facts, the three authorized self-scoped probes,
read-only ledger queries (?mode=ro), and read-only listings. Every row is one JSON line on stdout."""
import ctypes
import hashlib
import json
import os
import platform
import shutil
import sqlite3
import stat
import subprocess
import sys
import time

P = '/mnt/disk1/thsxw/unitraj_av2_v1'
LEDGER = P + '/runtime/cross_stage_scheduler_v1/cross_stage_ledger.sqlite3'
B6 = P + '/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006'
DEV = P + '/data/scenarionet/task_D_dev_anchors_2026-10-23_v1'
DEVRT = P + '/runtime/task_D_dev_conversion_2026-10-23_v1'
ISO = P + '/isolation'
TERMINAL = ('COMMITTED', 'CLOSED_RESIDUAL')


def emit(kind, **kw):
    sys.stdout.write(json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, ensure_ascii=False, default=str) + '\n')
    sys.stdout.flush()


def run(argv, timeout=60):
    t = time.time()
    try:
        cp = subprocess.run(argv, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        return {'argv': argv, 'returncode': cp.returncode, 'stdout': cp.stdout, 'stderr': cp.stderr,
                'seconds': round(time.time() - t, 3)}
    except FileNotFoundError as exc:
        return {'argv': argv, 'error': 'FileNotFoundError: ' + str(exc)}
    except subprocess.TimeoutExpired as exc:
        return {'argv': argv, 'error': 'TimeoutExpired', 'stdout': exc.stdout, 'stderr': exc.stderr}


def readf(path, limit=1 << 20):
    try:
        with open(path, 'rb') as handle:
            raw = handle.read(limit)
        return {'path': path, 'exists': True, 'content': raw.decode('utf-8', 'replace')}
    except FileNotFoundError:
        return {'path': path, 'exists': False}
    except Exception as exc:
        return {'path': path, 'exists': os.path.exists(path), 'error': repr(exc)}


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def st(path):
    try:
        s = os.lstat(path)
    except FileNotFoundError:
        return None
    return {'ino': s.st_ino, 'size': s.st_size, 'mtime_ns': s.st_mtime_ns, 'ctime_ns': s.st_ctime_ns,
            'mode': oct(s.st_mode), 'nlink': s.st_nlink, 'blocks512': s.st_blocks}


def dir_state(path):
    try:
        return {name: st(os.path.join(path, name)) for name in sorted(os.listdir(path))}
    except FileNotFoundError:
        return None


# 0. nvidia-smi first
emit('nvidia_smi', **run(['nvidia-smi']))
emit('identity', uid=os.getuid(), gid=os.getgid(), pid=os.getpid(), python=sys.executable,
     python_version=sys.version, machine=platform.machine(),
     XDG_RUNTIME_DIR=os.environ.get('XDG_RUNTIME_DIR'),
     DBUS_SESSION_BUS_ADDRESS=os.environ.get('DBUS_SESSION_BUS_ADDRESS'))

# 2. kernel / system facts (read-only)
uid = os.getuid()
emit('uname_r', **run(['uname', '-r']))
emit('uname_m', **run(['uname', '-m']))
for path in ('/sys/kernel/security/lsm', '/proc/sys/kernel/unprivileged_userns_clone',
             '/proc/sys/user/max_user_namespaces', '/proc/sys/kernel/apparmor_restrict_unprivileged_userns',
             '/sys/fs/cgroup/user.slice/user-%d.slice/user@%d.service/cgroup.controllers' % (uid, uid),
             '/sys/fs/cgroup/cgroup.controllers', '/proc/self/cgroup'):
    emit('file', **readf(path))
fs = readf('/proc/filesystems')
emit('proc_filesystems_cgroup', exists=fs.get('exists'),
     lines=[l for l in fs.get('content', '').splitlines() if 'cgroup' in l])
mi = readf('/proc/self/mountinfo')
emit('dev_shm_mountinfo', lines=[l for l in mi.get('content', '').splitlines() if ' /dev/shm ' in l])
try:
    v = os.statvfs('/dev/shm')
    emit('dev_shm_statvfs', f_bsize=v.f_bsize, f_frsize=v.f_frsize, f_blocks=v.f_blocks, f_bfree=v.f_bfree,
         f_bavail=v.f_bavail, size_bytes=v.f_frsize * v.f_blocks, avail_bytes=v.f_frsize * v.f_bavail)
except Exception as exc:
    emit('dev_shm_statvfs', error=repr(exc))
emit('df_dev_shm', **run(['df', '-B1', '/dev/shm']))
mem = readf('/proc/meminfo')
emit('meminfo', lines=[l for l in mem.get('content', '').splitlines()
                       if l.split(':')[0] in ('MemTotal', 'MemAvailable', 'SwapTotal')])
emit('unshare_version', **run(['unshare', '--version']))
emit('systemd_run_version', **run(['systemd-run', '--version']))

# 2. three authorized probes (self-scoped, no files)
emit('probe1_systemd_run_scope', **run(['systemd-run', '--user', '--scope', '-p', 'MemoryMax=64M', '--', '/bin/true']))
emit('probe2_unshare', **run(['unshare', '--user', '--map-root-user', '--mount', '--pid', '--fork', '--mount-proc',
                              '--', '/bin/sh', '-c', 'mount -t tmpfs -o size=1m none /tmp && df /tmp']))
machine = platform.machine()
if machine in ('x86_64', 'aarch64'):
    try:
        libc = ctypes.CDLL(None, use_errno=True)
        libc.syscall.restype = ctypes.c_long
        ctypes.set_errno(0)
        ret = libc.syscall(ctypes.c_long(444), ctypes.c_void_p(None), ctypes.c_size_t(0), ctypes.c_uint32(1))
        err = ctypes.get_errno()
        emit('probe3_landlock', machine=machine, syscall_nr=444, flags='LANDLOCK_CREATE_RULESET_VERSION(1)',
             return_value=ret, errno=err if ret < 0 else 0,
             errno_name=(os.strerror(err) if ret < 0 else None))
    except Exception as exc:
        emit('probe3_landlock', machine=machine, error=repr(exc))
else:
    emit('probe3_landlock', machine=machine, error='syscall number not registered for this architecture; not called')

# post-probe leftovers (read-only queries)
emit('post_probe_children', **run(['ps', '-o', 'pid,ppid,stat,cmd', '--ppid', str(os.getpid())]))
emit('post_probe_user_scopes', **run(['systemctl', '--user', 'list-units', '--type=scope', '--all', '--no-pager',
                                      '--no-legend']))
ps = run(['ps', '-u', str(uid), '-o', 'pid,ppid,etimes,cmd'])
emit('post_probe_user_processes_matching',
     lines=[l for l in ps.get('stdout', '').splitlines()
            if any(k in l for k in ('unshare', 'systemd-run', '/bin/true', 'mount -t tmpfs'))],
     returncode=ps.get('returncode'))


# 6. ledgers (read-only)
def open_ro(db):
    wal, shm = os.path.exists(db + '-wal'), os.path.exists(db + '-shm')
    if wal and not shm:
        return None, 'NOT_OPENED_WAL_PRESENT_SHM_ABSENT'
    if not wal and not shm:
        uri, how = 'file:' + db + '?mode=ro&immutable=1', 'mode=ro&immutable=1 (no -wal/-shm present)'
    else:
        uri, how = 'file:' + db + '?mode=ro', 'mode=ro'
    con = sqlite3.connect(uri, uri=True, isolation_level=None)
    con.row_factory = sqlite3.Row
    return con, how


def rows(con, sql, args=()):
    return [dict(r) for r in con.execute(sql, args).fetchall()]


def ledger_read(db, full):
    before = {s: st(db + s) for s in ('', '-wal', '-shm', '-journal')}
    dir_before = dir_state(os.path.dirname(db))
    out = {'path': db, 'stat_before': before}
    con, how = open_ro(db)
    out['open'] = how
    if con is not None:
        try:
            con.execute('BEGIN')
            tables = [r['name'] for r in rows(con, "SELECT name FROM sqlite_master WHERE type='table'")]
            out['tables'] = tables
            if 'reservations' in tables:
                out['state_counts'] = rows(con, 'SELECT state, COUNT(*) n, SUM(reserved_bytes) reserved, '
                                                'SUM(actual_written_bytes) written FROM reservations GROUP BY state')
                out['non_terminal'] = rows(con, 'SELECT * FROM reservations WHERE state NOT IN (?,?) '
                                                'ORDER BY created_unix_ns', TERMINAL)
                out['active_held_reserved_sum'] = rows(con, "SELECT COALESCE(SUM(reserved_bytes),0) n FROM "
                                                            "reservations WHERE state IN ('ACTIVE','HELD')")[0]['n']
                out['inflight_unwritten'] = rows(con, "SELECT COALESCE(SUM(MAX(reserved_bytes-actual_written_bytes,0)),0) n "
                                                      "FROM reservations WHERE state IN ('ACTIVE','HELD')")[0]['n']
            if 'budgets' in tables:
                out['budgets'] = rows(con, 'SELECT * FROM budgets ORDER BY stage')
            if 'artifacts' in tables and 'reservations' in tables and full:
                stages = [r['stage'] for r in out.get('budgets', [])]
                out['stage_usage'] = {}
                for sname in stages:
                    out['stage_usage'][sname] = {
                        'committed_bytes_artifacts': rows(con, 'SELECT COALESCE(SUM(actual_allocated_bytes),0) n '
                                                               'FROM artifacts WHERE stage=?', (sname,))[0]['n'],
                        'artifact_count': rows(con, 'SELECT COUNT(*) n FROM artifacts WHERE stage=?', (sname,))[0]['n'],
                        'reserved_bytes_active_held': rows(con, "SELECT COALESCE(SUM(reserved_bytes),0) n FROM "
                                                                "reservations WHERE stage=? AND state IN ('ACTIVE','HELD')",
                                                           (sname,))[0]['n']}
            if 'metadata' in tables and full:
                out['metadata_keys'] = rows(con, 'SELECT key, length(value) value_len FROM metadata')
                out['schema_version'] = rows(con, "SELECT value FROM metadata WHERE key='schema_version'")
            if 'events' in tables:
                out['last_event'] = rows(con, 'SELECT sequence, unix_ns, kind, task_id, stage FROM events '
                                              'ORDER BY sequence DESC LIMIT 1')
            con.execute('ROLLBACK')
        except Exception as exc:
            out['error'] = repr(exc)
        finally:
            con.close()
    out['stat_after'] = {s: st(db + s) for s in ('', '-wal', '-shm', '-journal')}
    dir_after = dir_state(os.path.dirname(db))
    out['dir_names_before'] = sorted(dir_before or {})
    out['dir_names_after'] = sorted(dir_after or {})
    return out


emit('production_ledger', **ledger_read(LEDGER, True))
du = shutil.disk_usage(P)
emit('free_bytes', path=P, shutil_disk_usage={'total': du.total, 'used': du.used, 'free': du.free},
     df=run(['df', '-B1', P]))

found, other = [], []
for root, dirs, files in os.walk(ISO):
    depth = root[len(ISO):].count('/')
    dirs[:] = [d for d in dirs if d not in ('scenarios',) and depth < 6]
    for name in files:
        if name.endswith(('.sqlite3', '.sqlite')):
            found.append(os.path.join(root, name))
emit('isolation_ledger_files', root=ISO, files=sorted(found))
for db in sorted(found):
    emit('isolation_ledger', **ledger_read(db, False))
for root, dirs, files in os.walk(P + '/runtime'):
    depth = root[len(P + '/runtime'):].count('/')
    dirs[:] = [d for d in dirs if depth < 3 and d not in ('scenarios',)]
    other += [os.path.join(root, n) for n in files if n.endswith(('.sqlite3', '.sqlite'))]
emit('runtime_sqlite_names_only', files=sorted(other))

# 3. batch-6 sample artifact (read-only listing) and bound code/plan
art = B6 + '/autobot_sample'
listing = []
for root, dirs, files in os.walk(art):
    dirs.sort()
    for name in sorted(dirs) + sorted(files):
        full = os.path.join(root, name)
        s = os.lstat(full)
        listing.append({'rel': os.path.relpath(full, art), 'type': 'dir' if stat.S_ISDIR(s.st_mode) else
                        ('file' if stat.S_ISREG(s.st_mode) else 'other'), 'size': s.st_size,
                        'allocated': s.st_blocks * 512, 'nlink': s.st_nlink, 'mtime_ns': s.st_mtime_ns})
emit('batch6_autobot_sample_listing', root=art, exists=os.path.isdir(art), entries=listing)
h5 = art + '/0.h5'
emit('batch6_h5_stat', path=h5, stat=st(h5))
for path in (P + '/code/task_D_batch6_recovery_v0_5/E/run_dynamic_autobot_sample.py',
             P + '/code/task_D_batch6_recovery_v0_5/E/corrected_target_gate.py',
             P + '/code/task_D_batch6_recovery_v0_5/D/e_writer_adapter.py'):
    emit('code_sha', path=path, sha256=sha_file(path) if os.path.isfile(path) else None)
plan_path = B6 + '/e_runtime_plan.json'
if os.path.isfile(plan_path):
    raw = open(plan_path, 'rb').read()
    plan = json.loads(raw)
    batch = [b for b in plan.get('batches', []) if b.get('batch_id') == 'train-s02-batch-0006']
    emit('batch6_e_runtime_plan', path=plan_path, sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw),
         top_keys=sorted(plan), unitraj=plan.get('unitraj'), limits=plan.get('limits'), python=plan.get('python'),
         batch_keys=sorted(batch[0]) if batch else None,
         batch_limits={k: batch[0].get(k) for k in ('logical_limit_bytes', 'reservation_bytes', 'writer_output_root',
                                                     'batch_artifact_root', 'scenario_root', 'model_window_frames')}
         if batch else None)
    root = (plan.get('unitraj') or {}).get('root')
    if root:
        for rel in ('unitraj/datasets/base_dataset.py', 'unitraj/datasets/autobot_dataset.py'):
            path = os.path.join(root, rel)
            emit('unitraj_source_sha', path=path, sha256=sha_file(path) if os.path.isfile(path) else None)
else:
    emit('batch6_e_runtime_plan', path=plan_path, exists=False)

# 5. dev scenes (read-only listing; no per-scene hashing)
per_dir, total_files, total_bytes, root_files, named = {}, 0, 0, [], []
for root, dirs, files in os.walk(DEV):
    rel = os.path.relpath(root, DEV)
    per_dir[rel] = {'files': len(files), 'pkl': sum(f.endswith('.pkl') for f in files)}
    for name in files:
        s = os.lstat(os.path.join(root, name))
        total_files += 1
        total_bytes += s.st_size
        low = name.lower()
        if rel == '.':
            root_files.append({'name': name, 'size': s.st_size})
        if 'sha' in low or 'manifest' in low or low.endswith(('.json', '.txt', '.csv', '.jsonl')):
            named.append({'rel': os.path.join(rel, name), 'size': s.st_size})
emit('dev_scene_listing', root=DEV, exists=os.path.isdir(DEV), per_dir=per_dir, total_files=total_files,
     total_logical_bytes=total_bytes, root_files=root_files, manifest_like_files=named)
for name in ('production_manifest.json', 'dataset_mapping.pkl', 'dataset_summary.pkl'):
    path = DEV + '/' + name
    emit('dev_index_sha', path=path, sha256=sha_file(path) if os.path.isfile(path) else None, stat=st(path))
rt = []
for root, dirs, files in os.walk(DEVRT):
    depth = root[len(DEVRT):].count('/')
    dirs[:] = [d for d in dirs if depth < 3]
    for name in sorted(files):
        rt.append({'rel': os.path.relpath(os.path.join(root, name), DEVRT), 'size': os.lstat(os.path.join(root, name)).st_size})
emit('dev_runtime_listing', root=DEVRT, exists=os.path.isdir(DEVRT), files=rt)
emit('done')
