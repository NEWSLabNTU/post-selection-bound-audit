"""Single lifetime, private socketpairs. No pathname listener or path request."""
from contextlib import ExitStack
import array,fcntl,hashlib,json,os,socket,stat,struct,subprocess,sys,time
from pathlib import Path

SEEDS=(20261006,20261007,20261008)
GPU='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
ENV='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
PY=ENV+'/bin/python'
MODEL='/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
CODE='/home/thsxw/cl131/cl1005_multiobj/heldout/HP07-a04.code'
BASE='/home/thsxw/cl131/cl1005_multiobj/heldout/pair1303_a04'
RUNTIME=('/usr','/etc/ld.so.cache','/etc/passwd','/etc/group','/etc/nsswitch.conf',
         '/etc/localtime','/sys',ENV,MODEL,CODE)
DEVICES=('/dev/nvidiactl','/dev/nvidia-uvm','/dev/nvidia0')
OPTIONAL=('/dev/nvidia-uvm-tools','/dev/nvidia-modeset')
PYHASH='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
BWRAP='bf6cf3d4456665f5d80c14eb79a76e0ce87b39a0883e614a161658b4ec33492c'
SMI='145cc0ce04286ca2cddc7f39eb63b2cfc1431609125604d3aafdf37631e8c0be'
OBJECTS='972992bd15dfe7d9ddc016853db5f8ec2da56fe6fcb0204076ff1c01e36642ef'
HELLO=struct.Struct('!IQQ32s32s')
AUTH=struct.Struct('!IIQ32s32s')
CRED=struct.Struct('3i')
LEVEL=socket.SOL_SOCKET
def need(ok):
    if not ok:raise RuntimeError('LOCK')
def h(x):return hashlib.sha256(x).digest()
def wire(x):return (json.dumps(x,separators=(',',':'))+'\n').encode()
def channel():
    host,peer=socket.socketpair(socket.AF_UNIX,socket.SOCK_SEQPACKET)
    host.setsockopt(LEVEL,socket.SO_PASSCRED,1)
    return host,peer
def send_fd(s,b,fd):
    need(s.sendmsg([b],[(LEVEL,socket.SCM_RIGHTS,array.array('i',[fd]))])==len(b))
def take_fd(s,want):
    b,anc,flags,_=s.recvmsg(len(want),socket.CMSG_SPACE(4),socket.MSG_CMSG_CLOEXEC)
    fds=[]
    try:
        for level,t,raw in anc:
            need((level,t)==(LEVEL,socket.SCM_RIGHTS))
            a=array.array('i');a.frombytes(raw);fds.extend(a)
        need(not flags&(socket.MSG_TRUNC|socket.MSG_CTRUNC) and len(fds)==1)
        if s.type==socket.SOCK_STREAM:
            while len(b)<len(want):
                part=s.recv(len(want)-len(b));need(part);b+=part
        need(b==want and not os.get_inheritable(fds[0]))
        return fds.pop()
    finally:
        for f in fds:os.close(f)
def receive(s,n):
    b,anc,flags,_=s.recvmsg(n+1,socket.CMSG_SPACE(CRED.size),socket.MSG_CMSG_CLOEXEC)
    for level,t,data in anc:
        if (level,t)==(LEVEL,socket.SCM_RIGHTS):
            a=array.array('i');a.frombytes(data)
            for f in a:os.close(f)
    need(len(b)==n and not flags&(socket.MSG_TRUNC|socket.MSG_CTRUNC))
    need(len(anc)==1 and anc[0][:2]==(LEVEL,socket.SCM_CREDENTIALS))
    pid,uid,gid=CRED.unpack(anc[0][2])
    need(pid>1 and uid==os.geteuid()!=0 and gid==os.getegid())
    return pid,b
def history(r):
    need(h(wire(r['objects'])).hex()==OBJECTS)
    items=[x[2] for x in r['objects'] if x[0]=='H']
    need(len(items)==len(set(items))==15)
    return items

# Original outer operator, after external admission. This builds no weight mount.
def sandbox(r,env,argv):
    for name,d in ((PY,PYHASH),('/usr/bin/bwrap',BWRAP),('/usr/bin/nvidia-smi',SMI)):
        need(h(Path(name).read_bytes()).hex()==d)
    need(sys.executable==PY and r['python_sha256']==PYHASH)
    args=['/usr/bin/bwrap','--unshare-net','--unshare-ipc','--unshare-pid','--new-session',
          '--die-with-parent','--cap-drop','ALL','--clearenv','--proc','/proc','--dev','/dev',
          '--perms','0700','--tmpfs','/tmp','--chmod','0700','/tmp']
    for p in (*RUNTIME,*history(r)):
        args+=['--ro-bind',p,p]
    for name in ('lib','lib64','bin','sbin'):
        args+=['--symlink','usr/'+name,'/'+name]
    for p in DEVICES+OPTIONAL:
        if p in DEVICES or os.path.exists(p):args+=['--dev-bind',p,p]
    for key,val in env.items():args+=['--setenv',key,val]
    return args+['--bind',BASE,BASE,'--chdir','/tmp','--',*argv]

