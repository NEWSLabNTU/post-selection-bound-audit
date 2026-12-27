"""Own check of the five findings. The script runs as a process of its own, without any patch in it: only BASE, KEPT, ENTRIES, RECEIPT are filled in.
The moments are made by files that are really in use (opened by this process with read sharing only), so the script waits by itself.
Usage: v1.py <new folder name>"""
import ctypes
import importlib.util
import json
import os
import subprocess
import sys
import time
import _winapi
from ctypes import wintypes as w
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / 'delete_copy.py'
HOME = HERE / sys.argv[1]
assert HERE.name == 'verify_fresh_c' and not HOME.exists()
HOME.mkdir()
H = lambda b: sha256(b).hexdigest()
K = ctypes.WinDLL('kernel32', use_last_error=True)
K.CreateFileW.restype, K.CreateFileW.argtypes = w.HANDLE, [w.LPCWSTR, w.DWORD, w.DWORD, w.LPVOID, w.DWORD, w.DWORD, w.HANDLE]
K.CloseHandle.argtypes = [w.HANDLE]
n = 0


def hold(p, share=1):
    h = K.CreateFileW(str(p), 0x80000000, share, None, 3, 0x02000000, None)
    assert h != w.HANDLE(-1).value, ctypes.get_last_error()
    return h


def put(p, b=b'x'):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_bytes(b)


class NS:
    pass


