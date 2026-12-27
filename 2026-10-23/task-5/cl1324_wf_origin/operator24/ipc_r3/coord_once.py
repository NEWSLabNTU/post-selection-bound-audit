"""Single local administrative exchange. No experiment imports or network."""
import os,sys,json,socket,stat,struct,hashlib,resource,subprocess,time,secrets,select,base64,re
from pathlib import Path
HOME=Path('/home/thsxw')
ROOT=HOME/'WF_O_LINK24'
CODE=ROOT/'code'
STATE=ROOT/'state'
SOCK=str(STATE/'release.sock')
ORIG=HOME/'WF_CL1324'/'state'
RUN='WF-O-CL1307-a01'
OP='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
COORD='01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
EXE='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
BOOT='a11acd87-d3ec-4314-b818-3d5377592b66'
LIMIT=64*1024*1024
UID=1000090
def need(x):
    if not x:raise ValueError('retain')
# Same production ABI as CL1318 supervisor.py:14-18,24-44 (#9666, #9670).
MFD_CLOEXEC,MFD_ALLOW_SEALING=1,2
F_ADD_SEALS,F_GET_SEALS=1033,1034
F_SEAL_SEAL,F_SEAL_SHRINK,F_SEAL_GROW,F_SEAL_WRITE=1,2,4,8
SEAL=F_SEAL_WRITE|F_SEAL_GROW|F_SEAL_SHRINK|F_SEAL_SEAL
def memfd_creator():
    import ctypes,fcntl
    need(sys.platform=='linux' and os.uname().machine=='x86_64')
    need(callable(fcntl.fcntl) and callable(os.get_inheritable) and callable(os.pread))
    create=ctypes.CDLL(None,use_errno=True).memfd_create
    create.argtypes=(ctypes.c_char_p,ctypes.c_uint)
    create.restype=ctypes.c_int
    return create
def pidfd_opener():
    # #9701: Linux x86_64 LP64, __NR_pidfd_open 434, libc syscall.
    # Resolve only at startup. The sole call is for the kernel-reported peer.
    import ctypes
    need(sys.platform=='linux' and os.uname().machine=='x86_64')
    need(ctypes.sizeof(ctypes.c_void_p)==ctypes.sizeof(ctypes.c_long)==8)
    invoke=ctypes.CDLL(None,use_errno=True).syscall
    invoke.argtypes=(ctypes.c_long,)
    invoke.restype=ctypes.c_long
    def open_peer(pid):
        need(type(pid) is int and 1<pid<2**31 and pid!=os.getpid())
        fd=invoke(434,ctypes.c_long(pid),ctypes.c_long(0))
        if fd<0:raise OSError(ctypes.get_errno(),'pidfd_open')
        try:
            need(fd>2 and not os.get_inheritable(fd))
            return fd
        except BaseException:
            os.close(fd)
            raise
    return open_peer
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(x):return type(x) is str and re.fullmatch('[0-9a-f]{64}',x) and len(set(x))>1
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def parse(b):
    x=json.loads(b)
    need(type(x) is dict and wire(x)==b)
    return x
def exact(p,h):
    s=p.lstat()
    need(s.st_uid==UID and s.st_nlink==1 and stat.S_ISREG(s.st_mode) and stat.S_IMODE(s.st_mode)==0o600)
    need(p.resolve(strict=True)==p and digest(h))
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        need(os.fstat(f.fileno()).st_ino==s.st_ino)
        b=f.read()
        need(s.st_ctime_ns==os.fstat(f.fileno()).st_ctime_ns and len(b)==s.st_size and sha(b)==h)
    return b
def publish(name,record):
    b=wire(record)
    p=STATE/name
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    fd=os.open(STATE,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
    return sha(exact(p,sha(b)))
def harden():
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(os.getuid()==os.geteuid()==UID and os.getgid()==os.getegid() and os.nice(0)==0)
    need(socket.gethostname()=='newslab-server-241' and sys.executable==PY and sha(Path(PY).read_bytes())==EXE)
    memfd_creator()  # resolve only, no descriptor allocation at registration
    pidfd_opener()
    need(hasattr(socket,'SCM_CREDENTIALS'))
    need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()==BOOT)
    need(os.getenv('CUDA_VISIBLE_DEVICES')=='' and not any(os.getenv(k) for k in ('PYTHONPATH','LD_PRELOAD','LD_LIBRARY_PATH')))
    for p in (HOME,ROOT,CODE,STATE):
        st=p.lstat()
        need(p.resolve(strict=True)==p and stat.S_ISDIR(st.st_mode) and st.st_uid==UID and stat.S_IMODE(st.st_mode)==0o700)
