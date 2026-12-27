"""hold.py <path> <seconds> <share: none|read|all>: opens a file or folder the way a scanner or indexer does, prints 'held', lets go after the seconds."""
import ctypes, sys, time
from ctypes import wintypes as t
k = ctypes.WinDLL('kernel32', use_last_error=True)
k.CreateFileW.restype = t.HANDLE; k.CreateFileW.argtypes = [t.LPCWSTR, t.DWORD, t.DWORD, ctypes.c_void_p, t.DWORD, t.DWORD, t.HANDLE]
h = k.CreateFileW(sys.argv[1], 0x80000000, {'none': 0, 'read': 1, 'all': 7}[sys.argv[3]], None, 3, 0x02000000, None)
print('held' if h not in (None, 2**64 - 1, ctypes.c_void_p(-1).value) else 'failed %d' % ctypes.get_last_error(), flush=True)
time.sleep(float(sys.argv[2])); k.CloseHandle(t.HANDLE(h)); print('let go', flush=True)