# Exact Linux character nodes provided by bwrap --dev. Both ends lstat
# their own names. A separately bound node must be the same host inode.
STANDARD={'/dev/null':(1,3),'/dev/zero':(1,5),'/dev/full':(1,7),
          '/dev/random':(1,8),'/dev/urandom':(1,9),'/dev/tty':(5,0)}

def mounts(r,raw):
    table={}
    origins={}
    nodes=[]
    for line in raw.decode().splitlines():
        left,right=line.split(' - ',1)
        parts=left.split()
        path=parts[4]
        need(path not in table and not any(x.startswith(('shared:','master:')) for x in parts[6:]))
        table[path]=(set(parts[5].split(',')),right.split()[0])
        origins[path]=(parts[2],parts[3])
    need(table['/'][1]=='tmpfs' and table['/tmp'][1]=='tmpfs' and table['/dev'][1]=='tmpfs')
    need(table['/proc'][1]=='proc' and 'rw' in table[BASE][0] and 'rw' in table['/tmp'][0])
    # Guest path checks alone cannot validate the host side of --ro-bind.
    # Anchor on the already canonical CODE and BASE under the original home.
    # Compare the kernel filesystem device and actual root, including leaf.
    device,root=origins[CODE]
    prefix='/home' if root==CODE[len('/home'):] else ''
    need(root==CODE[len(prefix):])
    for name in (BASE,*history(r)):
        need(name.startswith('/home/thsxw/'))
        need(origins[name]==(device,name[len(prefix):]))
    ro=set(RUNTIME)|set(history(r))
    for path in ro:need('ro' in table[path][0] and 'rw' not in table[path][0])
    need(set(DEVICES)<=set(table))
    special={'/','/tmp','/dev','/dev/pts','/dev/shm','/proc',BASE,*DEVICES,*OPTIONAL}
    weights=[x[2] for x in r['objects'] if x[0]=='pair']
    for path,(opts,fs) in table.items():
        if path=='/':continue
        need(all(path!=w and not path.startswith(w+'/') and not w.startswith(path+'/') for w in weights))
        if path in STANDARD:
            st=os.lstat(path)
            need(stat.S_ISCHR(st.st_mode) and (os.major(st.st_rdev),os.minor(st.st_rdev))==STANDARD[path])
            nodes.append((path,st.st_dev,st.st_ino,st.st_rdev))
            continue
        if path in special or path in ro:continue
        need(path.startswith(('/proc/','/sys/','/usr/')) and 'ro' in opts)
    return h(raw+b'\0'+wire(nodes))

def born(p):
    f=(p/'stat').read_text().rsplit(')',1)[1].split()
    need(f[0]!='Z')
    return int(f[1]),int(f[19])
def endpoint(pid,local,birth,ppid=None):
    p=Path('/proc')/str(pid)
    parent,t=born(p)
    fields=dict(x.split(':',1) for x in (p/'status').read_text().splitlines() if ':' in x)
    need(t==birth and p.stat().st_uid==os.geteuid() and (ppid is None or ppid==parent))
    ids=list(map(int,fields['NSpid'].split()))
    need(ids[0]==pid and ids[-1]==local and len(ids)>1)
    need(os.stat(p/'exe')==os.stat(PY) or os.path.samefile(p/'exe',PY))
    need(all(int(fields[k],16)==0 for k in ('CapEff','CapPrm','CapAmb')))
    for ns in ('net','pid','mnt','ipc'):
        node=p/'ns'/ns
        need(os.readlink(node)!=os.readlink('/proc/self/ns/'+ns))
        if ppid is not None:need(os.readlink(node)==os.readlink('/proc/%d/ns/%s'%(ppid,ns)))
    return p

# Guest parent. fd 0 was a dedicated socket, saved before redirecting stdio.
def attach(fd,r,admission):
    global control
    control=socket.socket(fileno=fd)
    need(control.type==socket.SOCK_SEQPACKET and control.family==socket.AF_UNIX)
    os.register_at_fork(after_in_child=control.close)
    need(r['entry']==CODE and sys.executable==PY and os.getuid()==os.geteuid()==r['uid']!=0)
    for name in (CODE,BASE,'/tmp'):
        st=os.stat(name,follow_symlinks=False)
        need(stat.S_ISDIR(st.st_mode) and stat.S_IMODE(st.st_mode)==0o700 and st.st_uid==os.getuid())
    for p in (PY,CODE,MODEL):need(os.statvfs(p).f_flag&os.ST_RDONLY)
    need(h(Path('/proc/self/exe').read_bytes()).hex()==PYHASH)
    view=mounts(r,Path('/proc/self/mountinfo').read_bytes())
    b=HELLO.pack(os.getpid(),born(Path('/proc/self'))[1],os.getuid(),view,bytes.fromhex(admission))
    need(control.send(b)==len(b) and control.recv(33)==h(b))
