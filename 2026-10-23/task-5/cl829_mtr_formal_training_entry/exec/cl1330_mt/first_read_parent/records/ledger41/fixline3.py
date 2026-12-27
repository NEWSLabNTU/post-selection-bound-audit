from pathlib import Path
p = Path(__file__).with_name('perf41.py')
t = p.read_text('utf-8')
def sub(a, b, n=1):
    global t
    assert t.count(a) == n, (a, t.count(a))
    t = t.replace(a, b)
sub("import common41\n", "")
sub("import json\nimport sys\n", "import ctypes\nimport json\nimport sys\n")
sub("common41.peak_mb()", "peak_mb()", 3)
sub("what, root = sys.argv[1]", '''
def peak_mb():
    """As common41.peak_mb() on Windows."""
    class C(ctypes.Structure):
        _fields_ = [('cb', ctypes.c_ulong), ('faults', ctypes.c_ulong)] + [(k, ctypes.c_size_t) for k in ('peak', 'now', 'a', 'b', 'c', 'd', 'e', 'f')]
    c = C()
    c.cb = ctypes.sizeof(c)
    ctypes.windll.kernel32.GetCurrentProcess.restype = ctypes.c_void_p
    ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.c_void_p(ctypes.windll.kernel32.GetCurrentProcess()), ctypes.byref(c), c.cb)
    return round(c.peak / 2 ** 20)


what, root = sys.argv[1]''')
p.write_text(t, 'utf-8', newline='\n')
print('done')