def check_code(layout):
    m=parse(exact(ROOT/'LAYOUT.json',layout))
    need(set(m)=={'wf_main.py','coord_once.py','send24.py','operator_entry24.py','wf_parent24.py','event241.py'})
    need({p.name for p in CODE.iterdir()}==set(m))
    for k,v in m.items():exact(CODE/k,v)
    return m
def intent(anchor,leader,layout):
    path=STATE/'COORD_INTENT'
    b=exact(path,sha(path.read_bytes()))
    r=parse(b)
    need(r['anchor']==sha(wire(anchor)) and r['registration']==anchor['registration'])
    need(r['role']==COORD and r['pid']==leader and r['layout']==layout)
    return sha(b)
def pane(wf):
    # The two named original panes only. Never enumerate other sessions.
    label,target='WFO1307a01',RUN if wf else RUN+'-coord'
    path,server,_=os.environ['TMUX'].split(',')
    need(path=='/tmp/tmux-1000090/WFO1307a01')
    row=subprocess.check_output(['/usr/bin/tmux','-L',label,'display-message','-p','-t',target+':',
         '#{session_name} #{pane_pid} #{pane_dead} #{window_panes} #{session_windows} #{pid}'],
         env={'HOME':str(HOME),'PATH':'/usr/bin:/bin','LC_ALL':'C'},stdin=subprocess.DEVNULL,
         stderr=subprocess.DEVNULL,timeout=15).decode('ascii').split()
    need(row[0]==target and row[2:]==['0','1','1',server])
    return int(row[1])
def physical(pid,wf,layout):
    # Only the bound endpoint's process identity. No environment or fd walk.
    proc=Path('/proc')/str(pid)
    leader=pane(wf)
    raw=(proc/'stat').read_bytes().rsplit(b')',1)[1].split()
    need((pid if wf else int(raw[1]))==leader and raw[0] not in (b'X',b'Z'))
    name='wf_main.py' if wf else 'coord_once.py'
    argv=(proc/'cmdline').read_bytes()
    expected=[PY,'-I','-B',str(CODE/name),layout]
    need(argv==b''.join(x.encode()+b'\0' for x in expected))
    need((proc/'exe').samefile(PY) and proc.stat().st_uid==UID)
    return dict(boot=BOOT,pid=pid,leader=leader,server=os.environ['TMUX'].split(',')[1],role=OP if wf else COORD,
                tick=int(raw[19]),argv=sha(argv),layout=layout)
class Peer:
    def __init__(self,s,wf,layout):
        self.s=s
        self.wf=wf
        self.layout=layout
        pid,uid,gid=struct.unpack('3i',s.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12))
        need(uid==UID and gid==os.getgid() and pid>1 and pid!=os.getpid())
        self.cred=(pid,uid,gid)
        self.fd=pidfd_opener()(pid)
        self.identity=physical(pid,wf,layout)
        self.live()
    def live(self):
        need(not select.select([self.fd],[],[],0)[0])
        need(self.identity==physical(self.cred[0],self.wf,self.layout))
    def close(self):
        os.close(self.fd)
        self.s.close()
    def send(self,obj):
        b=wire(obj)
        need(0<len(b)<=LIMIT)
        self.s.sendall(struct.pack('!I',len(b))+b)
    def take(self,n):
        data=bytearray()
        while len(data)<n:
            b,anc,flags,_=self.s.recvmsg(min(65536,n-len(data)),socket.CMSG_SPACE(12))
            need(b and not flags & (socket.MSG_TRUNC|socket.MSG_CTRUNC))
            need(len(anc)==1 and anc[0][:2]==(socket.SOL_SOCKET,socket.SCM_CREDENTIALS))
            need(struct.unpack('3i',anc[0][2])==self.cred)
            data.extend(b)
        return bytes(data)
    def receive(self):
        n=struct.unpack('!I',self.take(4))[0]
        need(0<n<=LIMIT)
        return parse(self.take(n))
def channel():
    s=socket.socket(socket.AF_UNIX,socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET,socket.SO_PASSCRED,1)
    return s
def check_reg(reg,who,main_sha):
    r=parse(exact(ORIG/'O.registration.json',reg))
    need(r['role']=='O' and r['handler']==str(CODE/'wf_main.py') and r['handler_sha']==main_sha)
    need((r['pid'],r['starttick'],r['argv'],r['boot'])==(who['pid'],who['tick'],who['argv'],who['boot']))
    need(r['manifest']=='ada8ae62927a476b2893e9330c3920c449c2e9fe515e4c707ada18cf4e240976')
    need(r['prepared']=='2956760debc5e922077720e9fe27b5f38a349116714d41b2c5051601cc25b7e0')
