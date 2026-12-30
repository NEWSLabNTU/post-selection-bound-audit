"""Dense P12, common installation and fresh-control operations. No shell within Python."""
import hashlib, json, os, re, stat, sys
TABLE='083737f5c53df34dc06403efc97be9167caea2da98228ea11c593e26f9508162'
NEW='P12_DT_30A01'
ROOT='/home/thsxw/'+NEW+'/t5'
REL='cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n'
ENTRY=REL+'/launch_dense.py'
LAUNCH='99b50a4e8cac364bd5a5e9087069dfdf935e6f4c2d9ec290433f684ba9927ce7'
BASIS=REL.rsplit('/',1)[0]+'/joint_n/fit_r3/basis.json'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
UID=1000090
def sha(b):
    return hashlib.sha256(b).hexdigest()
class Hold(Exception):pass
def need(ok,key):
    if not ok:raise Hold(key)
def spec(table):
    need(type(table) is bytes and sha(table)==TABLE,'manifest')
    out={}
    for line in table.decode('ascii').splitlines():
        p,n,h=line.split('\t')
        need(re.fullmatch(r'[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+',p)
             and not set(p.split('/')) & {'.','..'} and p not in out and (p==BASIS or p.endswith('.py'))
             and n.isdecimal() and 0<int(n)<=1048576 and re.fullmatch('[a-f0-9]{64}',h),'member')
        out[p]=(int(n),h)
    need(len(out)==56 and sum(n for n,h in out.values())==422712 and out[ENTRY][1]==LAUNCH,'identity')
    return out
def host():
    import pwd,resource,socket
    need(os.getuid()==os.geteuid()==UID and pwd.getpwuid(UID).pw_name=='thsxw','user')
    need(socket.gethostname()=='newslab-server-241','host')
    need(sys.platform=='linux' and sys.implementation.name=='cpython' and sys.version_info[:2]>=(3,10)
         and sys.executable==PY and __debug__ and sys.flags.isolated and sys.flags.no_site
         and sys.dont_write_bytecode and resource.getrlimit(resource.RLIMIT_CORE)[0]==0,'python')
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='' and os.environ.get('NVIDIA_VISIBLE_DEVICES')=='void','gpu')
def identity(s):
    return s.st_dev,s.st_ino
def state(s):
    return identity(s)+(s.st_uid,s.st_mode,s.st_nlink,s.st_size,s.st_mtime_ns,s.st_ctime_ns)
def folder(s,uid,private):
    need(stat.S_ISDIR(s.st_mode) and s.st_uid==uid,'owner')
    need((stat.S_IMODE(s.st_mode)==0o700 if private else not s.st_mode&0o022 or s.st_mode&stat.S_ISVTX),'directory')
    return identity(s)
def regular(s,dev):
    need(stat.S_ISREG(s.st_mode) and stat.S_IMODE(s.st_mode)==0o600
         and s.st_uid==UID and s.st_nlink==1 and s.st_dev==dev,'file')
    return identity(s)
class Tree:
    def __init__(self,fs):
        self.fs=fs
        self.live=[]
        self.d={}
        self.keys={}
        self.entries={}
        self.flags=fs.O_DIRECTORY|fs.O_NOFOLLOW|fs.O_RDONLY
    def directory(self,leaf,parent):
        fd=self.fs.open(leaf,self.flags,dir_fd=parent)
        self.live.append(fd)
        return fd
    def __enter__(self):return self
    def __exit__(self,*exc):
        for fd in reversed(self.live):self.fs.close(fd)
    def parents(self):
        home=self.directory('/home',None)
        self.hkey=folder(self.fs.fstat(home),0,False)
        self.user=self.directory('thsxw',home)
        self.pkey=folder(self.fs.fstat(self.user),UID,False)
        self.dev=self.pkey[0]
    def dirs(self,items,create):
        names={'','t5'}
        for p in items:
            s='t5/'+p
            while '/' in s:
                s=s.rsplit('/',1)[0]
                names.add(s)
        ordered=sorted(names,key=lambda p:(p.count('/'),p))
        need(len(ordered)==65,'parents')
        if create:
            st=self.fs.fstatvfs(self.user)
            block=max(4096,st.f_frsize)
            target=sum((n+block-1)//block*block for n,h in items.values())+2*len(names)*block
            need(st.f_bavail*st.f_frsize>=target and st.f_favail>=len(names)+len(items),'space')
        for name in ordered:
            d,k=self.at(name)
            if create:self.fs.mkdir(k,0o700,dir_fd=d)
            fd=self.directory(k,d)
            stamp=folder(self.fs.fstat(fd),UID,True)
            need(stamp[0]==self.dev and stamp not in self.keys.values(),'device')
            self.d[name]=fd
            self.keys[name]=stamp
        return self.keys['']
    def at(self,name):
        if not name:return self.user,NEW
        p,_,k=name.rpartition('/')
        return self.d[p],k
    def create(self,name,data):
        f=self.fs
        d,k=self.at('t5/'+name)
        fd=f.open(k,f.O_WRONLY|f.O_CREAT|f.O_EXCL|f.O_NOFOLLOW,0o600,dir_fd=d)
        try:
            ident=regular(f.fstat(fd),self.dev)
            need(f.write(fd,data)==len(data),'short')
            f.fsync(fd)
            self.entries[name]=ident
        finally:f.close(fd)
    def verify(self,name,expected):
        f=self.fs
        d,k=self.at('t5/'+name)
        a=f.stat(k,dir_fd=d,follow_symlinks=False)
        ident=regular(a,self.dev)
        need(self.entries.get(name,ident)==ident and a.st_size==expected[0],'replaced')
        fd=f.open(k,f.O_RDONLY|f.O_NOFOLLOW|f.O_NONBLOCK,dir_fd=d)
        try:
            need(state(a)==state(f.fstat(fd)),'race')
            b=f.read(fd,expected[0]+1)
            need((len(b),sha(b))==expected and f.read(fd,1)==b'','readback')
            need(state(a)==state(f.fstat(fd))==state(f.stat(k,dir_fd=d,follow_symlinks=False)),'changed')
            return b
        finally:f.close(fd)
    def finish(self):
        for name,fd in self.d.items():
            d,k=self.at(name)
            st=self.fs.stat(k,dir_fd=d,follow_symlinks=False)
            need(folder(st,UID,True)==self.keys[name]==folder(self.fs.fstat(fd),UID,True),'swapped')
        a=self.directory('/home',None)
        b=self.directory('thsxw',a)
        need(folder(self.fs.fstat(a),0,False)==self.hkey and
             folder(self.fs.fstat(b),UID,False)==self.pkey,'parent')
