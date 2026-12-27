"""Opens a path the way a scanner does: read access, shares as told (1 read, 2 write, 4 delete), for some seconds."""
import ctypes, sys, time
from ctypes import wintypes as w
f = ctypes.WinDLL('kernel32', use_last_error=True).CreateFileW
f.restype, f.argtypes = w.HANDLE, [w.LPCWSTR, w.DWORD, w.DWORD, w.LPVOID, w.DWORD, w.DWORD, w.HANDLE]
h = f(sys.argv[1], 0x80000000, int(sys.argv[3]), None, 3, 0x02000000, None)
print('held' if h != w.HANDLE(-1).value else 'NOT HELD %d' % ctypes.get_last_error(), flush=True)
time.sleep(float(sys.argv[2]))
