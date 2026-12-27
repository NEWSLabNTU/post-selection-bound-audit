
import ctypes, os, sys, time, _winapi
from ctypes import wintypes
one, moved, first, ready = sys.argv[1:5]
os.mkdir(moved); _winapi.CreateJunction(moved, ready); os.rmdir(moved)
k = ctypes.WinDLL('kernel32'); mv = k.MoveFileExW; mv.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.DWORD]
k.SetPriorityClass.argtypes = [wintypes.HANDLE, wintypes.DWORD]; k.GetCurrentProcess.restype = wintypes.HANDLE
k.SetPriorityClass(k.GetCurrentProcess(), 0x80)
a, b, c, clock = '\\\\?\\' + one, '\\\\?\\' + moved, '\\\\?\\' + ready, time.perf_counter
print('ready', flush=True)
end = time.time() + 10
while os.path.lexists(first) and time.time() < end: pass
while not mv(a, b, 0) and time.time() < end: pass
t = clock()
while not mv(c, a, 0) and time.time() < end: pass
print('%.0f' % (1e6 * (clock() - t)), flush=True)
