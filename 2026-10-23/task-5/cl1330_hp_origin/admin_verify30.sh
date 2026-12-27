set -eu
export PATH=/usr/bin:/bin LC_ALL=C
date -Is
/usr/bin/python3 -IBS - <<'PY'
import os,socket,subprocess,hashlib,stat
from pathlib import Path
assert socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090
env='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
py=env+'/bin/python'
lib='/usr/lib/x86_64-linux-gnu/libcrypto.so.3'
u='/usr/bin/unshare'
w='/usr/bin/bwrap'
for name in (py,lib,u,w):
 p=Path(name).resolve(strict=True)
 s=p.stat()
 assert stat.S_ISREG(s.st_mode)
 h=hashlib.sha256(p.read_bytes()).hexdigest()
 print('tool',p,stat.filemode(s.st_mode),s.st_uid,h,flush=True)
 if name==py:assert h=='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
 if name==w:assert h=='bf6cf3d4456665f5d80c14eb79a76e0ce87b39a0883e614a161658b4ec33492c'
 if name==lib:assert s.st_uid==0 and not os.access(p,os.W_OK)
for x in ('user/max_user_namespaces','kernel/unprivileged_userns_clone','kernel/apparmor_restrict_unprivileged_userns'):
 p=Path('/proc/sys')/x
 if os.access(p,os.R_OK):print(x,p.read_text().strip())
for l in Path('/proc/self/status').read_text().splitlines():
 if l.partition(':')[0] in ('CapEff','NoNewPrivs','Seccomp'):print(l)
print('host_ns',[os.readlink('/proc/self/ns/'+x) for x in ('user','mnt','net')],flush=True)
guest=r'''
import os,sys,ctypes as c,socket,struct
def need(ok):
 if not ok:raise RuntimeError('rejected')

class Public:
    def __init__(self,hexkey):
        self.raw=bytes.fromhex(hexkey)
        need(len(self.raw)==32)
        lib=c.CDLL('/usr/lib/x86_64-linux-gnu/libcrypto.so.3')
        def api(name,result,*args):
            f=getattr(lib,name)
            f.restype=result
            f.argtypes=list(args)
            return f
        P,B,N,I=c.c_void_p,c.c_char_p,c.c_size_t,c.c_int
        self.key=api('EVP_PKEY_new_raw_public_key_ex',P,P,B,B,B,N)
        self.free=api('EVP_PKEY_free',None,P)
        self.newctx=api('EVP_MD_CTX_new',P)
        self.endctx=api('EVP_MD_CTX_free',None,P)
        self.init=api('EVP_DigestVerifyInit',I,P,P,P,P,P)
        self.check=api('EVP_DigestVerify',I,P,B,N,B,N)
    def public_bytes_raw(self):return self.raw
    def verify(self,sig,msg):
        need(type(sig) is bytes and len(sig)==64 and type(msg) is bytes)
        k=self.key(None,b'ED25519',None,self.raw,len(self.raw))
        need(k)
        try:
            ctx=self.newctx()
            need(ctx)
            try:
                need(self.init(ctx,None,None,None,k)==1)
                need(self.check(ctx,sig,len(sig),msg,len(msg))==1)
            finally:self.endctx(ctx)
        finally:self.free(k)


print('guest_ns',[os.readlink('/proc/self/ns/'+x) for x in ('user','mnt','net')],flush=True)
with open('/proc/self/mountinfo') as f:
 lines=f.readlines()
need(not any(' shared:' in l or ' master:' in l for l in lines))
need(os.getuid()==os.geteuid()==1000090 and sys.flags.isolated and sys.flags.no_site)
need(all(hasattr(socket,n) for n in ('SO_PEERCRED','SO_PASSCRED','SCM_CREDENTIALS','SOCK_SEQPACKET')))
a,b=socket.socketpair(socket.AF_UNIX,socket.SOCK_SEQPACKET)
with a,b:
 a.setsockopt(socket.SOL_SOCKET,socket.SO_PASSCRED,1)
 b.send(b'v')
 data,anc,flags,_=a.recvmsg(2,socket.CMSG_SPACE(12))
 need(data==b'v' and flags==0 and anc[0][:2]==(socket.SOL_SOCKET,socket.SCM_CREDENTIALS))
 need(anc[0][2]==a.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12)==struct.pack('3i',os.getpid(),os.getuid(),os.getgid()))
print('private mount, identity, local credentials ok',sys.version_info[:3],flush=True)
# RFC 8032 section 7.1 TEST 1, public vector only
key=Public('d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a')
sig=bytes.fromhex('e5564300c360ac729086e2cc806e828a84877f1eb8e5d974d873e06522490155' '5fb8821590a33bacc61e39701cf9b46bd25bf5f0595bbe24655141438e7a100b')
need(key.verify(sig,b'') is None)
try:key.verify(sig[:-1]+b'\x0a',b'')
except RuntimeError:print('EVP six symbols, valid accepted, changed rejected',flush=True)
else:raise RuntimeError('unexpected accept')
'''
a=[u,'--user','--map-current-user','--mount','--propagation','private','--',w,'--unshare-net','--unshare-ipc','--unshare-pid','--new-session','--die-with-parent','--cap-drop','ALL','--clearenv','--proc','/proc','--dev','/dev','--perms','0700','--tmpfs','/tmp']
for p in ('/usr','/etc/ld.so.cache',env):a+=['--ro-bind',p,p]
for n in ('lib','lib64','bin','sbin'):a+=['--symlink','usr/'+n,'/'+n]
a+=['--setenv','PATH','/usr/bin:/bin','--setenv','HOME','/tmp','--chdir','/tmp','--',py,'-IBS','-c',guest]
out=subprocess.run(a,cwd='/',env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8'},stdin=subprocess.DEVNULL,timeout=15)
print('empty namespace rc',out.returncode,flush=True)
sys_rc=out.returncode
raise SystemExit(sys_rc if sys_rc>=0 else 128-sys_rc)
PY
date -Is
