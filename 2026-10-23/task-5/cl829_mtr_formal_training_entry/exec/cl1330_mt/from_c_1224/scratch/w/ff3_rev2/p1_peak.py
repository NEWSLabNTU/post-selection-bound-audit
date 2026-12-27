"""Peak working set of the authors' own scale run (it prints none)."""
import ctypes, runpy, sys
from ctypes import wintypes as wt
F = 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
class MS(ctypes.Structure):
    _fields_ = [('l', wt.DWORD), ('load', wt.DWORD), ('tp', ctypes.c_uint64), ('ap', ctypes.c_uint64)] + [(k, ctypes.c_uint64) for k in 'abcde']
m = MS(); m.l = ctypes.sizeof(m); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
print('free memory MB', m.ap // 2**20)
if m.ap < 4 * 2**30: sys.exit('too little free memory; not run')
class PMC(ctypes.Structure):
    _fields_ = [('cb', wt.DWORD), ('pf', wt.DWORD)] + [(k, ctypes.c_size_t) for k in ('peak', 'ws', 'a', 'b', 'c', 'd', 'page', 'peakpage')]
sys.path.insert(0, F)
try: runpy.run_path(F + '/run_scale32.py', run_name='__main__')
except SystemExit as e: print('exit', e.code)
k = ctypes.windll.kernel32; k.GetCurrentProcess.restype = wt.HANDLE
f = ctypes.windll.psapi.GetProcessMemoryInfo; f.argtypes = [wt.HANDLE, ctypes.c_void_p, wt.DWORD]
c = PMC(); c.cb = ctypes.sizeof(c); f(k.GetCurrentProcess(), ctypes.byref(c), c.cb)
print('peak working set MB', c.peak // 2**20, 'peak commit MB', c.peakpage // 2**20)
