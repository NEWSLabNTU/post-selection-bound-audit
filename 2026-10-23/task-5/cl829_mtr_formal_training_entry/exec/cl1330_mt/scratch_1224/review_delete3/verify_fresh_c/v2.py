"""How wide is finding 1: does disk_usage of a folder fail also when the folder is only in use? Usage: v2.py <new folder name>"""
import ctypes
import os
import shutil
import sys
from ctypes import wintypes as w
from pathlib import Path

HOME = Path(__file__).resolve().parent / sys.argv[1]
HOME.mkdir()
K = ctypes.WinDLL('kernel32', use_last_error=True)
K.CreateFileW.restype, K.CreateFileW.argtypes = w.HANDLE, [w.LPCWSTR, w.DWORD, w.DWORD, w.LPVOID, w.DWORD, w.DWORD, w.HANDLE]
K.CloseHandle.argtypes = [w.HANDLE]
d = HOME / 'folder'
d.mkdir()


def attempt(what, f):
    try:
        f()
        print('  ', what, 'works')
    except OSError as e:
        print('  ', what, type(e).__name__, 'WinError', e.winerror)


for share in (0, 1, 7):
    h = K.CreateFileW(str(d), 0x80000000, share, None, 3, 0x02000000, None)
    assert h != w.HANDLE(-1).value
    print('open with sharing', share)
    attempt('scandir', lambda: os.scandir(d).close())
    attempt('disk_usage', lambda: shutil.disk_usage(str(d)))
    K.CloseHandle(h)
print('folder not there')
attempt('disk_usage', lambda: shutil.disk_usage(str(HOME / 'none')))
attempt('disk_usage of the drive root', lambda: shutil.disk_usage(str(HOME)[:3]))
