"""PC only. Create one new request privately from the start. No ACL mutation or access to old logs."""
from pathlib import Path
import hashlib,os,sys,ctypes as c,msvcrt
from ctypes import wintypes as w
D=Path(__file__).resolve().parent
OUT=D/'INSTALL_31B3.sh'
BOUND='2734abbd2b942f1a5c3a5555c557c0e13f895c31fda5ac385179ba9bf1f6b352'
def eq(k,a,b):
    print(k,'observed=',a,'expected=',b,flush=True)
    if a!=b:raise RuntimeError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
P=c.c_void_p
I=w.DWORD
ref=c.byref
class Security(c.Structure):
    _fields_=[('length',I),('sd',P),('inherit',w.BOOL)]
class Header(c.Structure):
    _fields_=[('rev',w.BYTE),('pad',w.BYTE),('size',w.WORD),('count',w.WORD),('pad2',w.WORD)]
adv=c.WinDLL('advapi32',use_last_error=True)
krn=c.WinDLL('kernel32',use_last_error=True)
def call(lib,name,args,return_type=w.BOOL):
    f=getattr(lib,name)
    f.argtypes=args
    f.restype=return_type
    return f
def ok(v):
    if not v:raise c.WinError(c.get_last_error())
def owner():
    # Query only this process's own user, never log a SID.
    h=P()
    current=call(krn,'GetCurrentProcess',[],P)()
    ok(call(adv,'OpenProcessToken',[P,I,P])(current,8,ref(h)))
    buf=c.create_string_buffer(2048)
    actual=I()
    try:ok(call(adv,'GetTokenInformation',[P,I,P,I,P])(h,1,buf,len(buf),ref(actual)))
    finally:call(krn,'CloseHandle',[P])(h)
    sid=P.from_buffer(buf)
    ptr=c.c_wchar_p()
    ok(call(adv,'ConvertSidToStringSidW',[P,P])(sid,ref(ptr)))
    try:return ptr.value
    finally:call(krn,'LocalFree',[P],P)(ptr)
def check_handle(h,sid):
    own,acl,sd=P(),P(),P()
    code=call(adv,'GetSecurityInfo',[P,I,I,P,P,P,P,P],I)(h,1,5,ref(own),None,ref(acl),None,ref(sd))
    eq('new object security read',code,0)
    try:
        ctrl=w.WORD()
        rev=I()
        ok(call(adv,'GetSecurityDescriptorControl',[P,P,P])(sd,ref(ctrl),ref(rev)))
        eq('inherited grants excluded',bool(ctrl.value&4096),True)
        eq('single grant',Header.from_address(acl.value).count,1)
        ace=P()
        ok(call(adv,'GetAce',[P,I,P])(acl,0,ref(ace)))
        eq('allow',w.BYTE.from_address(ace.value).value,0)
        ident=c.c_wchar_p()
        ok(call(adv,'ConvertSidToStringSidW',[P,P])(own,ref(ident)))
        try:eq('self owner',ident.value==sid,True)
        finally:call(krn,'LocalFree',[P],P)(ident)
        eq('owner only',bool(call(adv,'EqualSid',[P,P])(own,ace.value+8)),True)
    finally:call(krn,'LocalFree',[P],P)(sd)
def main():
    eq('location',OUT.resolve()==OUT,True)
    eq('constructor',sha((D/'pack_o.py').read_bytes()),'017156a8c2c9b8f2731017a3993aaef62015c54a40905be2ab3af8dfd12728c4')
    sys.path.insert(0,str(D))
    import pack_o
    data=pack_o.make()
    eq('exact bytes',sha(data),BOUND)
    user=owner()
    desc=P()
    formula='O:'+user+'D:P(A;;FA;;;'+user+')'
    ok(call(adv,'ConvertStringSecurityDescriptorToSecurityDescriptorW',[w.LPCWSTR,I,P,P])(formula,1,ref(desc),None))
    sa=Security(c.sizeof(Security),desc,False)
    try:
        h=call(krn,'CreateFileW',[w.LPCWSTR,I,I,P,I,I,P],P)(str(OUT),0xc0000000,0,ref(sa),1,128,None)
        ok(h not in (P(-1).value,None))
    finally:call(krn,'LocalFree',[P],P)(desc)
    with os.fdopen(msvcrt.open_osfhandle(h,os.O_RDWR|os.O_BINARY),'w+b') as stream:
        check_handle(h,user)
        eq('write',stream.write(data),341916)
        stream.flush()
        os.fsync(stream.fileno())
        stream.seek(0)
        eq('readback',sha(stream.read()),BOUND)
        check_handle(h,user)
    eq('stable',sha(OUT.read_bytes()),BOUND)
    print('SOFTWARE CANDIDATE ONLY. No wrapper call or control.')
if __name__=='__main__': main()
