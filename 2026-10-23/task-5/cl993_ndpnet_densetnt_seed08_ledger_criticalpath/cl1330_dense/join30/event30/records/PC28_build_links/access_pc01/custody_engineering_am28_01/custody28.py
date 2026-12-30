"""Windows custody adapter for one holder-owned original log instance.
No transport or automatic entry point. Operations fail closed. ACLs are never rewritten.
"""
import ctypes as ct
from ctypes import wintypes as wt
import hashlib, json, os, stat, sys
from pathlib import Path

K=ct.WinDLL('kernel32',use_last_error=True)
A=ct.WinDLL('advapi32',use_last_error=True)
P=ct.c_void_p
W=wt.DWORD
H=wt.HANDLE
pp=ct.POINTER(P)
def api(lib,name,ret,*args):
    f=getattr(lib,name)
    f.restype=ret
    f.argtypes=list(args)
    return f
class Info(ct.Structure):
    _fields_=[('attrs',W),('created',wt.FILETIME),('access',wt.FILETIME),('write',wt.FILETIME),
              ('vol',W),('hi',W),('lo',W),('links',W),('id_hi',W),('id_lo',W)]
open_file=api(K,'CreateFileW',H,wt.LPCWSTR,W,W,P,W,W,H)
info=api(K,'GetFileInformationByHandle',wt.BOOL,H,ct.POINTER(Info))
close=api(K,'CloseHandle',wt.BOOL,H)
free=api(K,'LocalFree',P,P)
process=api(K,'GetCurrentProcess',H)
token=api(A,'OpenProcessToken',wt.BOOL,H,W,ct.POINTER(H))
get_token=api(A,'GetTokenInformation',wt.BOOL,H,ct.c_int,P,W,ct.POINTER(W))
getsec=api(A,'GetSecurityInfo',W,H,W,W,pp,pp,pp,pp,pp)
getace=api(A,'GetAce',wt.BOOL,P,W,pp)
same_sid=api(A,'EqualSid',wt.BOOL,P,P)
well_formed=api(A,'IsValidAcl',wt.BOOL,P)
sid_string=api(A,'ConvertSidToStringSidW',wt.BOOL,P,pp)

class Hold(ValueError): pass
def require(value,why):
    if not value: raise Hold(why)
def sha(b):return hashlib.sha256(b).hexdigest()
def canon(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True)+'\n').encode('ascii')
def store(p,b):
    with p.open('xb') as out:
        require(out.write(b)==len(b),'short-write')
        out.flush()
        os.fsync(out.fileno())

def current():
    h=H()
    require(token(process(),8,ct.byref(h)),'account')
    try:
        raw=ct.create_string_buffer(2048)
        size=W()
        require(get_token(h,1,raw,len(raw),ct.byref(size)),'account-info')
        return raw
    finally:require(close(h),'token-close')

def sidkind(s,my):
    if same_sid(s,my):return 'owner'
    q=P()
    require(sid_string(s,ct.byref(q)),'sid')
    try:
        who=ct.wstring_at(q)
        if who in ('S-1-5-18','S-1-5-32-544'):return 'os'
        return 'other'
    finally:free(q)
def access(h,buf):
    own,acl,sec=P(),P(),P()
    selfsid=P.from_buffer(buf).value
    require(getsec(h,1,5,ct.byref(own),None,ct.byref(acl),None,ct.byref(sec))==0,'acl')
    try:
        require(own.value and acl.value and well_formed(acl),'descriptor')
        count=ct.c_ushort.from_address(acl.value+4).value
        entries=[]
        for i in range(count):
            a=P()
            require(getace(acl,i,ct.byref(a)),'ace')
            kind=ct.c_ubyte.from_address(a.value).value
            flags=ct.c_ubyte.from_address(a.value+1).value
            mask=W.from_address(a.value+4).value
            require(kind in (0,1),'ace-format')
            entries.append((kind,flags,mask,sidkind(a.value+8,selfsid)))
        return sidkind(own,selfsid),tuple(entries)
    finally:free(sec)

