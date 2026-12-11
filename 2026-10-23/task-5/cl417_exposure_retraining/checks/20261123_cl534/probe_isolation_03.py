"""Standard-library diagnostic 03 for harness v2's review fixes.  It runs no package or harness code and judges nothing; it prints raw values.

(1) the proposed isolation chain: private /home, /mnt, /tmp, /var/tmp, /dev/shm, /run; the script folder bound read-only at /mnt/harness; / read-only;
    then uid 1000 in a nested user namespace, the driver's child in a session of its own;
(2) what still works inside it: a large here-document, nohup setsid keeping the PID, a watcher-only stand-in for os.kill;
(3) the case's own deadline (SIGALRM to itself, handled) and the backstop (faulthandler exit of PID 1, after which the kernel ends the namespace).
This probe sends no signal other than its own alarm.  Its one left-over child is a `sleep 8` of its own, ended with its namespace.

usage: python3 -I -B probe_isolation_03.py"""
import faulthandler, os, shutil, signal, subprocess, sys, tempfile, time, types

INNER = ('mount -t tmpfs tmpfs /home && mkdir -p /home/thsxw && mount -t tmpfs tmpfs /mnt && mkdir -p /mnt/evo/thsxw /mnt/harness && '
         'mount --bind "$0" /mnt/harness && mount -o remount,bind,ro /mnt/harness && '
         'mount -t tmpfs tmpfs /tmp && mount -t tmpfs tmpfs /var/tmp && mount -t tmpfs tmpfs /dev/shm && mount -t tmpfs tmpfs /run && '
         'mount -o remount,bind,ro / && cd / && '
         'exec unshare --user --map-user=1000 --map-group=1000 /usr/bin/python3 -I -B /mnt/harness/probe.py "$1"')


class Deadline(BaseException):
    pass


def inside(mode):
    if mode == 'check':
        print('NS pid', os.getpid(), 'uid', os.getuid(), 'mnt_d', os.path.exists('/mnt/d'), 'home', os.listdir('/home/thsxw'))
        for p in ('/', '/mnt/harness', '/mnt/harness/fixtures', '/tmp', '/var/tmp', '/var/crash', '/dev/shm', '/run', '/etc', '/usr/bin', '/home/thsxw', '/mnt/evo/thsxw'):
            try:
                ro = bool(os.statvfs(p).f_flag & os.ST_RDONLY)
                print('PATH', p, 'read_only', ro, 'writable', os.access(p, os.W_OK), 'mount', os.path.ismount(p), 'entries', len(os.listdir(p)))
            except OSError as e:
                print('PATH', p, repr(e))
        script = '/home/thsxw/t.sh'
        with open(script, 'w') as f:
            f.write("wc -c <<'E'\n" + ('x' * 99 + '\n') * 1500 + "E\n")
            f.write("nohup setsid sh -c 'echo inner=$$' > /home/thsxw/o 2> /home/thsxw/e < /dev/null &\necho outer=$!\nwait\ncat /home/thsxw/o\n")
        r = subprocess.run(['bash', '--noprofile', '--norc', script], capture_output=True, text=True, stdin=subprocess.DEVNULL)
        print('BASH rc', r.returncode, r.stdout.split(), r.stderr[:300])
        seen = []
        view = types.SimpleNamespace(**dict(vars(os), kill=lambda p, s: seen.append((p, int(s)))))
        view.kill(90001, signal.SIGTERM)
        print('OS_VIEW recorded', seen, 'join', view.path.join('a', 'b'), 'same_replace', view.replace is os.replace, 'global_kill_untouched', os.kill is not view.kill)
    elif mode == 'deadline':
        def ring(*_):
            raise Deadline()
        signal.signal(signal.SIGALRM, ring)
        signal.alarm(1)
        try:
            try:
                time.sleep(5)
                print('DEADLINE not raised')
            except Exception:
                print('DEADLINE caught as Exception')
        except Deadline:
            print('DEADLINE raised through a catch of Exception')
    elif mode == 'backstop':
        subprocess.Popen(['sleep', '8'])
        sys.stdout.write('BACKSTOP child started\n')
        sys.stdout.flush()
        faulthandler.dump_traceback_later(2, exit=True)
        time.sleep(20)


if len(sys.argv) > 1:
    inside(sys.argv[1])
    sys.exit(0)
d = tempfile.mkdtemp(prefix='cl417_probe03.', dir='/tmp')
os.mkdir(d + '/fixtures')
shutil.copy(os.path.abspath(__file__), d + '/probe.py')
print('python', sys.version.split()[0], 'host /', bool(os.statvfs('/').f_flag & os.ST_RDONLY))
for mode in ('check', 'deadline', 'backstop'):
    t0 = time.time()
    r = subprocess.run(['unshare', '-Urm', '--pid', '--fork', '--mount-proc', 'sh', '-c', INNER, d, mode],
                       stdin=subprocess.DEVNULL, capture_output=True, text=True, start_new_session=True, timeout=60)
    print('MODE', mode, 'rc', r.returncode, 'seconds', round(time.time() - t0, 1))
    print(r.stdout.rstrip())
    print('STDERR', r.stderr.strip()[:700])
print('AFTER host folder entries', sorted(os.listdir(d)), 'host / read_only', bool(os.statvfs('/').f_flag & os.ST_RDONLY))
