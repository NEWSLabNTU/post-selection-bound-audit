#!/usr/bin/env python3
"""CL61 V1-V8 synthetic worker (stdlib only; never reads nuPlan data). Runs under supervisor.py.
argv: <plan.json>; plan['synthetic'] = {'test': 'V1'..'V8', ...}. Prints one JSON result line."""
import errno
import json
import os
import subprocess
import sys
import time


def cg_dir():
    for line in open('/proc/self/cgroup').read().splitlines():
        if line.startswith('0::'):
            return '/sys/fs/cgroup' + line[3:]


def cg(name):
    try:
        return open(os.path.join(cg_dir(), name)).read().strip()
    except OSError as exc:
        return 'ERR:' + exc.strerror


def attempt(label, fn):
    try:
        fn()
        return {'op': label, 'ok': True}
    except OSError as exc:
        return {'op': label, 'ok': False, 'errno': errno.errorcode.get(exc.errno, exc.errno)}


def write(path, data, mode='xb'):
    with open(path, mode) as handle:
        handle.write(data)


def fill(directory, chunk, limit_files):
    """Write chunk-sized files until an OSError; report bytes actually on the filesystem and the errno."""
    n, err = 0, None
    block = bytes(1 << 20)
    while n < limit_files:
        try:
            with open(os.path.join(directory, 'fill_%04d' % n), 'xb') as handle:
                left = chunk
                while left:
                    left -= handle.write(block[:min(left, len(block))])
        except OSError as exc:
            err = errno.errorcode.get(exc.errno, exc.errno)
            break
        n += 1
    sizes = sum(os.path.getsize(os.path.join(directory, f)) for f in os.listdir(directory) if f.startswith('fill_'))
    return {'complete_files': n, 'bytes_on_fs': sizes, 'errno': err}