def protect(state,is_dir):
    owner,entries=state
    require(owner=='owner' and entries,'owner')
    for k,flags,mask,role in entries:
        require(k==0 and role=='owner','not-private')
    require(any((mask&0x1f01ff)==0x1f01ff and not flags&8 and
                (not is_dir or (flags&7)==3) for _,flags,mask,_ in entries),'no-persistent-owner')
def parent_guard(state):
    owner,entries=state
    require(owner=='owner','boundary-parent')
    for k,flags,mask,role in entries:
        if k==0 and not flags&8 and role=='other':
            require(not mask & (0x40|0xc0000|0x10000000),'boundary-delete-or-dacl')

def acquire(path,directory):
    # Directories permit normal concurrent file work; do not share deletion.
    h=open_file(str(path),0x20080,3 if directory else 1,None,3,0x02200000,None)
    require(h not in (None,P(-1).value),'handle')
    return h
def key(h,directory):
    x=Info()
    require(info(h,ct.byref(x)),'file-info')
    require(not x.attrs&0x400 and bool(x.attrs&16)==directory,'link-or-type')
    require(directory or x.links==1,'link-count')
    return [x.vol,x.id_hi,x.id_lo]
class Locked:
    def __init__(self,work):
        self.work=work
        self.base=work.parents[1]
        self.ids={}
        self.state={}
        self.handles={}
        self.buf=current()
    def __enter__(self):
        try:
            for p in (*reversed(self.work.parents),self.work):
                self.keep(p,True)
            return self
        except BaseException:
            self.finish()
            raise
    def keep(self,path,folder):
        if path in self.handles:
            require(self.handles[path][1]==folder,'handle-type')
            return self.ids[path]
        require(path.is_absolute() and '..' not in path.parts,'bad-path')
        require(path.parent==path or path.parent in self.handles,'unanchored')
        h=acquire(path,folder)
        self.handles[path]=(h,folder)
        ident=key(h,folder)
        self.ids[path]=ident
        if path==self.base.parent:
            parent_guard(access(h,self.buf))
        if path.is_relative_to(self.base):
            self.state[path]=access(h,self.buf)
            protect(self.state[path],folder)
        return ident
    def chain(self,path):
        require(path.is_relative_to(self.work),'outside-work')
        for part in path.relative_to(self.work).parts:
            require(part not in ('','.','..'),'component')
        for node in (*reversed(path.parents),path):self.keep(node,True)
        return self.ids[path]
    def mkdir(self,path):
        require(path.parent in self.state and path.is_relative_to(self.work),'creation-parent')
        path.mkdir()
        self.keep(path,True)
    def read(self,path,limit):
        require(path.parent in self.state,'data-parent')
        self.keep(path,False)
        require(path.stat().st_size<=limit,'size')
        raw=path.read_bytes()
        require(len(raw)==path.stat().st_size,'read')
        return raw
    def put(self,path,b):
        require(path.parent in self.state,'new-parent')
        store(path,b)
        require(self.read(path,len(b))==b,'new-readback')
    def confirm(self):
        for path,(h,folder) in self.handles.items():
            again=acquire(path,folder)
            try:
                require(self.ids[path]==key(h,folder)==key(again,folder),'identity-changed')
                if path==self.base.parent:parent_guard(access(again,self.buf))
                if path in self.state:
                    observation=access(again,self.buf)
                    protect(observation,folder)
                    require(observation==self.state[path],'acl-changed')
            finally:require(close(again),'check-close')
    def finish(self):
        results=[close(h) for h,_ in reversed(tuple(self.handles.values()))]
        self.handles.clear()
        require(all(results),'release')
    def __exit__(self,t,v,b):
        try:
            if not t:self.confirm()
        finally:self.finish()

