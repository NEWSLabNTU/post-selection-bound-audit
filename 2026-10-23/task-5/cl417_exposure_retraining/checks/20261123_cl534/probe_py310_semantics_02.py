"""Standard-library diagnostic 02 for writing harness v2.  It runs no package or harness code and judges nothing; it prints raw values.

(1) tracer line numbers for the remaining shapes: bare return in a named handler, bare return in a while inside a try, return in a for body and
    in a for-else, a BaseException passing a catch of Exception, an exception arriving from a callee;
(2) inside a private namespace of the harness's kind: PID, uid, owner of /proc/1, and what a zombie and a reaped child show in /proc.

usage: python3 -I -B probe_py310_semantics_02.py"""
import os, subprocess, sys, traceback


class Base(BaseException):
    pass


def callee():
    os.replace('/nonexistent/a', '/nonexistent/b')


def gate(x):
    try:
        if x == 'raise':
            callee()
        n = 0
        while True:
            n += 1
            if x == 'first':
                abs(n)
                return
            if x == 'base':
                raise Base()
            if n > 1:
                abs(n)
                return
    except Exception as exc:
        repr(exc)
        return
    abs(0)


def arm(x):
    for tag in (1, 2):
        if x == 'in_for':
            abs(tag)
            return None
        continue
    else:
        abs(0)
        return None


def traced(fn, arg):
    first, out = fn.__code__.co_firstlineno, []

    def local(frame, event, value):
        rel = None if frame.f_lineno is None else frame.f_lineno - first
        if event == 'return':
            out.append(('return', rel))
        elif event == 'exception':
            out.append(('exception', rel, repr(value[1]), str(value[1]), [t.lineno - first for t in traceback.extract_tb(value[2])]))
        return local

    def glob(frame, event, value):
        if frame.f_code is fn.__code__:
            frame.f_trace_lines = False
            return local
        return None

    sys.settrace(glob)
    try:
        fn(arg)
    except Base as e:
        out.append(('propagated', [t.lineno - first for t in traceback.extract_tb(e.__traceback__) if t.name == fn.__name__]))
    finally:
        sys.settrace(None)
    print('TRACE', fn.__name__, arg, out)


if '--inner' not in sys.argv:
    print('python', sys.version.split()[0])
    for a in ('raise', 'first', 'base', 'second'):
        traced(gate, a)
    for a in ('in_for', 'else'):
        traced(arm, a)
    import shutil, tempfile

    d = tempfile.mkdtemp(prefix='cl417_probe02.', dir='/tmp')
    copy = shutil.copy(os.path.abspath(__file__), d)
    inner = ('mount -t tmpfs tmpfs /home && mkdir -p /home/thsxw && mount -t tmpfs tmpfs /mnt && mkdir -p /mnt/evo/thsxw && cd / && '
             'exec unshare --user --map-user=1000 --map-group=1000 /usr/bin/python3 -I -B "$0" --inner')
    r = subprocess.run(['unshare', '-Urm', '--pid', '--fork', '--mount-proc', 'sh', '-c', inner, copy], capture_output=True, text=True, timeout=60)
    print(r.stdout + r.stderr, 'inner_rc', r.returncode)
else:
    print('NS pid', os.getpid(), 'uid', os.getuid(), 'owner_of_proc_1', os.stat('/proc/1').st_uid)
    p = subprocess.Popen(['/usr/bin/python3', '-I', '-S', '-c', 'pass'])
    os.waitid(os.P_PID, p.pid, os.WEXITED | os.WNOWAIT)
    with open('/proc/%d/cmdline' % p.pid, 'rb') as f:
        print('NS zombie owner', os.stat('/proc/%d' % p.pid).st_uid, 'cmdline', f.read())
    p.wait()
    print('NS reaped exists', os.path.exists('/proc/%d' % p.pid))
