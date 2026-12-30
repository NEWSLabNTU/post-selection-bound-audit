"""Virtual POSIX handles. No real path operation in the fixture."""
from types import SimpleNamespace as NS
import stat
def ck(label,a,b):
    print(label,'observed=',a,'expected=',b,flush=True)
    if type(a)!=type(b) or a!=b:raise AssertionError(label)
def rejected(label,action,want):
    result='accepted'
    try:action()
    except (OSError,ValueError) as e:result=type(e).__name__ if isinstance(e,OSError) else str(e)
    except Exception as e:
        if type(e).__name__!='Hold':raise
        result=str(e)
    ck(label,result,want)
class FS:
    O_RDONLY,O_WRONLY,O_CREAT,O_EXCL,O_NOFOLLOW,O_DIRECTORY,O_NONBLOCK=0,1,64,128,131072,65536,2048
    home='/home/thsxw'
    def __init__(self,bad=''):
        self.nodes={}
        self.handles={}
        self.contents={}
        self.reads=[]
        self.writes=[]
        self.fsyncs=[]
        self.bad=bad
        self.c=3
        self.uid=1000090
        self.usage=NS(f_frsize=4096,f_favail=2000,f_bavail=50000)
        self.add('/home',stat.S_IFDIR|0o755,0)
        self.add(self.home,stat.S_IFDIR|0o755)
    def add(self,p,mode,uid=None):
        if p in self.nodes:raise FileExistsError
        self.nodes[p]=NS(st_ino=len(self.nodes)+10,st_mode=mode,st_size=0,st_dev=9,
           st_uid=self.uid if uid is None else uid,st_nlink=1,st_mtime_ns=5,st_ctime_ns=3)
    def path(self,n,d):
        if d is None:
            assert n=='/home'
            return n
        assert n not in ('','.','..') and '/' not in n
        return self.handles[d][0]+'/'+n
    def stat(self,n,*,dir_fd,follow_symlinks):
        assert follow_symlinks is False
        p=self.path(n,dir_fd)
        if p not in self.nodes:raise FileNotFoundError
        return self.nodes[p]
    def fstat(self,fd):return self.nodes[self.handles[fd][0]]
    def fstatvfs(self,fd):
        assert stat.S_ISDIR(self.fstat(fd).st_mode)
        return self.usage
    def mkdir(self,n,m,*,dir_fd):
        k=self.path(n,dir_fd)
        assert m==0o700
        self.add(k,stat.S_IFDIR|m)
        if self.bad=='dev':self.nodes[k].st_dev=99
    def open(self,n,flags,mode=0,*,dir_fd):
        p=self.path(n,dir_fd)
        assert flags&self.O_NOFOLLOW
        if flags&self.O_CREAT:
            assert flags==self.O_CREAT|self.O_EXCL|self.O_WRONLY|self.O_NOFOLLOW and mode==0o600
            self.add(p,stat.S_IFREG|mode)
            self.contents[p]=b''
            if self.bad=='link':self.nodes[p].st_nlink=2
        elif p not in self.nodes:raise FileNotFoundError
        elif stat.S_ISLNK(self.nodes[p].st_mode):raise OSError
        elif flags&self.O_DIRECTORY:assert stat.S_ISDIR(self.nodes[p].st_mode)
        else:assert flags==self.O_NOFOLLOW|self.O_NONBLOCK and stat.S_ISREG(self.nodes[p].st_mode)
        self.c+=1
        self.handles[self.c]=[p,0,flags]
        return self.c
    def read(self,fd,n):
        p,pos,flags=self.handles[fd]
        assert not flags&self.O_WRONLY
        b=self.contents[p][pos:pos+n]
        if b:
            self.reads.append(p)
            if self.bad=='read' or (self.bad=='control' and p.endswith('/CONTROL.json')):
                b=bytes([b[0]^1])+b[1:]
        self.handles[fd][1]+=len(b)
        return b
    def write(self,fd,b):
        p,pos,flags=self.handles[fd]
        assert flags&self.O_WRONLY and pos==0 and not self.contents[p]
        if self.bad=='short':b=b[:-1]
        self.writes.append(p)
        self.contents[p]=b
        self.handles[fd][1]=self.nodes[p].st_size=len(b)
        return len(b)
    def close(self,fd):del self.handles[fd]
    def fsync(self,fd):self.fsyncs.append(self.handles[fd][0])
