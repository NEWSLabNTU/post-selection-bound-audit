"""PC-only fixture. Exact new directory relative to a retained workspace handle.
The worker may only write the five duplicates. There is no real receiver here.
"""
import ctypes as C
import hashlib,sys,json,subprocess,traceback
from pathlib import Path
from contextlib import ExitStack

D=Path(__file__).resolve().parent
H=C.c_void_p
U=C.c_uint32
W=C.c_uint16
L=C.c_int32
P=C.POINTER
ref=C.byref
K=C.WinDLL('kernel32',use_last_error=True)
A=C.WinDLL('advapi32',use_last_error=True)
N=C.WinDLL('ntdll',use_last_error=True)
def api(lib,name,ret,*args):
    fn=getattr(lib,name)
    fn.restype,fn.argtypes=ret,list(args)
    return fn
class Name(C.Structure):
    _fields_=[('length',W),('limit',W),('data',H)]
class Attrs(C.Structure):
    _fields_=[('size',U),('root',H),('name',P(Name)),('flags',U),('sd',H),('qos',H)]
class IO(C.Structure):
    _fields_=[('status_or_pointer',H),('information',C.c_size_t)]
class FileInfo(C.Structure):
    _fields_=[('attributes',U),('times',U*6),('volume',U),('hi',U),('lo',U),('links',U),('id_hi',U),('id_lo',U)]
class AclInfo(C.Structure):
    _fields_=[('count',U),('used',U),('free',U)]
class Head(C.Structure):
    _fields_=[('kind',C.c_ubyte),('flags',C.c_ubyte),('size',W),('rights',U)]
close=api(K,'CloseHandle',L,H)
free=api(K,'LocalFree',H,H)
proc=api(K,'GetCurrentProcess',H)
open_token=api(A,'OpenProcessToken',L,H,U,P(H))
token_info=api(A,'GetTokenInformation',L,H,U,H,U,P(U))
sid_str=api(A,'ConvertSidToStringSidW',L,H,P(H))
same_sid=api(A,'EqualSid',L,H,H)
convert=api(A,'ConvertStringSecurityDescriptorToSecurityDescriptorW',L,C.c_wchar_p,U,P(H),P(U))
get_sd=api(A,'GetSecurityInfo',U,H,U,U,P(H),P(H),P(H),P(H),P(H))
control=api(A,'GetSecurityDescriptorControl',L,H,P(W),P(U))
acl_info=api(A,'GetAclInformation',L,H,H,U,U)
get_ace=api(A,'GetAce',L,H,U,P(H))
open_root=api(K,'CreateFileW',H,C.c_wchar_p,U,U,H,U,U,H)
create=api(N,'NtCreateFile',L,P(H),U,P(Attrs),P(IO),H,U,U,U,U,H,U)
file_info=api(K,'GetFileInformationByHandle',L,H,P(FileInfo))
handle_info=api(K,'GetHandleInformation',L,H,P(U))
duplicate=api(K,'DuplicateHandle',L,H,H,H,P(H),U,L,U)
seek=api(K,'SetFilePointerEx',L,H,C.c_int64,P(C.c_int64),U)
read=api(K,'ReadFile',L,H,H,U,P(U),H)
flush=api(K,'FlushFileBuffers',L,H)
class Stop(Exception):pass
def check(k,w,g):
    print(k,'expected',w,'observed',g,file=f,flush=True)
    if type(w)!=type(g) or w!=g:raise Stop()
def ok(flag,k):
    if not flag:
        print(k,'expected successful OS call observed Win32 error',C.get_last_error(),file=f,flush=True)
        raise Stop()
def pinned(p,h):
    b=p.read_bytes()
    check(p.name+' binding',h,hashlib.sha256(b).hexdigest())
    return b
def my_user(stack):
    h=H()
    ok(open_token(proc(),8,ref(h)),'query own token')
    stack.callback(close,h)
    b=C.create_string_buffer(512)
    size=U()
    ok(token_info(h,1,b,C.sizeof(b),ref(size)),'own user')
    sid=H.from_buffer(b).value
    label=H()
    ok(sid_str(sid,ref(label)),'owner for creation')
    try: text=C.wstring_at(label.value)
    finally: free(label)
    return b,sid,text