def decode(bundle,anchor):
    need(set(bundle)=={'decision','originals'} and type(bundle['originals']) is dict)
    raw=base64.b64decode(bundle['decision'],validate=True)
    need(sha(raw)==anchor['decision'])
    d=parse(raw)
    need(d['registration']==anchor['registration'] and d['run']==RUN and d['op']==OP)
    need(d['ready24']==anchor['ready'] and d['registrar24']==COORD)
    keys=set(('review pc_off slot custody peaks runtime operator isolation order code independent '
              'restricted_output site F_readback C_readback F_exit C_exit full_accept accept32 release').split())
    if d['priority']=='AFTER_HP07':keys.update(('hp_finished','hp_release'))
    need(type(bundle['originals']) is dict and set(bundle['originals'])==keys)
    records={k:base64.b64decode(v,validate=True) for k,v in bundle['originals'].items()}
    need({k:sha(v) for k,v in records.items()}==d['proofs'])
    need(d['proofs']['pc_off']=='cb79ea61a8992450516029dbb4a0a6e56de596f2575812879d4b742a41e53d49')
    need(anchor['authority']==COORD and anchor['run']==RUN)
    need(set(anchor)=={'authority','run','registration','ready','decision','release','slot','order'})
    for k in ('slot','order','release'):need(d['proofs'][k]==anchor[k])
    return anchor['registration'],anchor['decision'],raw,records

"""Appended to wire24.py. Only the original 241 coordinator calls this producer."""
def sealed(name):
    import fcntl
    fd=int(os.environ.pop(name))
    need(fd>=3 and os.readlink('/proc/self/fd/'+str(fd))=='/memfd:'+name+' (deleted)')
    s=os.fstat(fd)
    need(stat.S_ISREG(s.st_mode) and s.st_uid==UID and s.st_nlink==0 and 0<s.st_size<=LIMIT)
    need(fcntl.fcntl(fd,F_GET_SEALS)==SEAL)
    data=os.pread(fd,s.st_size,0)
    os.close(fd)
    need(len(data)==s.st_size)
    return parse(data)
def send_one():
    harden()
    need(len(sys.argv)==2 and sys.argv[0]==str(CODE/'coord_once.py'))
    layout=sys.argv[1]
    m=check_code(layout)
    me=physical(os.getpid(),False,layout)
    anchor=sealed('WF_AUTH_PIN')
    bundle=sealed('WF_ADMIN_DATA')
    decode(bundle,anchor)
    origin=intent(anchor,me['leader'],layout)
    ready=parse(exact(STATE/'READY',anchor['ready']))
    need(ready['registration']==anchor['registration'] and ready['role']==OP and ready['run']==RUN)
    need(digest(ready['challenge']))
    check_reg(ready['registration'],ready['physical'],m['wf_main.py'])
    with channel() as s:
        s.connect(SOCK)
        peer=Peer(s,True,layout)
        try:
            need(peer.identity==ready['physical'])
            tag=peer.receive()
            need(digest(tag['nonce']) and tag==dict(nonce=tag['nonce'],ready=anchor['ready'],
                 registration=anchor['registration'],operator=peer.identity,producer=me))
            peer.send(dict(tag=tag,anchor=anchor))
            c=peer.receive()
            need(c['nonce']==tag['nonce'] and c['anchor']==sha(wire(anchor)))
            bound=parse(exact(STATE/'COMMITMENT',c['commitment']))
            need(bound['channel']==tag and bound['anchor']==anchor and bound['intent']==origin)
            peer.live()
            peer.send(bundle)
            reply=peer.receive()
            need(reply['channel']==tag)
            receipt=reply['receipt']
            out=parse(exact(STATE/'WF_RETURN',receipt))
            need(out['channel']==tag)
            result=out['result']
            need(set(result)=={'received','handover'})
            h=parse(exact(ORIG/'O.handover.json',result['handover']))
            r=parse(exact(HOME/(RUN+'.server23')/'received.json',result['received']))
            need(h['authority']==anchor['decision'] and h['received']==result['received'])
            need(h['order']==anchor['order'] and h['gpu']['apps']==[] and h['downstream_release'] is False)
            need(len(r['o_pins'])==39 and r['o_wait']['shell_rc']==r['o_wait']['outer_rc']==0)
            need(r['downstream_release'] is False and r['o_priority']['mtr06_release']==anchor['release'])
            peer.live()
            peer.send(dict(ack=receipt,nonce=tag['nonce']))
            need(peer.receive()==dict(end=receipt))
            publish('COORD_RETURN',dict(receipt=receipt,result=result,at=time.time_ns()))
        finally:peer.close()

if __name__=='__main__':
    try:send_one()
    except BaseException:
        try:publish('COORD_HOLD',dict(at=time.time_ns(),pid=os.getpid()))
        except BaseException:pass
        sys.exit(42)
