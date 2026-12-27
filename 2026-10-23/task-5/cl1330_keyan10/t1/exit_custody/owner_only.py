"""Local NTFS custody. No remote operation. Reject alternate paths or additional users."""
import ctypes as c
from ctypes import wintypes as w
from pathlib import Path
import os, re, stat, subprocess
SID='S-1-5-21-4228986471-1648499550-1347910456-1001'
K=c.WinDLL('kernel32',use_last_error=True)
A=c.WinDLL('advapi32',use_last_error=True)
ptr=c.c_void_p
word=w.DWORD
wide=w.LPCWSTR
class Attributes(c.Structure):
    _fields_=[('size',word),('sd',ptr),('inherit',w.BOOL)]
def api(lib,name,result,*args):
    f=getattr(lib,name)
    f.argtypes=args
    f.restype=result
    return f
to_sd=api(A,'ConvertStringSecurityDescriptorToSecurityDescriptorW',w.BOOL,wide,word,c.POINTER(ptr),ptr)
to_txt=api(A,'ConvertSecurityDescriptorToStringSecurityDescriptorW',w.BOOL,ptr,word,word,c.POINTER(ptr),ptr)
free=api(K,'LocalFree',ptr,ptr)
get_info=api(A,'GetNamedSecurityInfoW',word,wide,word,word,ptr,ptr,ptr,ptr,c.POINTER(ptr))
set_info=api(A,'SetFileSecurityW',w.BOOL,wide,word,ptr)
new_dir=api(K,'CreateDirectoryW',w.BOOL,wide,c.POINTER(Attributes))
key=api(K,'CreateFileW',w.HANDLE,wide,word,word,ptr,word,word,ptr)
held=[]
def need(v):
    if not v: raise RuntimeError('custody stop')
def identity():
    result=subprocess.run([r'C:\Windows\System32\whoami.exe','/user','/fo','csv','/nh'],capture_output=True,check=True)
    need(result.stdout.decode('ascii').lower().strip()=='"laptop-thsxw\\12254","'+SID.lower()+'"')
def existing(p,folder):
    need(p.is_absolute() and p.resolve(strict=True)==p)
    for a in (p,*p.parents):
        st=a.lstat()
        need(not st.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT)
        if a!=p or folder: need(stat.S_ISDIR(st.st_mode))
        else: need(stat.S_ISREG(st.st_mode) and st.st_nlink==1)
def hold(p):
    # No FILE_SHARE_DELETE. Only retain handles for this short-lived invocation.
    existing(p,True)
    h=key(str(p),0,3,None,3,0x02200000,None)
    need(h and h!=ptr(-1).value)
    held.append(h)
    existing(p,True)
def sddl(p):
    sd=ptr()
    need(get_info(str(p),1,5,None,None,None,None,c.byref(sd))==0)
    try:
        out=ptr()
        need(to_txt(sd,1,5,c.byref(out),None))
        try: return c.wstring_at(out)
        finally: free(out)
    finally: free(sd)
def private(p,folder):
    existing(p,folder)
    flags='P(?:AI)?' if folder else '(?:AI)?'
    ace='OICI' if folder else 'ID'
    need(re.fullmatch('O:'+SID+'D:'+flags+r'\(A;'+ace+';FA;;;'+SID+r'\)',sddl(p)))
def protect(p,*,fresh):
    # Only the caller selects the dedicated event folder or a new single log.
    identity()
    hold(p.parent)
    if not fresh:
        hold(p)
        need(sddl(p).startswith('O:'+SID+'D:'))
        for q in p.iterdir():
            existing(q,False)
            need(sddl(q).startswith('O:'+SID+'D:'))
    sd=ptr()
    need(to_sd('D:P(A;OICI;FA;;;'+SID+')',1,c.byref(sd),None))
    try:
        if fresh:
            sa=Attributes(c.sizeof(Attributes),sd,False)
            need(new_dir(str(p),c.byref(sa)))
            hold(p)
            need(not any(p.iterdir()))
        else:
            need(set_info(str(p),0x80000004,sd))
    finally: free(sd)
    private(p,True)