def info(h):
    x=FileInfo()
    ok(file_info(h,ref(x)),'handle information')
    return x
def own(stack,parent,leaf,folder,label,unique):
    # All rights on newly-created objects belong to the original user alone.
    sddl='O:'+label+'D:P(A;'+('OICI' if folder else '')+';FA;;;'+label+')'
    sd=H()
    ok(convert(sddl,1,ref(sd),None),'protected descriptor')
    try:
        path=C.create_unicode_buffer(leaf)
        length=len(leaf.encode('utf-16-le'))
        name=Name(length,C.sizeof(path),C.addressof(path))
        oa=Attrs(C.sizeof(Attrs),parent,C.pointer(name),0x40,sd.value,None)
        h=H()
        io=IO()
        # FILE_CREATE only. No existing-object disposition. SYNCHRONOUS_IO_NONALERT.
        # No sharing, inherit flag unset, no reparse resolution at final component.
        access=0x001200A7 if folder else 0x0012019F
        options=0x00200020 | (1 if folder else 0x40)
        rc=create(ref(h),access,ref(oa),ref(io),None,0 if folder else 0x80,0,2,options,None,0)
        check(unique+' create status','0x00000000','0x%08x'%(rc & 0xffffffff))
        stack.callback(close,h)
        check(unique+' new disposition',2,io.information)
        return h.value
    finally:free(sd)
def secure(h,sid,folder):
    owner=H(); acl=H(); sd=H()
    rc=get_sd(h,1,5,ref(owner),None,ref(acl),None,ref(sd))
    if rc:
        print('security descriptor expected 0 observed',rc,file=f,flush=True)
        raise Stop()
    try:
        flags=W();ver=U()
        ok(control(sd,ref(flags),ref(ver)),'descriptor control')
        if not (owner.value and acl.value):return False
        a=AclInfo()
        ok(acl_info(acl,ref(a),C.sizeof(a),2),'access rules')
        if a.count!=1:return False
        p=H()
        ok(get_ace(acl,0,ref(p)),'only ACE')
        x=Head.from_address(p.value)
        if x.kind!=0 or x.size<16:return False
        return bool(same_sid(owner,sid) and (flags.value & 0x1004)==0x1004 and
                    x.flags==(3 if folder else 0) and x.rights==0x001F01FF and
                    same_sid(p.value+8,sid))
    finally:free(sd)
def verify(h,sid,folder,mark,volume,size):
    x=info(h)
    bits=U()
    ok(handle_info(h,ref(bits)),'handle flags')
    facts=(secure(h,sid,folder),bool(x.attributes&16)==folder,not bool(x.attributes&1024),
           x.volume==volume,bool(x.id_lo or x.id_hi),not bool(bits.value&1),
           folder or x.links==1,folder or (x.hi==0 and x.lo==size))
    check(mark+' owner-only protected exact ACE / kind / no redirect / volume / ID / no inheritance / links / size',
          (True,)*8,facts)
    return (x.volume,x.id_hi,x.id_lo)
def writer(h,stack):
    w=H()
    # Duplicate only FILE_WRITE_DATA and SYNCHRONIZE. The parent keeps its original.
    ok(duplicate(proc(),h,proc(),ref(w),0x00100002,1,0),'one write duplicate')
    stack.callback(close,w)
    bits=U()
    ok(handle_info(w,ref(bits)),'duplicate flags')
    check('temporary duplicate inheritable',True,bool(bits.value&1))
    return w.value
def read_once(h):
    ok(seek(h,0,None,0),'rewind original')
    b=C.create_string_buffer(80)
    num=U()
    ok(read(h,b,C.sizeof(b),ref(num),None),'same handle read')
    return b.raw[:num.value]

def decision(parent_delete,ids,same,outer,child_marker):
    if parent_delete:return 'HOLD_PARENT'
    if ids!=same:return 'HOLD_OBJECT'
    if type(outer) is not int or outer!=0:return 'HOLD_OUTER'
    if child_marker!=b'0\n':return 'HOLD_INNER'
    return 'FIXTURE_ONLY'
