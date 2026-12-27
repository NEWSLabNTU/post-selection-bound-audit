"""Real runs (not recorded) of delete_copy.py on made-up folders below this folder on D:. Every link leads to a folder made here.
Usage: real.py <new folder name>"""
import contextlib, ctypes, importlib.util, io, json, os, stat, subprocess, sys
from ctypes import wintypes
from hashlib import sha256
from pathlib import Path
import _winapi

HERE = Path(__file__).resolve().parent
assert HERE.name == 'refute_reach_outside' and HERE.drive.upper() == 'D:'
SCRIPT = HERE.parent / 'delete_copy.py'
SHA = sha256(SCRIPT.read_bytes()).hexdigest()
assert SHA == 'ca1182a82a8ba5e86e185aaa8b65186bbea3876d9ba25a0aff5ab71d367194a3'
HOME = HERE / sys.argv[1]
HOME.mkdir()
L = lambda p: '\\\\?\\' + str(p)
J = lambda aim, p: _winapi.CreateJunction(str(aim), str(p))
own = lambda s: str(s).replace('\\\\', '\\').replace(str(HOME), '<own>')
RO = lambda p: bool(os.lstat(p).st_file_attributes & stat.FILE_ATTRIBUTE_READONLY)


def put(p, b=b'x'):
    os.makedirs(Path(p).parent, exist_ok=True)
    with open(p, 'xb') as f:
        f.write(b)


def files(p):
    return sorted(os.path.relpath(os.path.join(a, f), p) for a, _, fs in os.walk(p) for f in fs)


class World:
    def __init__(self, name):
        self.w = w = HOME / name
        self.base, self.out, kept = w / 'scratch', w / 'outside', w / 'kept'
        put(self.out / 'precious.txt', b'must stay'); put(self.out / 'sub/more.txt', b'must stay too')
        put(self.base / 'stays/small.txt'); put(self.base / 'w/one/a.txt'); put(self.base / 'w/one/deep/b.bin'); put(self.base / 'w/two/c.txt'); put(self.base / 'w/three/d.txt')
        h = sha256(b'copy').hexdigest()
        put(kept / 'copy.txt', b'copy'); put(kept / 'MANIFEST.tsv', ('sha256\tbytes\tcopies\tpath\tfrom\tequal\n%s\t4\t1\tcopy.txt\tx\tyes\n' % h).encode())
        put(w / 'words.txt', 'delete (made up)'.encode())
        spec = importlib.util.spec_from_file_location('m_' + name, SCRIPT)
        self.m = m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        m.BASE, m.KEPT, m.KEPT_SHA, m.RECEIPT = str(self.base), str(kept), sha256((kept / 'MANIFEST.tsv').read_bytes()).hexdigest(), str(w / 'RECEIPT.jsonl')
        self.paths = [str(self.base / 'w' / x) for x in ('one', 'two', 'three')]

    def count(self):
        self.m.ENTRIES = [(p, *self.m.look(p)[:4]) for p in self.paths]
        return self

    def run(self, *argv):
        o = io.StringIO()
        with contextlib.redirect_stdout(o):
            rc = self.m.main(list(argv) or ['delete', SHA, str(self.w / 'words.txt')])
        return rc, own(o.getvalue().strip().split('\n')[-1])

    def last(self):
        return json.loads((self.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()[-1])


def show(x, r):
    z = x.last()
    print('   rc', r[0], '| stopped:', own(z['removed']['stopped']), '| left:', [own(q) for q in z['removed']['left']], '| well:', z['well'], '| entries there after:', z['after']['entries_there'])


def one_a():
    print('1a entry folder moved outside and replaced by a junction (hook, right after kind() of the first file); REAL removal')
    x = World('a_moved'); x.count(); kind, seen = x.m.kind, []
    check = x.m.check
    def armed():
        r = check(); seen.append('armed'); return r
    def moved(p):
        k = kind(p)
        if seen == ['armed'] and p.endswith('a.txt'):
            seen.append('done'); os.rename(x.base / 'w/one', x.out / 'one_moved'); J(x.out / 'one_moved', x.base / 'w/one')
        return k
    x.m.check, x.m.kind = armed, moved
    r = x.run(); show(x, r); print('   files outside now:', files(x.out), '| w/one is a junction still:', os.path.isjunction(x.base / 'w/one'))

    print('1a2 the same, but the junction leads to ANOTHER outside folder that has things of its own under the same folder name deep')
    x = World('a_other'); put(x.out / 'other/deep/never_listed.txt', b'precious'); x.count(); kind2, seen2, check2 = x.m.kind, [], x.m.check
    def armed2():
        r = check2(); seen2.append('armed'); return r
    def moved2(p):
        k = kind2(p)
        if seen2 == ['armed'] and p.endswith('a.txt'):
            seen2.append('done'); os.rename(x.base / 'w/one', x.base / 'stays/one_moved'); J(x.out / 'other', x.base / 'w/one')
        return k
    x.m.check, x.m.kind = armed2, moved2
    r = x.run(); show(x, r); print('   files outside now:', files(x.out))


def one_b():
    print('1b folder below becomes a junction between kind() and scandir() (hook); REAL removal')
    x = World('b_swapped'); x.count(); kind, seen, check = x.m.kind, [], x.m.check
    def armed():
        r = check(); seen.append('armed'); return r
    def swapped(p):
        k = kind(p)
        if seen == ['armed'] and p.endswith('deep'):
            seen.append('done'); os.rename(x.base / 'w/one/deep', x.base / 'stays/deep_moved'); J(x.out, x.base / 'w/one/deep')
        return k
    x.m.check, x.m.kind = armed, swapped
    r = x.run(); show(x, r); print('   files outside now:', files(x.out))


MOVER = r'''
import os, sys, time, _winapi
one, moved, first, ready = sys.argv[1:5]
os.mkdir(moved); _winapi.CreateJunction(moved, ready); os.rmdir(moved)
print('ready', flush=True)
end = time.time() + 20
while os.path.lexists(first) and time.time() < end: pass
n = 0
while time.time() < end:
    try: os.rename(one, moved); break
    except FileNotFoundError: print('gone before', flush=True); sys.exit()
    except OSError: n += 1
t = time.perf_counter()
while time.time() < end:
    try: os.rename(ready, one); break
    except OSError: pass
print('swapped, refusals of the first rename %d, gap %.0f us' % (n, 1e6 * (time.perf_counter() - t)), flush=True)
'''


def one_real(times=12, many=1500):
    print('1c a real second process does it (rename the entry outside, rename a ready junction into its place), no hook, %d times' % times)
    put(HOME / 'mover.py', MOVER.encode())
    for i in range(times):
        x = World('real_%02d' % i)
        for k in range(many):
            put(x.base / ('w/one/f%04d.txt' % k))
        x.count()
        q = subprocess.Popen([sys.executable, '-B', '-X', 'utf8', str(HOME / 'mover.py'), str(x.base / 'w/one'), str(x.out / 'one_moved'), str(x.base / 'w/one/f0100.txt'), str(x.w / 'ready')], stdout=subprocess.PIPE, text=True)
        assert q.stdout.readline().strip() == 'ready'
        r = x.run(); said = q.communicate(timeout=30)[0].strip(); z = x.last()['removed']
        left = len(files(x.out / 'one_moved')) if os.path.lexists(x.out / 'one_moved') else None
        print('   %02d rc %d | mover: %s | removed %d of %d files | files left in the copy outside %s | precious there %s | stopped: %s' % (i, r[0], said, z['files'], many + 4, left, (x.out / 'precious.txt').exists(), own(z['stopped'])[:90]))


def two():
    k32 = ctypes.WinDLL('kernel32', use_last_error=True)
    k32.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
    k32.CreateFileW.restype = wintypes.HANDLE
    k32.CloseHandle.argtypes = [wintypes.HANDLE]
    for name in ('held open without FILE_SHARE_DELETE', 'link that has the read-only mark'):
        print('2 ', name, '- a junction in entry one that leads to BASE/stays; REAL run')
        x = World('link_' + name.split()[0]); lk = x.base / 'w/one/deep/L'; J(x.base / 'stays', lk); x.count(); h = None
        if name.startswith('held'):
            h = k32.CreateFileW(L(lk), 0x80000000, 3, None, 3, 0x02000000 | 0x00200000, None)      # backup semantics, open the link itself
            assert h != wintypes.HANDLE(-1).value, ctypes.get_last_error()
        else:
            k32.SetFileAttributesW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD]
            assert k32.SetFileAttributesW(L(lk), 1), ctypes.get_last_error()
            print('   mark on the link:', RO(lk), '| on what it leads to:', RO(x.base / 'stays'))
        r = x.run(); show(x, r)
        print('   there after:', {p.name: p.exists() for p in map(Path, x.paths)}, '| what the link leads to:', files(x.base / 'stays'))
        if h: k32.CloseHandle(h)
        print('   a second run, the link is free now:', x.run())
    print('2  for comparison: a FILE held open in entry one')
    x = World('file_held').count()
    with open(x.base / 'w/one/deep/b.bin', 'rb'):
        r = x.run()
    show(x, r)


