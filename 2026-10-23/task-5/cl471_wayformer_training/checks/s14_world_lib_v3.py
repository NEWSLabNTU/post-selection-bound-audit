"""CL528 rehearsals: the stand-in 142, at the real literal paths, inside the isolated namespace of s11_ns_run_v1.sh only.

Real: every package script and tool, the v3.1 daemon, repack_daemon.sh, the checker, the entry code, the 62 fetched fixture files, bash,
pgrep, signals, setsid, df, ENOSPC.
Substituted: nvidia-smi (stub); the interpreter at the venv path (a link to this Linux's Python 3.10.12, which has no torch); the data files
(tiny; record keys are synthetic, with AutoBot's per-batch counts when full=True); the disks' sizes (tmpfs); the user (thsxw is uid 0 here).
Directory walks (rule 13): only the stand-in's two task directories, /home/thsxw/wf_train and /tmp3/thsxw_wf inside this namespace, and /proc
of this namespace.  Everything else is opened by name.
Processes are only ever signalled inside this pid namespace, which cannot see 142 or WSL's other processes."""
import errno
import hashlib
import json
import os
import pathlib
import pickle
import re
import signal
import stat
import subprocess
import time

# unshare --fork hands down SIGINT and SIGTERM ignored; on 142 they are not (checks/s14_harness_v3.reason.txt)
signal.signal(signal.SIGTERM, signal.SIG_DFL)
signal.signal(signal.SIGINT, signal.SIG_DFL)

PKG, OUT = pathlib.Path('/pkg'), pathlib.Path('/out')
W, T = '/home/thsxw/wf_train', '/tmp3/thsxw_wf'
R = T + '/formal_v3_2'
PY = '/home/thsxw/cl464/venv310/bin/python'
MK, XM, L, LOGS = T + '/repack/markers', T + '/xfer/markers', T + '/repack/lzf', T + '/formal_logs'
HOLD = MK + '/HOLD_CL522.running'
OLDLOG, NEWLOG = LOGS + '/formal_daemon_v3_1.log', LOGS + '/formal_daemon_v3_2.log'
ACC = 'acceptance_train-s02-batch-0001-wayformer-full-a2.json'
REPACK = T + '/cl471/code/repack_daemon.sh'
FROM_PREFIX = '/mnt/disk1/thsxw/cl447_wayformer_h5/h5'


def text(rel):
    return (PKG / rel).read_text(encoding='utf-8').replace('\r\n', '\n')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def assert_isolated():
    with open('/proc/1/cmdline', 'rb') as f:
        one = f.read()
    assert b's11_ns_world_v1.sh' in one and not os.path.exists('/mnt/d'), 'not inside the rehearsal namespace'


def sh(cmd):
    subprocess.run(['bash', '-c', cmd], check=True, stdin=subprocess.DEVNULL)


def sh_stdin(cmd):
    """A launch as ssh142.py sends it: the command text is in no process's command line."""
    subprocess.run(['bash', '--noprofile', '--norc', '-s'], input=(cmd + '\n').encode(), check=True)


def put(path, data, mode=None):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as f:
        f.write(data if isinstance(data, bytes) else data.encode('utf-8'))
    if mode is not None:
        os.chmod(path, mode)


def read(path):
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            return f.read()
    except FileNotFoundError:
        return ''


def append(path, s):
    with open(path, 'a') as f:
        f.write(s)


def flip(path):
    """Other bytes, same size: works on a full disk too."""
    with open(path, 'r+b') as f:
        b = f.read(1)
        f.seek(0)
        f.write(bytes([b[0] ^ 1]))


def argv(pid):
    try:
        with open('/proc/%d/cmdline' % pid, 'rb') as f:
            return f.read().decode('utf-8', 'replace').split('\0')[:-1]
    except OSError:
        return []


def alive():
    return [int(n) for n in os.listdir('/proc') if n.isdigit() and argv(int(n))]


def daemons(version):
    return sorted(p for p in alive() if argv(p) == [PY, '-B', 'tools/formal_daemon_v3_%d.py' % version])