def world(name, more=lambda x: None):
    global n
    n += 1
    print('\n##', name, flush=True)
    x = NS()
    x.w = HOME / ('c%02d' % n)
    x.base, x.out, kept = x.w / 'scratch', x.w / 'outside', x.w / 'kept'
    put(x.out / 'precious.txt', b'must stay')
    put(x.base / 'stays/small.txt', b'small')
    put(x.base / 'w/one/a.txt', b'a' * 100)
    put(x.base / 'w/one/m/c.txt', b'c' * 10)
    put(x.base / 'w/one/z/d.txt', b'd' * 10)
    put(x.base / 'w/two/e.txt', b'e')
    put(x.base / 'x_last.dat', b'3' * 77)
    put(kept / 'copy.txt', b'copy')
    put(kept / 'MANIFEST.tsv', ('h\tb\tc\tp\tf\te\n%s\t4\t1\tcopy.txt\ts\tyes\n' % H(b'copy')).encode())
    more(x)
    spec = importlib.util.spec_from_file_location('v%d' % n, SCRIPT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.BASE = str(x.base)
    x.receipt = x.w / 'RECEIPT.jsonl'
    entries = [(str(p), *m.look(str(p))[:4]) for p in (x.base / 'w/one', x.base / 'w/two', x.base / 'x_last.dat')]
    s = SCRIPT.read_text('utf-8')

    def fill(s, a, b, new):
        i = s.index(a)
        return s[:i] + new + s[s.index(b, i):]
    s = fill(s, "BASE = r'", '# the folders with', 'BASE = %r\n' % str(x.base))
    s = fill(s, 'KEPT = [', 'RECEIPT = ', 'KEPT = %r\n' % [(str(kept), H((kept / 'MANIFEST.tsv').read_bytes()))])
    s = fill(s, "RECEIPT = r'", 'WORD = ', 'RECEIPT = %r\n' % str(x.receipt))
    s = fill(s, 'ENTRIES = [', '\n\nclass Stop', 'ENTRIES = %r\n' % entries)
    x.script = x.w / 'own.py'
    x.script.write_bytes(s.encode('utf-8'))
    (x.w / 'word.txt').write_text('\u5220', 'utf-8')
    return x


def start(x):
    x.p = subprocess.Popen([sys.executable, '-B', '-X', 'utf8', str(x.script), 'delete', H(x.script.read_bytes()), str(x.w / 'word.txt')],
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding='utf-8')


def begun(x, name, extra=.3):
    """Waits until the receipt says that this entry begins, and a little longer: its second look is over by then, the script waits for the file in use."""
    end = time.time() + 20
    while time.time() < end:
        if x.receipt.exists() and any(json.loads(b).get('begins', '').endswith(name) for b in x.receipt.read_text('utf-8').splitlines() if b.endswith('}')):
            time.sleep(extra)
            return
        time.sleep(.01)
    raise SystemExit('never begun: ' + name)


def finish(x):
    o, e = x.p.communicate(timeout=50)
    S = lambda t: t.replace(str(x.w).replace('\\', '\\\\'), '..').replace(str(x.w), '..')
    print('exit', x.p.returncode)
    for b in o.strip().split('\n')[2:]:
        print('  out |', S(b)[:330])
    for b in e.strip().split('\n')[-8:]:
        if b:
            print('  err |', S(b)[:200])
    r = [json.loads(b) for b in x.receipt.read_text('utf-8').splitlines()]
    print('  receipt lines', len(r), 'has end', 'well' in r[-1])
    print('  last receipt line |', S(json.dumps(r[-1], ensure_ascii=False))[:900])
    print('  there |', sorted(str(q.relative_to(x.w)) for q in x.base.rglob('*')) if x.base.exists() else 'BASE gone', flush=True)
    return r


def drop_base(x):
    for q in ('stays/small.txt', 'x_last.dat'):
        os.unlink(x.base / q)
    for q in ('stays', 'w', '.'):
        os.rmdir(x.base / q)


# 1
x = world('1a BASE goes as a whole while the last entry is waited for')
h = hold(x.base / 'x_last.dat')
start(x); begun(x, 'x_last.dat')
K.CloseHandle(h); drop_base(x)
finish(x)

x = world('1b BASE itself is open without sharing at the look afterwards, for 3 s only; BASE is still there')
h = hold(x.base / 'x_last.dat')
start(x); begun(x, 'x_last.dat')
h2 = hold(x.base, 0)
K.CloseHandle(h)
time.sleep(3)
K.CloseHandle(h2)
finish(x)

x = world('1c the same, BASE open with read sharing')
h = hold(x.base / 'x_last.dat')
start(x); begun(x, 'x_last.dat')
h2 = hold(x.base, 1)
K.CloseHandle(h)
time.sleep(3)
K.CloseHandle(h2)
finish(x)

# 2
x = world('2a a new link that leads out appears in a folder of the entry that is not listed yet')
h = hold(x.base / 'w/one/a.txt')
start(x); begun(x, 'one')
_winapi.CreateJunction(str(x.out), str(x.base / 'w/one/m/leads_out'))
K.CloseHandle(h)
finish(x)
print('  outside |', (x.out / 'precious.txt').read_bytes())

x = world('2b a folder of the entry is moved out, a link to it in its place')
h = hold(x.base / 'w/one/a.txt')
start(x); begun(x, 'one')
os.rename(x.base / 'w/one/m', x.out / 'm_moved')
_winapi.CreateJunction(str(x.out / 'm_moved'), str(x.base / 'w/one/m'))
K.CloseHandle(h)
finish(x)
print('  outside |', sorted(str(q.relative_to(x.out)) for q in x.out.rglob('*')))

x = world('2c for comparison: the link appears in the next entry, before its second look')
h = hold(x.base / 'w/one/a.txt')
start(x); begun(x, 'one')
_winapi.CreateJunction(str(x.out), str(x.base / 'w/two/leads_out'))
K.CloseHandle(h)
finish(x)

# 3
x = world('3 a new file comes into a folder after it was listed')
h = hold(x.base / 'w/one/m/c.txt')
start(x); begun(x, 'one')
put(x.base / 'w/one/m/late.txt', b'late')
K.CloseHandle(h)
finish(x)

# 4
x = world('4 a file of the next entry is renamed between the two looks')
h = hold(x.base / 'w/one/a.txt')
start(x); begun(x, 'one')
a = os.stat(x.base / 'w/two/e.txt')
os.rename(x.base / 'w/two/e.txt', x.base / 'w/two/f.txt')
b = os.stat(x.base / 'w/two/f.txt')
print('  same size, same time |', a.st_size == b.st_size, a.st_mtime_ns == b.st_mtime_ns)
K.CloseHandle(h)
finish(x)

# 5
x = world('5 a link beside the list leads into an entry', lambda x: _winapi.CreateJunction(str(x.base / 'w/one/m'), str(x.base / 'stays/into_one')))
q = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(x.script), 'check'], capture_output=True, text=True, encoding='utf-8')
print('  check | exit', q.returncode, '| says into_one:', 'into_one' in q.stdout)
start(x)
finish(x)
print('  the link itself is there', os.path.lexists(x.base / 'stays/into_one'), '| leads to something', os.path.exists(x.base / 'stays/into_one'), '| named in the receipt:', 'into_one' in x.receipt.read_text('utf-8'))