def three():
    print('3  L in entry one -> BASE/stays/J/soon; J -> outside; outside/soon is renamed; REAL')
    for gone in (False, True):
        x = World('chain_%s' % gone); J(x.out, x.base / 'stays/J'); os.mkdir(x.out / 'soon'); lk = x.base / 'w/one/deep/L'; J(x.base / 'stays/J/soon', lk)
        f = x.m.leads; x.m.leads = lambda p: (str(x.base / 'stays'),) * 2; x.count(); x.m.leads = f
        if gone: os.rename(x.out / 'soon', x.out / 'soon_renamed')
        before = files(x.out)
        print('   aim gone:', gone, '| leads():', [own(q) for q in x.m.leads(str(lk))])
        r = x.run('check'); print('     check: rc', r[0], r[1][:160])
        if gone:
            r = x.run(); show(x, r); print('     outside unchanged:', files(x.out) == before, '| soon_renamed there:', (x.out / 'soon_renamed').is_dir())


def four():
    print('4a single-file entry, read-only, second name in BASE/stays (not listed) and, another one, outside BASE; REAL')
    for where in ('stays', 'outside'):
        x = World('names_' + where); big = x.base / 'big.dat'; put(big, b'0' * 100)
        other = (x.base / 'stays' if where == 'stays' else x.out) / 'second.dat'
        os.link(big, other); os.chmod(other, stat.S_IREAD); x.paths.append(str(big)); x.count()
        was = RO(other); r = x.run(); show(x, r)
        print('   second name in', where, '| read-only before', was, 'after', RO(other), '| content there', other.read_bytes() == b'0' * 100)
    print('4b a file in a folder entry gets a second name after check(); REAL')
    x = World('names_late').count(); check = x.m.check; other = x.out / 'second.txt'
    def late():
        r = check(); os.link(x.base / 'w/one/a.txt', other); os.chmod(other, stat.S_IREAD); return r
    x.m.check = late; r = x.run(); show(x, r); print('   read-only after', RO(other), '| content there', other.read_bytes() == b'x')
    print('4c the same second name before check()')
    x = World('names_early'); os.link(x.base / 'w/one/a.txt', x.out / 'second.txt'); x.count(); print('  ', x.run())


for f in (one_real, two, three, four):
    f()