def repackers():
    return sorted(p for p in alive() if argv(p) == ['bash', REPACK])


def wait_for(fn, seconds, every=0.2):
    end = time.time() + seconds
    while time.time() < end:
        if fn():
            return True
        time.sleep(every)
    return bool(fn())


def end_all():
    """End every stand-in process of this namespace, except pid 1 and this driver's own line of parents."""
    assert_isolated()
    keep, p = {1}, os.getpid()
    while p > 1:
        keep.add(p)
        with open('/proc/%d/stat' % p) as f:
            p = int(f.read().rsplit(')', 1)[1].split()[1])
    for _ in range(50):
        left = [x for x in alive() if x not in keep]
        if not left:
            return
        for x in left:
            try:
                os.kill(x, signal.SIGKILL)
            except ProcessLookupError:
                pass
        time.sleep(0.1)
    raise RuntimeError('stand-in processes remain')


def products(n=14):
    have = re.findall(r'^MARK \d+ \S+/(\S+)\.ok$', text('records/s09_facts_142_1.txt'), re.M)
    assert len(have) == 14
    return (have + ['train-s02-batch-%04d-wayformer-full' % i for i in range(15, 21)])[:n]


def counts():
    d = json.loads(text('ref241/configs/formal-s20261007-v1.json'))
    return {re.search(r'batch-(\d{4})', r['root_id']).group(1): r['h_count'] for r in d['fields']['train_roots']['value']}


def hold_bytes():
    look = text('records/s11_hold_look_1.txt')
    data = (re.search(r'^hold content: (.*)$', look, re.M).group(1) + '\n').encode()
    assert digest(data) == re.search(r'^hold sha (\S+)$', look, re.M).group(1)
    return data


def add_product(p, n=3, keys=False):
    d = '%s/%s' % (L, p)
    m = re.search(r'batch-(\d{4})', p).group(1)
    info = {'h5_path': '%s/%s/0.h5' % (FROM_PREFIX, p)}
    listing = {'train-s02-batch-%s_sample-%d' % (m, i): info for i in range(n if keys else 3)}
    put(d + '/0.h5', ('stand-in h5 of %s\n' % p).encode())
    put(d + '/file_list.pkl', pickle.dumps(listing, protocol=4))
    put('%s/%s.verified' % (XM, p), digest(p.encode()) + '\n')
    put('%s/%s.ok' % (MK, p), 'REPACK %s\nVERIFY %s\n' % (json.dumps({'src': '%s/data/%s/0.h5' % (T, p), 'dst': d + '/0.h5', 'filter': 'lzf', 'groups': n,
                                                                      'dst_bytes': os.path.getsize(d + '/0.h5')}),
                                                          json.dumps({'groups_compared': n, 'differences': 0, 'first_differences': []})))


