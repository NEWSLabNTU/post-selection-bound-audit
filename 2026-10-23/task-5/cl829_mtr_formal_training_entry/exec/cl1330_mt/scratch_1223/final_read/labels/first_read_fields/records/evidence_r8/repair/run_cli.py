"""check_extra38.py as a person would start it, with its time and its peak memory."""
import ctypes, runpy, sys, time
t = time.time(); code = None
sys.argv = [sys.argv[1]] + sys.argv[2:]
try: runpy.run_path(sys.argv[0], run_name='__main__')
except SystemExit as e: code = e.code
c = (ctypes.c_size_t * 10)(); ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.c_void_p(-1), ctypes.byref(c), ctypes.sizeof(c))
print('exit', code, '| %.0f s | peak working set %.0f MB' % (time.time() - t, c[1] / 1e6))
