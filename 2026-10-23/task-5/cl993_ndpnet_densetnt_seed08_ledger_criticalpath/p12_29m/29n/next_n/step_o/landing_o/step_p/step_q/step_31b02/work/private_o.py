"""PC-only private software preparation. No existing DACL, records or instance touched.
No SSH or transport call. Fresh per-assignment location. Read/write tests here are local.
"""
import os,sys,hashlib,ctypes as c,json,msvcrt
from pathlib import Path
from contextlib import contextmanager,ExitStack
D=Path(__file__).resolve().parent
if Path(__file__).absolute()!=D/'private_o.py':raise ValueError('origin')
T=D.parents[9]
def sha(b):return hashlib.sha256(b).hexdigest()
if sha((D/'seal_o.py').read_bytes())!='df87bb98ffad275a8eaff5dbe9d942d1c2e253ac3878b4fc94d995014ff30cba':raise ValueError('primitive')
sys.path.insert(0,str(D))
import seal_o as s
from seal_o import w,P,I,ref,call,ok,krn,adv,Security,Header,eq
if Path(s.__file__)!=D/'seal_o.py':raise ValueError('location')
WRAP='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
PORT='P12_DT_31B_AUDIT02'
source=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
class Info(c.Structure):
    _fields_=[('attributes',I),('born',w.FILETIME),('at',w.FILETIME),('mt',w.FILETIME),
              ('volume',I),('high',I),('low',I),('links',I),('ih',I),('il',I)]
newhandle=call(krn,'CreateFileW',[w.LPCWSTR,I,I,P,I,I,P],P)
close=call(krn,'CloseHandle',[P])
def require(b,k):
    if not b:raise ValueError(k)
def private_root(user):
    return D/('store_'+sha((PORT+'|'+user).encode('ascii'))[:20])
@contextmanager
def secure(user,folder):
    sd=P()
    acl='O:'+user+'D:P(A;'+('OICI' if folder else '')+';FA;;;'+user+')'
    ok(call(adv,'ConvertStringSecurityDescriptorToSecurityDescriptorW',[w.LPCWSTR,I,P,P])(acl,1,ref(sd),None))
    a=Security(c.sizeof(Security),sd,False)
    try:yield ref(a)
    finally:call(krn,'LocalFree',[P],P)(sd)
def security(h,user,folder,explicit=True):
    owner,acl,sd=P(),P(),P()
    rc=call(adv,'GetSecurityInfo',[P,I,I,P,P,P,P,P],I)(h,1,5,ref(owner),None,ref(acl),None,ref(sd))
    require(rc==0 and owner.value and acl.value,'get-acl')
    try:
        control,rev=w.WORD(),I()
        ok(call(adv,'GetSecurityDescriptorControl',[P,P,P])(sd,ref(control),ref(rev)))
        require(not explicit or control.value&4096,'inheritance')
        require(Header.from_address(acl.value).count==1,'single-grant')
        ace=P()
        ok(call(adv,'GetAce',[P,I,P])(acl,0,ref(ace)))
        flags=w.BYTE.from_address(ace.value+1).value
        require(w.BYTE.from_address(ace.value).value==0 and
           flags==(3 if folder else 0)+(0 if explicit else 16) and
           I.from_address(ace.value+4).value==0x1f01ff,'allow-only')
        tag=c.c_wchar_p()
        ok(call(adv,'ConvertSidToStringSidW',[P,P])(owner,ref(tag)))
        try:require(tag.value==user,'owner')
        finally:call(krn,'LocalFree',[P],P)(tag)
        require(call(adv,'EqualSid',[P,P])(owner,ace.value+8),'foreign')
    finally:call(krn,'LocalFree',[P],P)(sd)
def identity(h,p,folder):
    v=Info()
    ok(call(krn,'GetFileInformationByHandle',[P,P])(h,ref(v)))
    require(not v.attributes&1024 and bool(v.attributes&16)==folder and
            (folder or v.links==1),'not-direct')
    out=c.create_unicode_buffer(32768)
    n=call(krn,'GetFinalPathNameByHandleW',[P,P,I,I],I)(h,out,len(out),0)
    require(0<n<len(out) and os.path.normcase(os.path.normpath(out.value.removeprefix('\\\\?\\')))==os.path.normcase(str(p)),'canonical')
    return (v.volume,v.ih,v.il,v.born.dwHighDateTime,v.born.dwLowDateTime)
