"""main() of the copy, with real removals, on made-up folders below this one. Usage: probe2.py <new folder name>"""
import contextlib, importlib.util, io, json, os, subprocess, sys, time, _winapi
from hashlib import sha256
from pathlib import Path
HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / 'delete_copy.py'
HOME = HERE / sys.argv[1]
assert HERE.name == 'fresh_reader_c' and not HOME.exists()
HOME.mkdir()
H = lambda b: sha256(b).hexdigest()
SHA = H(SCRIPT.read_bytes())
n = 0


class NS:
    def __init__(self, **k):
        self.__dict__.update(k)


def put(p, b=b'x'):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_bytes(b)


def world(more=lambda w: None):
    global n
    n += 1
    w = HOME / ('case_%02d' % n)
    base, out, kept = w / 'scratch', w / 'outside', w / 'kept'
    for x in (base, out, kept):
        x.mkdir(parents=True)
    put(out / 'precious.txt', b'must stay')
    put(base / 'stays/small.txt', b'small')
    put(base / 'w/one/a.txt', b'a' * 1000); put(base / 'w/one/deep/b.bin', b'b' * 5000); put(base / 'w/one/m/c.txt', b'c' * 10); put(base / 'w/one/z/d.txt', b'd' * 10)
    put(base / 'w/two/e.txt', b'e'); put(base / 'three.dat', b'3' * 77)
    put(kept / 'copy.txt', b'copy')
    put(kept / 'MANIFEST.tsv', ('h\tb\tc\tp\tf\te\n%s\t4\t1\tcopy.txt\ts\tyes\n' % H(b'copy')).encode())
    spec = importlib.util.spec_from_file_location('d%d' % n, SCRIPT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.BASE, m.KEPT, m.RECEIPT = str(base), [(str(kept), H((kept / 'MANIFEST.tsv').read_bytes()))], str(w / 'RECEIPT.jsonl')
    x = NS(m=m, w=w, base=base, out=out, paths=[str(base / 'w/one'), str(base / 'w/two'), str(base / 'three.dat')])
    more(x)
    m.ENTRIES = [(p, *m.look(p)[:4]) for p in x.paths]
    (w / 'words.txt').write_text('\u5220', 'utf-8')
    return x


def run(x):
    o = io.StringIO()
    t = time.time()
    try:
        with contextlib.redirect_stdout(o):
            rc = x.m.main(['delete', SHA, str(x.w / 'words.txt')])
    except BaseException as e:
        rc = 'main() raised %s: %s' % (type(e).__name__, e)
    print('   main ->', rc, '| %.1f s' % (time.time() - t))
    print('   last line said:', o.getvalue().strip().split('\n')[-1])
    r = [json.loads(b) for b in (x.w / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
    print('   receipt: %d lines, last line has the end: %s' % (len(r), 'well' in r[-1]))
    if 'well' in r[-1]:
        z = r[-1]
        S = lambda t: t.replace(str(x.w) + '\\', '')
        print('   well', z['well'], '| removed', {k: z['removed'][k] for k in ('files', 'folders', 'links', 'waited')}, '| stopped', z['removed']['stopped'] and S(z['removed']['stopped']))
        print('   left', [S(t) for t in z['removed']['left']], '| vanished', [S(t) for t in z['removed']['vanished']], '| new', [S(t) for t in z.get('not_in_the_list_new_or_changed', [])], '| lost', [S(t) for t in z.get('not_in_the_list_and_gone', [])])
    print('   there now:', sorted(str(p.relative_to(x.w)) for p in x.base.rglob('*')) if x.base.exists() else 'BASE is gone', '| outside', (x.out / 'precious.txt').exists())
    return rc, r


def during(x, at, do):
    """do() at the moment the removal, not the look before it, comes to this path."""
    f, g, x.did, x.deep = x.m.kind, x.m.remove, False, 0

    def kind(p):
        r = f(p)
        if x.deep and x.m.short(p).endswith(at) and not x.did:
            x.did = True
            do()
        return r

    def remove(*a):
        x.deep += 1
        try:
            return g(*a)
        finally:
            x.deep -= 1
    x.m.kind, x.m.remove = kind, remove


def after_look(x, do):
    look = x.m.check

    def check():
        r = look()
        do()
        return r
    x.m.check = check


def held(p, seconds, share):
    q = subprocess.Popen([sys.executable, '-B', str(HERE / 'hold2.py'), str(p), str(seconds), str(share)], stdout=subprocess.PIPE, text=True)
    r = q.stdout.readline().strip()
    assert r == 'held', r
    return q


print('A1 a new link that leads out appears in an entry while that entry goes')
x = world()
during(x, 'one\\a.txt', lambda: _winapi.CreateJunction(str(x.out), str(x.base / 'w/one/m/leads_out')))
run(x)
print('A2 a folder of an entry is moved out and a link put in its place before its turn')
x = world()
during(x, 'one\\a.txt', lambda: (os.rename(x.base / 'w/one/m', x.out / 'm_moved'), _winapi.CreateJunction(str(x.out / 'm_moved'), str(x.base / 'w/one/m'))))
run(x)
print('B a new file comes into a folder after that folder was listed')
x = world()
during(x, 'm\\c.txt', lambda: put(x.base / 'w/one/m/late.txt'))
run(x)
print('C a folder in an entry is held without any sharing from the first look on')
x = world()
q = []
after_look(x, lambda: q.append(held(x.base / 'w/one/deep', 9, 0)))
run(x)
q[0].wait()
print('D a process has its working folder in an entry')
x = world()
q = subprocess.Popen([sys.executable, '-B', '-S', str(HERE / 'sleep.py')], cwd=str(x.base / 'w/one/deep'))
time.sleep(.3)
run(x)
q.wait()
print('E a scanner has a file and a folder open, sharing everything')
x = world()
q = [held(x.base / 'w/one/deep/b.bin', 3, 7), held(x.base / 'w/one/deep', 3, 7)]
run(x)
[z.wait() for z in q]
print('F BASE as a whole is taken away by somebody (a clean-up of the scratch folder) after the last entry')
x = world()
g = x.m.remove


def last(p, *a):
    r = g(p, *a)
    if p.endswith('three.dat'):
        os.unlink(x.base / 'stays/small.txt'); os.rmdir(x.base / 'stays'); os.rmdir(x.base / 'w'); os.rmdir(x.base)
    return r


x.m.remove = last
run(x)
print('G a file is renamed between the two looks')
x = world()
after_look(x, lambda: os.rename(x.base / 'w/two/e.txt', x.base / 'w/two/f.txt'))
run(x)
print('H a link that stands beside the list and leads into an entry')
x = world(lambda x: _winapi.CreateJunction(str(x.base / 'w/one/deep'), str(x.base / 'stays/into_one')))
run(x)
print('   the link beside the list leads to something:', (x.base / 'stays/into_one').exists())
print('I one file with a name in each of two entries, one more pair in one entry')
x = world(lambda x: (os.link(x.base / 'w/one/a.txt', x.base / 'w/two/a2.txt'), os.link(x.base / 'w/one/z/d.txt', x.base / 'w/one/d2.txt')))
run(x)
print('J the same, the name in the first entry is in use for the whole of its turn, then free')
x = world(lambda x: os.link(x.base / 'w/one/a.txt', x.base / 'w/two/a2.txt'))
q = []
after_look(x, lambda: q.append(held(x.base / 'w/one/a.txt', 5.6, 1)))
run(x)
q[0].wait()
