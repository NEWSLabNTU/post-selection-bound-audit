"""06 administrative observation. No top-level I/O. Only called by the reviewed single-job payload."""
import os
import stat
import sys
import time
from hashlib import sha256

class Hold(Exception):
    pass

def need(ok, code):
    if not ok:
        raise Hold(code)

def identity(path, *, api=os):
    # The custodian supplies ONE previously reviewed absolute real name. Never open it.
    need(api.path.realpath(path, strict=True) == path, 'log_path')
    st = api.stat(path, follow_symlinks=False)
    need(stat.S_ISREG(st.st_mode), 'not_regular')
    need(api.access(path, api.W_OK, effective_ids=True, follow_symlinks=False), 'log_permission')
    return dict(real=path, regular=True, writable=True, dev=st.st_dev,
                inode=st.st_ino, length=st.st_size)

def control(root, *, api=os):
    # No enumeration. Resolve each directory with O_PATH, never read control files.
    flags = api.O_DIRECTORY | api.O_NOFOLLOW | api.O_CLOEXEC | api.O_PATH
    fd = api.open('/', flags)
    try:
        for part in root.split('/')[1:]:
            nxt = api.open(part, flags, dir_fd=fd)
            api.close(fd)
            fd = nxt
        st = api.fstat(fd)
        need(api.access('.', api.W_OK | api.X_OK, dir_fd=fd, effective_ids=True), 'control_permission')
        try:
            api.stat('attempt', dir_fd=fd, follow_symlinks=False)
        except FileNotFoundError:
            pass
        else:
            raise Hold('attempt_exists')
        return dict(real=root, dev=st.st_dev, inode=st.st_ino, owner=st.st_uid,
                    mode=stat.S_IMODE(st.st_mode), writable=True, searchable=True,
                    attempt_absent=True)
    finally:
        api.close(fd)

def observation(disk, witness, cfg, path, *, inspect=control, meta=identity,
                clock=time.time_ns, io=None, system=sys, env=os.environ):
    t0 = clock()
    need(system.platform == 'linux' and system.executable == cfg['python']
         and system.flags.dont_write_bytecode and '-B' in system.orig_argv[1:]
         and system.path[:4] == [cfg['bundle']] + cfg['env']['PYTHONPATH'].split(':')
         and all(env.get(k) == v for k,v in cfg['env'].items()), 'worker_environment')
    need(disk.CONTROL == cfg['control'] and disk.PARENTS == cfg['parents'], 'route')
    head = inspect(cfg['control'])
    original = meta(path)
    allowed = cfg['runtime']
    names = set(allowed['modules']) - {'numpy','h5py'}
    need(names.isdisjoint(system.modules), 'preloaded')
    runtime = witness.measure(cfg['bundle'])
    need(names.isdisjoint(system.modules), 'business_import')
    need(runtime == allowed, 'runtime_delta')
    sample = disk.disks(cfg['parents'], cfg['control'], interval_s=1, io=io)
    need(head == inspect(cfg['control']) and head['dev'] == sample['control_dev'], 'control_change')
    need(original == meta(path), 'log_change')
    t1 = clock()
    need(t0 <= sample['rounds'][0]['at_ns'] < sample['rounds'][1]['at_ns'] <= t1, 'clock')
    return dict(kind='P06_JOIN_30J', scope=cfg['scope'], begin_ns=t0, end_ns=t1,
                control=head, disks=sample, log_meta=original, runtime_observed=runtime,
                authorization=False)

def main(cfg, path, disk_bytes, witness_bytes):
    import json, types
    try:
        need(path.startswith('/') and path == os.path.normpath(path), 'unbound')
        def module(name, raw, digest):
            need(sha256(raw).hexdigest() == digest, 'software')
            m = types.ModuleType(name)
            exec(compile(raw, name, 'exec', dont_inherit=True), vars(m))
            return m
        disk = module('disks06.py',disk_bytes,cfg['disk_pin'])
        witness = module('witness_measure.py',witness_bytes,cfg['measure_pin'])
        # Limit witness reads to approved software names. Do not import business modules.
        files = [cfg['runtime']['python'], *cfg['runtime']['modules'].values()]
        by_path = {f['path']:f['real'] for f in files}
        record = witness.file_record
        def bounded(p):
            need(str(p) in by_path and os.path.realpath(p,strict=True)==by_path[str(p)], 'origin')
            return record(p)
        witness.file_record = bounded
        reply = observation(disk, witness, cfg, path)
        raw = json.dumps(reply,sort_keys=True,separators=(',',':'),allow_nan=False)
    except Exception as exc:
        code = str(exc) if type(exc) is Hold else type(exc).__name__
        print('P06_JOIN_30J_HOLD ' + code, file=sys.stderr)
        raise SystemExit(41) from None
    print(raw)