def release(task,token):
    s=task.site
    need(s.ready and s.historical_receipts_same_grant(SEEDS) and s.counter.fd is None)
    need(tuple(s.completed)==SEEDS[:SEEDS.index(task.seed)] and task.checked and task.released)
    need(s.current_identity(task)==task.ref)
    b=AUTH.pack(task.seed,task.pid,task.ref['birth'],bytes.fromhex(s.history),token)
    need(control.send(b)==len(b))
    with socket.socket(fileno=take_fd(control,h(b))) as link:
        send_fd(task.ctl,token,link.fileno())
def accept(ctl,token):
    s=socket.socket(fileno=take_fd(ctl,token))
    need(s.type==socket.SOCK_SEQPACKET and ctl.recv(1)==b'')
    return s

def claim(site,seed,ticket):
    book=site.counter
    need(site.active and site.seed==seed==book.seed and os.getpid()==site.child_pid)
    need(ticket.book is book and ticket.authorized_before_open() and book.seq==book.total==1)
    need(not getattr(site,'fd_requested',False))
    site.fd_requested=True
    request=b'W'+site.lease_token+book.chain
    need(site.device_link.send(request)==len(request))
    fd=take_fd(site.device_link,h(request))
    try:
        need(fcntl.fcntl(fd,fcntl.F_GETFL)&os.O_ACCMODE==os.O_RDONLY)
        need(os.lseek(fd,0,os.SEEK_CUR)==0)
        return fd
    except BaseException:
        os.close(fd);raise
def attest(site):
    i=getattr(site,'pid_checks',0)
    need(i in (0,1) and site.fd_requested)
    b=bytes([65+i])+site.lease_token
    need(site.device_link.send(b)==len(b) and site.device_link.recv(33)==h(b))
    site.pid_checks=i+1
    if i==1:site.device_link.close()
    return True

def gpu(pid):
    def get(q):
        return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-'+q,
              '--format=csv,noheader,nounits'],env={'PATH':'/usr/bin:/bin','LANG':'C'},
              stdin=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=40).decode().strip()
    need(get('gpu=uuid')==GPU and get('compute-apps=pid')==('' if pid is None else str(pid)))

def deliver(ch,request,path,seen):
    # Path selected from the authenticated operator record, never from a socket.
    with ExitStack() as stack:
        def hold(name,parent,extra):
            fd=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC|extra,dir_fd=parent)
            stack.callback(os.close,fd)
            return fd
        d=hold('/',None,os.O_DIRECTORY)
        parts=path.split('/')[1:]
        for x in parts[:-1]:d=hold(x,d,os.O_DIRECTORY)
        fd=hold(parts[-1],d,os.O_NONBLOCK)
        st=os.fstat(fd)
        key=st.st_dev,st.st_ino
        need(stat.S_ISREG(st.st_mode) and st.st_uid==os.geteuid() and key not in seen)
        seen.add(key)
        send_fd(ch,h(request),fd)

def supervise(host,r,admission,record):
    """Synchronous part of the original outer process. No daemon, thread or listener."""
    parent,b=receive(host,HELLO.size)
    local,birth,uid,view,ad=HELLO.unpack(b)
    need(ad.hex()==admission and uid==os.geteuid()==r['uid'])
    pp=endpoint(parent,local,birth)
    raw=(pp/'mountinfo').read_bytes()
    need(mounts(r,raw)==view)
    record('bound',[parent,local,birth,h(raw).hex()])
    need(host.send(h(b))==32)
    seen=set()
    weights=[row for row in r['objects'] if row[0]=='pair']
    previous=None
    for seed,row in zip(SEEDS,weights):
        sender,msg=receive(host,AUTH.size)
        number,child,born_at,history_digest,token=AUTH.unpack(msg)
        need(sender==parent and number==seed and row[1]=='weight_%d'%seed and row[-1]==1)
        need(history_digest!=bytes(32) and previous in (None,history_digest))
        previous=history_digest
        need(token==h(wire([r['run'],r['grant'],seed,child,born_at,'GPU0'])))
        endpoint(parent,local,birth)
        gpu(None)
        record('lease%d'%seed,[parent,child,born_at,history_digest.hex()])
        server,peer=channel()
        with server:
            with peer:send_fd(host,h(msg),peer.fileno())
            pid,req=receive(server,65)
            need(req[:33]==b'W'+token and req[33:]!=bytes(32))
            endpoint(parent,local,birth)
            endpoint(pid,child,born_at,parent)
            record('claim%d'%seed,[parent,pid,child,born_at,req[33:].hex()])
            deliver(server,req,row[2],seen)
            for i in (0,1):
                worker,check=receive(server,33)
                need(worker==pid and check==bytes([65+i])+token)
                endpoint(pid,child,born_at,parent)
                gpu(pid)
                record('gpu%d_%d'%(seed,i),[pid,born_at,GPU])
                need(server.send(h(check))==32)
            need(server.recv(1)==b'')
    need(len(seen)==3 and host.recv(1)==b'')
    return parent
