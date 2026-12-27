"""Own worlds for refuting the reported faults. Everything below the folder runs beside this file."""
import ctypes, importlib.util, json, os, stat, sys, threading, time, _winapi, _thread
from ctypes import wintypes as W
from hashlib import sha256
from pathlib import Path
HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / 'delete_copy.py'
SHA = sha256(SCRIPT.read_bytes()).hexdigest()
K = ctypes.WinDLL('kernel32', use_last_error=True)
K.CreateFileW.restype = W.HANDLE
K.CreateFileW.argtypes = [W.LPCWSTR, W.DWORD, W.DWORD, W.LPVOID, W.DWORD, W.DWORD, W.HANDLE]
K.CloseHandle.argtypes = [W.HANDLE]
K.SetFileInformationByHandle.argtypes = [W.HANDLE, ctypes.c_int, W.LPVOID, W.DWORD]
K.SetFileAttributesW.argtypes = [W.LPCWSTR, W.DWORD]
X = lambda p: '\\\\?\\' + str(p)


def opened(p, access=0x80000000, share=0):
    h = K.CreateFileW(X(p), access, share, None, 3, 0x02000000, None)
    assert h != W.HANDLE(-1).value, ctypes.get_last_error()
    return h


def put(p, b=b'x'):
    os.makedirs(X(Path(p).parent), exist_ok=True)
    with open(X(p), 'wb') as f:
        f.write(b)


class World:
    def __init__(self, name, fill, entries):
        self.root = HERE / 'runs' / ('%s_%d' % (name, time.time_ns()))
        self.base, self.out, kept = self.root / 'scratch', self.root / 'outside', self.root / 'kept'
        for d in (self.base, self.out, kept):
            d.mkdir(parents=True)
        fill(self.base, self.out)
        put(self.base / 'stays/small.txt', b'small')
        put(kept / 'copy.txt', b'copy')
        man = 'sha256\tbytes\tcopies\tpath\tfrom\tequal\n%s\t4\t1\tcopy.txt\tx\tyes\n' % sha256(b'copy').hexdigest()
        put(kept / 'MANIFEST.tsv', man.encode())
        spec = importlib.util.spec_from_file_location('dc_%d' % time.time_ns(), SCRIPT)
        m = self.m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        m.BASE, m.KEPT, m.KEPT_SHA, m.RECEIPT = str(self.base), str(kept), sha256(man.encode()).hexdigest(), str(self.root / 'RECEIPT.jsonl')
        m.ENTRIES = [(str(self.base / e), *m.look(str(self.base / e))[:4]) for e in entries]
        put(self.root / 'word.txt', '\u5220'.encode())

    def when(self, end, do):
        """do() once, when remove() is called for the path that ends so."""
        real, done = self.m.remove, []

        def remove(p, *a):
            if not done and self.m.short(p).endswith(end):
                done.append(1)
                do()
            return real(p, *a)
        self.m.remove = remove

    def args(self):
        return ['delete', SHA, str(self.root / 'word.txt')]

    def go(self):
        try:
            rc = self.m.main(self.args())
        except BaseException as e:
            rc = 'main() left by %s: %s' % (type(e).__name__, str(e)[:120])
        print('   RC', rc)
        self.receipt()
        return rc

    def receipt(self):
        z = Path(self.m.RECEIPT).read_text('utf-8', 'surrogatepass').splitlines()
        last = json.loads(z[-1])
        print('   receipt', len(z), 'lines,', 'closed' if 'removed' in last else 'NOT CLOSED', json.dumps(last, ensure_ascii=True)[:1000])

    def there(self, *e):
        print('   there:', {q: os.path.lexists(X(self.base / q)) for q in e})
