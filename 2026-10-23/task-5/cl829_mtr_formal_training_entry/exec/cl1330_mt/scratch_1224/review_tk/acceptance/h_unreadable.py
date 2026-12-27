"""One record of a good seed cannot be read for the moment (held open without sharing), the acceptance runs in its own process as seed41.acceptance() does.
Usage: h_unreadable.py <folder with a good seed>"""
import ctypes, subprocess, sys
from ctypes import wintypes
from pathlib import Path
W = r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code'
f = Path(sys.argv[1]).resolve()
k = ctypes.WinDLL('kernel32', use_last_error=True)
k.CreateFileW.restype = wintypes.HANDLE
k.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
k.CloseHandle.argtypes = [wintypes.HANDLE]
for name in (None, 'F_gain', 'F_pick', 'F_profile', 'F_acted'):
    h = k.CreateFileW(str(f / name), 0x80000000, 0, None, 3, 0, None) if name else None
    try:
        p = subprocess.run([sys.executable, '-B', '-s', W + r'\check_records42.py', str(f)], capture_output=True, text=True)
    finally:
        if h:
            k.CloseHandle(h)
    out = p.stdout.splitlines()
    print('%-10s exit %d | %s' % (name or 'nothing', p.returncode, [out[0]] + [x for x in out if x.startswith('REFUSED')] + [out[-1]]))