TAG='DENSE241_ACK28_01'
SCOPE='DenseTNT-CL1330-T1-a01'
DOMAIN='DENSE_ACK28_PRIVATE_A'
WRAPPER='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
PREVIOUS='bde4f8bbbb8ec46ac2babda38cdc2e4dc73535cdc47a2b9532cc278ae8421a26'
REQUEST='72acf611b21181e43c17f640969d9d8654d98bb58e6a7581c6729bbcac52d628'
ORDER='31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd'
def origin(lock,folder,alias,request_sha):
    w=folder/'ssh_log.py'
    data=lock.read(w,65536)
    require(sha(data)==WRAPPER,'wrapper')
    log=folder/'ssh_log'
    lock.chain(log)
    anchors=[lock.ids[p] for p in (*reversed(log.parents),log,w)]
    return dict(domain=alias,tag=TAG,scope=SCOPE,order=ORDER,request=request_sha,
                wrapper=WRAPPER,source_chain=anchors)
def setup(lock,folder,alias,request_sha,wrapper_bytes):
    require(sha(wrapper_bytes)==WRAPPER,'copy-source')
    lock.mkdir(folder)
    lock.put(folder/'ssh_log.py',wrapper_bytes)
    lock.mkdir(folder/'ssh_log')
    descriptor=origin(lock,folder,alias,request_sha)
    lock.put(folder/'binding.json',canon(descriptor))
    return sha(canon(descriptor))
def unused(log):
    # This new instance permits just one numbered call. Never inspect another log.
    require(not os.path.lexists(log/'index.jsonl'),'index-present')
    require(next(log.iterdir(),None) is None,'domain-already-used')
def validate_domain(lock,folder,alias,request_sha,pin):
    lock.chain(folder)
    expected=origin(lock,folder,alias,request_sha)
    raw=lock.read(folder/'binding.json',8192)
    require(sha(raw)==pin and raw==canon(expected),'prior-anchor')
    require(not os.path.lexists(folder/'link.json'),'prior-link')
    unused(folder/'ssh_log')
    lock.confirm()
    return expected
def fields(meta):
    return set(meta)=={'n','host','start','end','request_sha256','rc','stdout_sha256','stderr_sha256'}
def reconcile(lock,folder,role,original,host,status,release,held):
    # Original checker has already compared local transcript to the exact returned streams.
    log=folder/'ssh_log'
    require(status['n']==1 and type(status['n']) is int,'independent-first')
    call=log/('%04d_%s'%(status['n'],host))
    lock.chain(call)
    require([p for p in log.iterdir() if p.is_dir()]==[call],'unrelated-number')
    numbered={}
    for leaf,cap in [('request.txt',32768),('stdout.txt',512),('stderr.txt',4096),('meta.json',4096)]:
        numbered[leaf]=lock.read(call/leaf,cap)
    idx=lock.read(log/'index.jsonl',8192)
    m=json.loads(numbered['meta.json'].decode('utf8'))
    require(fields(m) and m['n']==status['n'] and m['host']==host and
            m['rc']==status['original_rc'],'identifier')
    require(m['request_sha256']==role['request']==sha(original),'request-identity')
    require(m['stdout_sha256']==sha(numbered['stdout.txt']) and
            m['stderr_sha256']==sha(numbered['stderr.txt']),'stream-identity')
    def native(b):return b.replace(b'\n',os.linesep.encode('ascii'))
    require(native(original)==numbered['request.txt'],'complete-request')
    require(native(json.dumps(m,indent=1).encode('utf8'))==numbered['meta.json'],'meta-serialization')
    require(native((json.dumps(m)+'\n').encode('utf8'))==idx,'single-complete-index')
    for leaf,cap in [('local',20),('out',2048),('err',4096),('spent',512),('status',2048)]:
        b=lock.read(held/('ACK28.'+leaf),cap)
        if leaf=='status':require(json.loads(b)==status,'stored-status')
        if leaf=='spent':require(b==(TAG+' '+release+' '+role['request']+'\n').encode('ascii'),'claim')
        if leaf=='local':require(b==str(status['local_rc']).encode('ascii'),'local')
        if leaf=='err':require(not b,'stderr')
    proof=dict(tag=TAG,domain=role['domain'],n=status['n'],release=release,
               manifest=sha(canon(role)),index=sha(idx),meta=sha(numbered['meta.json']),
               original_rc=status['original_rc'],local_rc=status['local_rc'],accepted=status['accepted'])
    lock.confirm()
    lock.put(folder/'link.json',canon(proof))
    return proof
