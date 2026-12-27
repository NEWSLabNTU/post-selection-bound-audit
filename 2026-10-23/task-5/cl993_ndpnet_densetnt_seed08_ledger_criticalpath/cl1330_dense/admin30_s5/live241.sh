set -eu
umask 077
ulimit -c 0
/usr/bin/python3 -IB - <<'LIVE_T1'

def _dense_observe(expected):
    import hashlib, json, os, pwd, socket, stat, sys, time
    from pathlib import Path
    def check(ok):
        if not ok:
            raise ValueError('T1 administrative identity unconfirmed')
    boot, session, pid, detach_sha, at = expected
    check(sys.flags.isolated and sys.dont_write_bytecode and __debug__)
    check(socket.gethostname() == 'newslab-server-241' and os.getuid() == os.geteuid() == 1000090)
    check(pwd.getpwuid(os.getuid()).pw_name == 'thsxw')
    check(Path('/proc/sys/kernel/random/boot_id').read_text().strip() == boot)
    root = Path('/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1')
    check(root.resolve(strict=True) == root and root.stat().st_uid == os.getuid())
    check(stat.S_IMODE(root.stat().st_mode) == 0o700)
    def marker(name):
        done = (root/(name+'.done')).lstat()
        check(stat.S_ISDIR(done.st_mode) and done.st_uid == os.getuid())
        path = root/name
        st = path.lstat()
        check(stat.S_ISREG(st.st_mode) and st.st_uid == os.getuid() and st.st_nlink == 1)
        check(stat.S_IMODE(st.st_mode) == 0o600)
        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW), 'rb') as f:
            check(os.path.samestat(st, os.fstat(f.fileno())))
            return f.read()
    spawn = json.loads(marker('spawn'))
    check(spawn['event'] == session and spawn['pid'] == pid and spawn['outer'] > 1)
    check(hashlib.sha256(marker('cpu-independent')).hexdigest() == detach_sha)
    proc = Path('/proc')/str(pid)
    def identity():
        v = (proc/'stat').read_bytes().rsplit(b')', 1)[1].split()
        check(v[0] in (b'R', b'S', b'D') and int(v[1]) == spawn['outer'] and int(v[19]) > 0)
        return int(v[19])
    before = identity()
    with (proc/'status').open() as f:
        anon, = [line.split()[1:] for line in f if line.startswith('RssAnon:')]
    check(anon[1:] == ['kB'] and int(anon[0]) >= 0)
    after = identity()
    now = time.time_ns()
    check(before == after and now >= at)
    print('T1_LIVE', json.dumps(dict(boot=boot, pid=pid, ppid=spawn['outer'], before_tick=before,
          after_tick=after, active=True, spawn_verified=True, at_ns=now, anon_bytes=int(anon[0])*1024,
          session=session, detach_sha=detach_sha), sort_keys=True, allow_nan=False))

_dense_observe(('a11acd87-d3ec-4314-b818-3d5377592b66', '5bfdc438eac2dbf6c868c945b7b34287e60940d311f80c1e84d71ad85806fc49', 2704514, '72bb738a71d43a4c07e4300db6d01438c03435e7088706be64f031c2bd7c554b', 1797868024206712581))

LIVE_T1