def fill_home():
    fd = os.open('/home/fill_by_others', os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
    size = 1 << 20
    while size >= 1:
        try:
            os.write(fd, b'\0' * size)
        except OSError as exc:
            assert exc.errno == errno.ENOSPC
            size //= 16
    os.close(fd)
    assert os.statvfs('/home').f_bavail == 0


def room_on_home():
    sh('mount -o remount,size=512m tmpfs /home')


def fresh(prods=None, full=False, home_full=True, daemon=True, repack=True, term_ignored=False):
    assert_isolated()
    end_all()
    os.chdir('/')
    for m in ('/home', '/tmp3'):
        while os.path.ismount(m):
            sh('umount -l %s' % m)
    sh('mount -t tmpfs -o size=64m,mode=755 tmpfs /home && mount -t tmpfs -o size=4096g,mode=777 tmpfs /tmp3')
    for path in re.findall(r'^(?:SAME|NOPIN) [0-9a-f]{64} (/home/\S+)$', text('records/s11_unpack_1.txt'), re.M):
        put(path, (PKG / 'records/s11_fixtures' / path.lstrip('/')).read_bytes())
    for path in re.findall(r'^[0-9a-f]{64}  (/home/thsxw/wf_train/\S+)$', text('records/s09_facts_142_1.txt'), re.M):
        name = path.rsplit('/', 1)[1]
        put(path, (PKG / ('entry' if '/entry/' in path else 'remote') / name).read_bytes())
    for d in ('logs', 'control'):
        os.makedirs('%s/%s' % (W, d), exist_ok=True)
    os.makedirs(os.path.dirname(PY), exist_ok=True)
    os.symlink('/usr/bin/python3', PY)
    for d in (MK, XM, L, LOGS, T + '/repack/logs', T + '/cl471/code'):
        os.makedirs(d, exist_ok=True)
    os.chmod(T, 0o755)
    put(REPACK, (PKG / 'remote/repack_daemon.sh').read_bytes())
    acc = (PKG / 'records/s11_fixtures/home/thsxw/wf_train/frozen' / ACC).read_bytes()
    put(LOGS + '/acceptance_0001.before.json', acc)
    put(LOGS + '/acceptance_0001.before.sha256', '%s  frozen/%s\n' % (digest(acc), ACC))
    c = counts()
    for p in (products(14) if prods is None else prods):
        add_product(p, c[re.search(r'batch-(\d{4})', p).group(1)], keys=full)
    put(HOLD, hold_bytes())
    if home_full:
        fill_home()
    if repack:
        sh_stdin('cd %s\nnohup setsid bash %s >> %s/cl471/repack_daemon.log 2>&1 < /dev/null &' % (T, REPACK, T))
        assert wait_for(lambda: len(repackers()) == 1, 10)
    if daemon:
        start_v31(term_ignored=term_ignored)


def start_v31(cwd=W, log=OLDLOG, term_ignored=False):
    trap = "trap '' TERM; " if term_ignored else ''
    before = len(daemons(1))
    sh_stdin('cd %s\n%snohup setsid %s -B tools/formal_daemon_v3_1.py >> %s 2>&1 < /dev/null &' % (cwd, trap, PY, log))
    assert wait_for(lambda: len(daemons(1)) == before + 1, 10)
    assert wait_for(lambda: 'conditions A(' in read(log), 10)
    time.sleep(1.0)


def send(rel, half=False, prefix='', edit=None, path_first=None):
    """As ssh142.py sends: the file's bytes on stdin of `bash --noprofile --norc -s`."""
    data = (PKG / rel).read_bytes()
    if edit:
        s = data.decode('utf-8')
        for a, b in edit:
            assert s.count(a) == 1, a
            s = s.replace(a, b)
        data = s.encode('utf-8')
    if half:
        data = data[:len(data) // 2]
    env = dict(os.environ)
    if path_first:
        env['PATH'] = path_first + ':' + env['PATH']
    cmd = ['bash', '-c', prefix + 'exec bash --noprofile --norc -s'] if prefix else ['bash', '--noprofile', '--norc', '-s']
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env, cwd='/', timeout=200)
    return p.returncode, [x for x in p.stdout.decode('utf-8', 'replace').splitlines() if x.strip()]


def snapshot(root):
    """Type, mode and content of every entry below one of the two stand-in task directories (no other root is accepted).
    Left out: logs and state .part files that live processes write."""
    assert root in (W, T), root
    out = {}
    skip = re.compile(r'(daemon_state\.json\.part|formal_daemon_v3_[12]\.log|repack_daemon\.log|monitor_dual\.log)$')
    if os.path.islink(root):
        return {root: ('link', os.readlink(root))}
    for base, dirs, files in os.walk(root):
        for name in dirs + files:
            p = os.path.join(base, name)
            if skip.search(p):
                continue
            s = os.lstat(p)
            if stat.S_ISLNK(s.st_mode):
                what = 'link ' + os.readlink(p)
            elif not stat.S_ISREG(s.st_mode):
                what = 'dir'
            elif s.st_size > 1 << 20:
                what = 'size %d' % s.st_size
            else:
                with open(p, 'rb') as f:
                    what = digest(f.read())
            out[p] = (oct(s.st_mode), what)
    return out
