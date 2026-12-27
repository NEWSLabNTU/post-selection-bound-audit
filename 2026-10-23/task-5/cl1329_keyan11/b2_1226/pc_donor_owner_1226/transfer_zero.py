from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'_2.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

import ctypes as c
from ctypes import wintypes as w
import sys
def local_console():
    if sys.platform!='win32': return False
    u=c.WinDLL('user32',use_last_error=True)
    k=c.WinDLL('kernel32',use_last_error=True)
    k.GetCurrentProcessId.restype=k.GetCurrentThreadId.restype=k.WTSGetActiveConsoleSessionId.restype=w.DWORD
    k.ProcessIdToSessionId.argtypes=[w.DWORD,c.POINTER(w.DWORD)]
    sid=w.DWORD()
    if not k.ProcessIdToSessionId(k.GetCurrentProcessId(),c.byref(sid)):return False
    if sid.value in (0,0xffffffff) or sid.value!=k.WTSGetActiveConsoleSessionId():return False
    if u.GetSystemMetrics(0x1000) or u.GetSystemMetrics(0x2000):return False
    u.GetProcessWindowStation.restype=u.GetThreadDesktop.restype=u.OpenInputDesktop.restype=w.HANDLE
    u.GetThreadDesktop.argtypes=[w.DWORD]
    u.OpenInputDesktop.argtypes=[w.DWORD,w.BOOL,w.DWORD]
    u.CloseDesktop.argtypes=[w.HANDLE]
    u.GetUserObjectInformationW.argtypes=[w.HANDLE,c.c_int,c.c_void_p,w.DWORD,c.POINTER(w.DWORD)]
    def named(h,name):
        buf=c.create_unicode_buffer(512)
        n=w.DWORD()
        return bool(h and u.GetUserObjectInformationW(h,2,buf,c.sizeof(buf),c.byref(n)) and buf.value.casefold()==name)
    if not named(u.GetProcessWindowStation(),'winsta0') or not named(u.GetThreadDesktop(k.GetCurrentThreadId()),'default'):return False
    h=u.OpenInputDesktop(0,False,1)
    if not h:return False
    try:return named(h,'default')
    finally:u.CloseDesktop(h)
if __name__=='__main__':
    for i,s in enumerate(read(T/'cl_mainline_coord_resume_20261226/takeover/OWNER_DONOR_TRANSFERRAL_20261226.txt','c1ddaf679c00cd1e21f35595dba804ab0eb03c24c323c9d2b4fd59673a3b0bac'),1):print(i,s)
    print('Local capability observation only. No viewer or other desktop inspection. Active interactive console expected for later use:',local_console())
