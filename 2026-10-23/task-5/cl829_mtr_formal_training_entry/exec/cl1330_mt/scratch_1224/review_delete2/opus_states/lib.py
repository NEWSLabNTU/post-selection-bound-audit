"""Own small worlds for the reviewed script. Everything is made below the folder runs beside this file."""
import contextlib, ctypes, importlib.util, io, json, os, stat, sys, time, _winapi
from ctypes import wintypes as w
from hashlib import sha256
from pathlib import Path
HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / 'delete_copy.py'
H = lambda b: sha256(b).hexdigest()
SHA = H(SCRIPT.read_bytes())
L = lambda p: '\\\\?\\' + str(p)
k32 = ctypes.WinDLL('kernel32', use_last_error=True)
k32.CreateFileW.restype = w.HANDLE
k32.CreateFileW.argtypes = [w.LPCWSTR, w.DWORD, w.DWORD, w.LPVOID, w.DWORD, w.DWORD, w.HANDLE]
k32.CloseHandle.argtypes = [w.HANDLE]
k32.SetFileInformationByHandle.argtypes = [w.HANDLE, ctypes.c_int, w.LPVOID, w.DWORD]


def handle(p, access=0x80000000, share=0, flags=0x02000000):
    h = k32.CreateFileW(L(p), access, share, None, 3, flags, None)
    assert h != w.HANDLE(-1).value, ctypes.get_last_error()
    return h


close = k32.CloseHandle


def put(p, b=b'x'):
    os.makedirs(L(Path(p).parent), exist_ok=True)
    with open(L(p), 'wb') as f:
        f.write(b)


class NS:
    def __init__(self, **k):
        self.__dict__.update(k)


def world(name, fill, entries):
    """fill(base, out) makes the content; entries: names below BASE."""
    r = HERE / 'runs' / ('%s_%d' % (name, time.time_ns()))
    base, out, kept = r / 'scratch', r / 'outside', r / 'kept'
    for x in (base, out, kept):
        x.mkdir(parents=True)
    fill(base, out)
    put(base / 'stays/small.txt', b'small')
    put(kept / 'copy.txt', b'copy')
    put(kept / 'MANIFEST.tsv', ('sha256\tbytes\tcopies\tpath\tfrom\tequal\n%s\t4\t1\tcopy.txt\tsomewhere\tyes\n' % H(b'copy')).encode())
    spec = importlib.util.spec_from_file_location('delete_copy_x', SCRIPT)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.BASE, m.KEPT, m.KEPT_SHA, m.RECEIPT = str(base), str(kept), H((kept / 'MANIFEST.tsv').read_bytes()), str(r / 'RECEIPT.jsonl')
    m.ENTRIES = [(str(base / e), *m.look(str(base / e))[:4]) for e in entries]
    (r / 'words.txt').write_text('删', 'utf-8')
    return NS(m=m, r=r, base=base, out=out)


def at_removal(x, end, do):
    """do() once, right before the removal (not the look) of the path with this ending is begun."""
    g, done = x.m.remove, []

    def remove(p, *a):
        if not done and x.m.short(p).endswith(end):
            done.append(1)
            do()
        return g(p, *a)
    x.m.remove = remove


def go(x):
    """main() as the last line of the script calls it; an exception that comes out is named."""
    try:
        rc = x.m.main(['delete', SHA, str(x.r / 'words.txt')])
    except BaseException as e:
        rc = 'main() ends by %s: %s' % (type(e).__name__, str(e)[:150])
    print('   exit:', rc)
    f = Path(x.m.RECEIPT)
    if f.exists():
        z = f.read_text('utf-8').splitlines()
        last = json.loads(z[-1])
        print('   receipt, lines', len(z), 'closed' if 'removed' in last else 'NOT CLOSED', '| last:', json.dumps(last, ensure_ascii=False)[:900])
    return rc
