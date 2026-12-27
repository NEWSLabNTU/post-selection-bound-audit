"""Own made-up worlds, all below this folder; the script under test is loaded unchanged, only its five constants are put in."""
import ctypes, json, os, subprocess, sys, time
from ctypes import wintypes as t
from hashlib import sha256
from pathlib import Path
H = Path(__file__).resolve().parent
SCRIPT = H.parent / 'delete_copy.py'
SHA = sha256(SCRIPT.read_bytes()).hexdigest()
assert H.drive.upper() == 'D:' and H.name == 'refute_run_once_truth'

def world(name, entries, folders, files, size=50):
    w = H / 'worlds' / name
    assert not w.exists()
    base, kept = w / 'scratch', w / 'kept'
    kept.mkdir(parents=True); (base / 'rest').mkdir(parents=True); (base / 'rest/a.txt').write_bytes(b'a')
    E = []
    for i in range(entries):
        e = base / 'w' / ('e%d' % i)
        for j in range(folders):
            q = e / ('d%03d' % j); q.mkdir(parents=True)
            for k in range(files):
                (q / ('f%04d' % k)).write_bytes(b'z' * size)
        E.append([str(e), folders * files, folders, 0, folders * files * size])
    (kept / 'copy.txt').write_bytes(b'copy')
    m = ('h\tb\tc\tp\tf\te\n%s\t4\t1\tcopy.txt\tx\tyes\n' % sha256(b'copy').hexdigest()).encode()
    (kept / 'MANIFEST.tsv').write_bytes(m)
    (w / 'words.txt').write_text('删', 'utf-8')
    (w / 'c.json').write_text(json.dumps(dict(BASE=str(base), KEPT=str(kept), KEPT_SHA=sha256(m).hexdigest(), RECEIPT=str(w / 'R.jsonl'), ENTRIES=E)), 'utf-8')
    return w

def start(w, *a, **k):
    a = a or ('delete', SHA, str(w / 'words.txt'))
    return subprocess.Popen([sys.executable, '-B', '-X', 'utf8', str(H / 'drv.py'), str(w), *a], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding='utf-8', **k)

def end(p, w, title):
    o, e = p.communicate(timeout=50)
    print('##', title); print('   exit', p.returncode)
    for x in o.splitlines(): print('   out', x[:330])
    for x in e.splitlines()[-2:]: print('   err', x[:260])
    for x in lines(w): print('   receipt', x[:420])
    print('   files left by entry', left(w), flush=True)
    return p.returncode, o, e

def lines(w):
    p = w / 'R.jsonl'
    return p.read_text('utf-8').splitlines() if p.exists() else []

def left(w):
    return {e: sum(len(f) for _, _, f in os.walk(w / 'scratch/w' / e)) if (w / 'scratch/w' / e).exists() else 'gone' for e in ('e%d' % i for i in range(len(json.loads((w / 'c.json').read_text('utf-8'))['ENTRIES'])))}

K = ctypes.WinDLL('kernel32', use_last_error=True)
K.CreateFileW.restype = t.HANDLE; K.CreateFileW.argtypes = [t.LPCWSTR, t.DWORD, t.DWORD, ctypes.c_void_p, t.DWORD, t.DWORD, t.HANDLE]
K.CloseHandle.argtypes = [t.HANDLE]
def hold(p, share):
    h = K.CreateFileW(str(p), 0x80000000, share, None, 3, 0x02000000, None)
    assert h not in (None, ctypes.c_void_p(-1).value), ctypes.get_last_error()
    return h
def free(h): K.CloseHandle(h)
def wait(f, s=20):
    a = time.time()
    while not f():
        assert time.time() - a < s, 'waited too long'
        time.sleep(.0005)