def main():
    check('Windows isolated worker host',True,sys.platform=='win32' and bool(sys.flags.isolated and sys.dont_write_bytecode))
    expected=Path('D:/Codex/2026-10-23/task-5/cl1328_wf_origin/custody_probe39')
    check('fixed fixture scope',True,D==expected)
    kid=D/'child39.py'
    kh='4ba08f2d19968cd1852b5e16c53935e56a26988c648fd55d86f100c06a5eb664'
    pinned(kid,kh)
    parent=pinned(D/'records/parent.txt','a38b861b5b2dc43a8d24f72d960015773bd15ab5a2de7ddb8a534e091eba5fe1').decode()
    flags=json.loads(next(s for s in parent.splitlines() if 'role=authenticated_users ' in s).split('observed ',1)[1])
    # Feed the recorded categorical risk alone to the decision, never access that parent here.
    check('unsafe branch before mock process','HOLD_PARENT',decision(flags['delete_self'],(),(),0,b'0\n'))
    leaves=('ink','moss','kite','dawn','dusk')
    sample=(b'pebble blue\n',b'leaf green\n',b'paper kite\n',b'0\n',b'timeout\n')
    with ExitStack() as stack:
        token,sid,label=my_user(stack)
        root=open_root(str(D),0x001200A4,3,None,3,0x02200000,None)
        ok(root not in (None,H(-1).value),'open test workspace only')
        stack.callback(close,root)
        r=info(root)
        check('workspace type and no redirect',16,r.attributes & 0x410)
        folder=own(stack,root,'paper_colours',True,label,'directory')
        ids=[verify(folder,sid,True,'before directory',r.volume,0)]
        files=[]
        for i,name in enumerate(leaves):
            h=own(stack,folder,name+'.txt',False,label,'file '+str(i))
            ids.append(verify(h,sid,False,'before file '+str(i),r.volume,0))
            files.append(h)
        check('unique handle identities',6,len(set(ids)))
        with ExitStack() as temporary:
            dup=[writer(h,temporary) for h in files]
            check('five distinct write-only duplicates',True,len(set(dup))==5 and not set(dup).intersection([root,folder]+files))
            startup=subprocess.STARTUPINFO()
            startup.lpAttributeList={'handle_list':dup}
            child=subprocess.run([sys.executable,'-IB','-S',str(kid)]+[str(n) for n in dup],
                close_fds=True,startupinfo=startup,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                creationflags=subprocess.CREATE_NO_WINDOW,check=False)
        # The sole child has returned. Only the original handles are used below.
        print('worker raw exit',child.returncode,'stdout bytes',len(child.stdout),'stderr bytes',len(child.stderr),file=f,flush=True)
        if child.stdout or child.stderr:
            print('fixture child raw',repr(child.stdout),repr(child.stderr),file=f,flush=True)
        check('actual worker return',0,child.returncode)
        check('no worker text',(0,0),(len(child.stdout),len(child.stderr)))
        pinned(kid,kh)
        final=[verify(folder,sid,True,'after directory',r.volume,0)]
        got=[]
        for i,h in enumerate(files):
            ok(flush(h),'flush original')
            final.append(verify(h,sid,False,'after file '+str(i),r.volume,len(sample[i])))
            check('same object '+str(i),True,final[-1]==ids[i+1])
            got.append(read_once(h))
            check('retained bytes '+str(i),sample[i],got[-1])
        check('all six identities pre/post',True,ids==final)
        check('synthetic only positive','FIXTURE_ONLY',decision(False,ids,final,child.returncode,got[3]))
        mismatch=final[:]
        mismatch[1]=final[2]
        check('one identity substituted','HOLD_OBJECT',decision(False,ids,mismatch,child.returncode,got[3]))
        check('synthetic inner timeout with real outer zero','HOLD_INNER',decision(False,ids,final,child.returncode,got[4]))
        check('only parent risk changed','HOLD_PARENT',decision(flags['delete_self'],ids,final,child.returncode,got[3]))
        print('No real registration. All creations in new test area. No reopening the six objects by path.',file=f)
    print('PASS local fixture only',file=f)
if __name__=='__main__':
    with (D/'records/handles.txt').open('x',encoding='utf8',newline='\n') as f:
        try:main()
        except BaseException:
            traceback.print_exc(file=f)
            sys.exit(2)