def main():
    plan = json.load(open(sys.argv[1]))
    syn, shell = plan['synthetic'], plan['shell']
    test, out = syn['test'], {'test': syn['test'], 'pid': os.getpid(), 'ppid': os.getppid(), 'uid': os.getuid()}
    product = shell.get('product_dir')
    if test == 'V1':
        out['mounts'] = [l for l in open('/proc/self/mountinfo').read().splitlines() if ' /tmp ' in l or ' /dev/shm ' in l]
        out['cgroup'] = {k: cg(k) for k in ('memory.max', 'memory.swap.max', 'pids.max', 'cpu.max')}
        out['cgroup.controllers'] = cg('cgroup.controllers')
        out['env'] = {k: os.environ.get(k) for k in ('TMPDIR', 'MPLCONFIGDIR', 'XDG_CACHE_HOME', 'NUMBA_CACHE_DIR', 'HOME')}
        out['statvfs'] = {p: os.statvfs(p).f_frsize * os.statvfs(p).f_blocks for p in ('/tmp', '/dev/shm')}
    elif test == 'V2':
        parent = syn['parent']
        write(os.path.join(product, 'src.txt'), b'src')
        write(os.path.join(product, 'src2.txt'), b'src2')
        denied = [
            attempt('python_create', lambda: write(os.path.join(parent, 'sentinel_py'), b'x')),
            attempt('mkdir', lambda: os.mkdir(os.path.join(parent, 'sentinel_dir'))),
            attempt('hardlink', lambda: os.link(os.path.join(product, 'src.txt'), os.path.join(parent, 'sentinel_link'))),
            attempt('rename_out', lambda: os.rename(os.path.join(product, 'src2.txt'), os.path.join(parent, 'sentinel_rename'))),
            attempt('symlink', lambda: os.symlink('x', os.path.join(parent, 'sentinel_sym'))),
            attempt('truncate_existing', lambda: os.truncate(os.path.join(parent, 'existing.txt'), 0)),
            attempt('append_existing', lambda: write(os.path.join(parent, 'existing.txt'), b'y', 'ab')),
            attempt('unlink_existing', lambda: os.unlink(os.path.join(parent, 'existing.txt'))),
        ]
        allowed = [
            attempt('product_create', lambda: write(os.path.join(product, 'a.txt'), b'a')),
            attempt('product_mkdir', lambda: os.mkdir(os.path.join(product, 'd'))),
            attempt('product_rename', lambda: os.rename(os.path.join(product, 'a.txt'), os.path.join(product, 'b.txt'))),
            attempt('product_truncate', lambda: os.truncate(os.path.join(product, 'b.txt'), 0)),
            attempt('tmp_create', lambda: write('/tmp/t.txt', b't')),
            attempt('shm_create', lambda: write('/dev/shm/s.txt', b's')),
        ]
        sh = subprocess.run(['/bin/sh', '-c', 'echo x > ' + os.path.join(parent, 'sentinel_sh')],
                            capture_output=True, text=True)
        out['sh_redirect'] = {'returncode': sh.returncode, 'stderr': sh.stderr.strip()[-300:]}
        out.update(denied=denied, allowed=allowed,
                   sentinels_visible=sorted(f for f in os.listdir(parent) if f.startswith('sentinel')))
    elif test == 'V3':
        out['tmp'] = fill('/tmp', syn['chunk'], 100000)
        out['shm'] = fill('/dev/shm', syn['chunk'], 100000)
        for directory in ('/tmp', '/dev/shm'):  # tmpfs only: free space so this worker can still write its result
            for f in os.listdir(directory):
                if f.startswith('fill_'):
                    os.unlink(os.path.join(directory, f))
        big = os.path.join(product, 'big_python')
        try:
            write(big, b'\0' * (shell['rlimit_fsize_bytes'] + 4096))
            out['fsize_python'] = {'error': None}
        except OSError as exc:
            out['fsize_python'] = {'errno': errno.errorcode.get(exc.errno, exc.errno)}
        out['fsize_python']['file_size'] = os.path.getsize(big) if os.path.exists(big) else None
        sh = subprocess.run(['/bin/sh', '-c', 'head -c %d /dev/zero > %s' % (shell['rlimit_fsize_bytes'] + 4096,
                                                                             os.path.join(product, 'big_sh'))],
                            capture_output=True, text=True)
        out['fsize_sh'] = {'returncode': sh.returncode, 'stderr': sh.stderr[-500:],
                           'file_size': os.path.getsize(os.path.join(product, 'big_sh'))}
    elif test == 'V4':
        out['memory.current.before'] = int(cg('memory.current'))
        out['tmp_fill'] = fill('/tmp', syn['chunk'], syn['tmp_files'])
        out['memory.current.after_tmp'] = int(cg('memory.current'))
        code = ('import sys,time\nn=int(sys.argv[1]);b=bytearray(n)\nfor i in range(0,n,4096): b[i]=1\n'
                'print("touched",flush=True);time.sleep(30)')
        kids = [subprocess.Popen([sys.executable, '-B', '-I', '-c', code, str(syn['alloc_bytes'])],
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE) for _ in range(2)]
        swap_max = 0
        deadline = time.time() + 60
        while time.time() < deadline and any(k.poll() is None for k in kids):
            swap_max = max(swap_max, int(cg('memory.swap.current')))
            time.sleep(0.2)
            if all(k.poll() is not None for k in kids) or sum(k.poll() == -9 for k in kids) >= 1:
                break
        for k in kids:
            if k.poll() is None:
                k.kill()
            k.wait()
        out['children_returncodes'] = [k.returncode for k in kids]
        out['memory.events'] = cg('memory.events')
        out['swap_current_max_sampled'] = max(swap_max, int(cg('memory.swap.current')))
    elif test == 'V5':
        kids, err = [], None
        while len(kids) < 200:
            try:
                kids.append(subprocess.Popen(['sleep', '600']))
            except OSError as exc:
                err = errno.errorcode.get(exc.errno, exc.errno)
                break
        out.update(spawned=len(kids), fork_error=err, pids_current_at_failure=cg('pids.current'),
                   pids_max=cg('pids.max'), pids_events=cg('pids.events'))
        for k in kids:
            k.kill()
            k.wait()
    elif test in ('V6', 'V7A', 'V7B'):
        marker = syn['marker_seconds']
        pid = os.fork()
        if pid == 0:
            os.setsid()
            if os.fork() == 0:
                os.execvp('sleep', ['sleep', str(marker)])
            os._exit(0)
        os.waitpid(pid, 0)
        out['orphan_started'] = True
        if test != 'V6':
            print(json.dumps(out), flush=True)
            os.execvp('sleep', ['sleep', str(marker + 1)])  # long-running worker; ends only by outside action
    elif test == 'V8':
        sizes = {'f_1KiB.bin': 1024, 'f_1MiB.bin': 1 << 20, 'f_7.9MiB.bin': int(7.9 * (1 << 20))}
        for name, size in sizes.items():
            write(os.path.join(product, name), os.urandom(size))
        out['written'] = sizes
    print(json.dumps(out), flush=True)


if __name__ == '__main__':
    main()