@contextmanager
def held(p,user=None,folder=True,explicit=True):
    # Share read only. No rename, delete or writable handle during use.
    h=newhandle(str(p),(0x81 if folder else 0x80000000)|(0x20000 if user else 0),1,None,3,0x02200000,None)
    ok(h not in (P(-1).value,None))
    try:
        before=identity(h,p,folder)
        if user:security(h,user,folder,explicit)
        yield before
        require(before==identity(h,p,folder),'changed')
        if user:security(h,user,folder,explicit)
    finally:ok(close(h))
def write(p,b,user):
    with secure(user,False) as a:
        h=newhandle(str(p),0xc0000000,0,a,1,128,None)
        ok(h not in (P(-1).value,None))
    with os.fdopen(msvcrt.open_osfhandle(h,os.O_RDWR|os.O_BINARY),'w+b') as f:
        st=identity(h,p,False)
        security(h,user,False)
        require(f.write(b)==len(b),'short')
        f.flush()
        os.fsync(f.fileno())
        f.seek(0)
        require(f.read()==b and identity(h,p,False)==st,'readback')
        security(h,user,False)
    with held(p,user,False) as key:
        require(st==key and p.read_bytes()==b,'path-identity')
    return st
def folder(p,user):
    with secure(user,True) as a:
        ok(call(krn,'CreateDirectoryW',[w.LPCWSTR,P])(str(p),a))
@contextmanager
def chain(user,create=False):
    p=private_root(user)
    with ExitStack() as stack:
        seq=[]
        for parent in reversed(p.parents):
            seq.append(stack.enter_context(held(parent)))
        if create:folder(p,user)
        seq.append(stack.enter_context(held(p,user)))
        if create:folder(p/'ssh_log',user)
        seq.append(stack.enter_context(held(p/'ssh_log',user)))
        require(len(set(seq))==len(seq) and all(r[0]==seq[0][0] for r in seq),'chain')
        yield p,seq
def jsonb(v):return json.dumps(v,sort_keys=True,separators=(',',':')).encode('ascii')
def contents(p,user,seq):
    with ExitStack() as stack:
        pair={}
        for name,want in [('ssh_log.py',WRAP),('INSTALL_31B2.sh',s.BOUND)]:
            pair[name]=stack.enter_context(held(p/name,user,False))
            require(sha((p/name).read_bytes())==want,'bytes')
        return jsonb(dict(domain=PORT,chain=seq,files=pair,baseline=WRAP,request=s.BOUND,cell='DenseTNT'))
def main():
    user=s.owner()
    port=source.read_bytes()
    eq('original software',sha(port),WRAP)
    eq('generator',sha((D/'pack_o.py').read_bytes()),'44e6e296589e85cca8919c780a2857bf45ded102a4c5c5a33eb9d1909ca2c610')
    import pack_o
    eq('generator location',Path(pack_o.__file__)==D/'pack_o.py',True)
    b=pack_o.make()
    eq('request',sha(b),s.BOUND)
    eq('bytes',len(b),340316)
    with chain(user,True) as (p,seq):
        write(p/'ssh_log.py',port,user)
        write(p/'INSTALL_31B2.sh',b,user)
        receipt=contents(p,user,seq)
        record=write(p/'prepared.json',receipt,user)
        eq('direct chain and private descendants protected',True,True)
    with chain(user) as (p,seq):
        with held(p/'prepared.json',user,False) as refkey:
            eq('receipt identity',record==refkey,True)
            eq('same chain role identities and bytes',receipt==(p/'prepared.json').read_bytes()==contents(p,user,seq),True)
        eq('unissued',list((p/'ssh_log').iterdir())==[],True)
    print('PRIVATE SOFTWARE READY',PORT,'No grant, command, slot or live receipt.')
if __name__=='__main__':main()
