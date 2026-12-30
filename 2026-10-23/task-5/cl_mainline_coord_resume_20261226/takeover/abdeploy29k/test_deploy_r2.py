from pathlib import Path
import json,sys,os,stat,io,builtins,hashlib,subprocess
from types import SimpleNamespace as NS
D=Path(__file__).resolve().parent
def check(label,seen,expected):
    print(label,'observed',seen,'expected',expected,flush=True)
    if type(seen)!=type(expected) or seen!=expected:
        raise AssertionError(label)
def sha(b):return hashlib.sha256(b).hexdigest()

data=(D/'request.sh').read_bytes()
check('request',sha(data),'1f246cfee988e751c35014d33ad3793d0723395419ec040f125f814a8fc1403f')
tree=(D/'FILES.tsv').read_bytes()
check('tree',sha(tree),'dd2c4e0a56e37054656fe2dacbf5e1bb15a37f9c97101c9fbfe3a98b23e957aa')
pins=dict(s.split('\t') for s in tree.decode().splitlines())
bash=subprocess.run(['C:/Program Files/Git/bin/bash.exe','--noprofile','--norc','-n','-s'],input=data,capture_output=True)
check('syntax only', (bash.returncode,bash.stdout,bash.stderr), (0,b'',b''))
src=data.split(b"<<'PY_AB_29K'\n")[1].split(b'\nPY_AB_29K\n')[0].decode('ascii')
check('header',data.splitlines()[0],b'nvidia-smi --help >/dev/null 2>&1 || exit $?')

class FS:
    O_RDONLY=0;O_WRONLY=1;O_CREAT=64;O_EXCL=128;O_NOFOLLOW=131072;O_DIRECTORY=65536
    def __init__(self,case):
        self.case=case
        self.entries={}
        self.fds={}
        self.files={}
        self.i=0
        self.mem_reads=0
        self.nread=0
        self.path=NS(realpath=lambda p:p)
        self.environ={'CUDA_VISIBLE_DEVICES':''}
        for path in ['/home','/home/thsxw','/home/thsxw/cl436_womd_reader']:
            self.add(path,stat.S_IFDIR|0o755)
        if case=='reused': self.add('/home/thsxw/cl436_womd_reader/p12_29j',stat.S_IFDIR|0o700)
    def add(self,p,mode):
        if p in self.entries:raise FileExistsError
        self.entries[p]=NS(st_mode=mode,st_ino=len(self.entries)+1,st_dev=100,st_uid=110,st_nlink=1)
    def open(self,k,flags,mode=None,dir_fd=None):
        p=self.fds[dir_fd]+'/'+k if dir_fd else k
        if not (flags & self.O_NOFOLLOW):raise AssertionError('nofollow')
        if flags & self.O_WRONLY:
            if flags != 1|64|128|131072:raise AssertionError('flags')
            self.add(p,stat.S_IFREG|mode)
            self.files[p]=io.BytesIO()
        elif p not in self.entries: raise AssertionError('extra read '+p)
        self.i+=1
        self.fds[self.i]=p
        return self.i
    def close(self,fd): del self.fds[fd]
    def mkdir(self,k,mode,dir_fd):
        self.add(self.fds[dir_fd]+'/'+k,stat.S_IFDIR|mode)
    def fsync(self,fd):assert fd in self.fds
    def stat(self,k,dir_fd,follow_symlinks):
        assert follow_symlinks is False
        return self.entries[self.fds[dir_fd]+'/'+k]
    def fstat(self,fd):
        s=self.entries[self.fds[fd]]
        if self.case=='unsafe' and fd==3:s.st_mode |= 0o002
        if self.case=='uid' and fd==2:s.st_uid=111
        if self.case=='root_mode' and fd==4:s.st_mode |= 0o040
        if self.case=='mount' and fd==4:s.st_dev+=1
        return s
    def fstatvfs(self,fd):
        return NS(f_bavail=0 if self.case=='low' else 9999,f_frsize=4096,f_favail=10 if self.case=='inodes' else 9999)
    def fdopen(self,fd,mode):
        stream=self.files[self.fds[fd]]
        if mode=='wb':
            class W(io.BytesIO):
                def close(w):
                    if not w.closed:
                        stream.write(w.getvalue())
                        super().close()
            return W()
        self.nread+=1
        return io.BytesIO(stream.getvalue()+(b'?' if self.case=='corrupt' else b''))
    def system_read(self,p,m):
        if (p,m)!=('/proc/meminfo','rb'):raise AssertionError('unexpected read')
        self.mem_reads+=1
        return io.BytesIO(b'MemAvailable: 123456 kB\n')
    def getuid(self):return 110
    geteuid=getuid
    def uname(self):return NS(nodename='newslab-server-241' if self.case!='wronghost' else 'other')
    def sched_getaffinity(self,pid):return {0,2,4}
    def sysconf(self,n):return 8
    def umask(self,m):assert m==0o077

root='/home/thsxw/cl436_womd_reader/p12_29j/'
def fixture(key):
    fs=FS(key)
    s=NS(implementation=NS(name='cpython'),version_info=(3,10,21 if key=='python' else 22),flags=NS(isolated=True,no_site=True,dont_write_bytecode=True),
         executable='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
    mapping={'sys':s,'os':fs,'pwd':NS(getpwuid=lambda uid:NS(pw_name='thsxw'))}
    def imp(name,*a,**kw):return mapping[name] if name in mapping else builtins.__import__(name,*a,**kw)
    out=[]
    g={'__builtins__':dict(vars(builtins),__import__=imp,open=fs.system_read,print=lambda line,**kw:out.append(json.loads(line)))}
    main,tail=src.rsplit('\nraise SystemExit(main())',1)
    assert not tail.strip()
    exec(compile(main,'<payload>','exec'),g)
    if key=='swap':
        q=g['ITEMS'][-1]
        g['ITEMS'][-1]=(q[0],g['ITEMS'][-2][1])
    if key=='escape':
        q=g['ITEMS'][-1]
        g['ITEMS'][-1]=('../other',q[1])
    if key=='missing':g['ITEMS'].pop()
    code=g['main']()
    assert len(out)==1
    return fs,out[0],code

fs,record,code=fixture('ok')
check('positive',(record['state'],code),('SOFTWARE_READ_BACK',0))
check('nread and volume',(fs.nread,len(fs.files),record['bytes']), (53,53,394845))
check('tree contents',{k[len(root):]:sha(v.getvalue()) for k,v in fs.files.items()}==pins,True)
check('exact parents',all(k.startswith(root) for k in fs.files),True)
check('private files',set(stat.S_IMODE(fs.entries[p].st_mode) for p in fs.files),{0o600})
check('private dirs',set(stat.S_IMODE(e.st_mode) for p,e in fs.entries.items() if p.startswith(root.rstrip('/')) and stat.S_ISDIR(e.st_mode)),{0o700})
check('memory and cpu',(record['available_host_bytes'],record['cpus_in_affinity'],record['cpus_online'],fs.mem_reads),(123456*1024,3,8,1))
check('no grants or access',sorted(p[len(root):] for p in fs.files if not p.startswith(root+'t5/')),['admission/AB_29J_STAGE.tsv','launch_ab_29j.sh'])
print('synthetic only',record)
for key,want in [('wronghost','host'),('python','python'),('uid','attributes'),('unsafe','attributes'),('low','capacity'),
                 ('inodes','capacity'),('reused','FileExistsError'),('swap','bytes'),('escape','schema'),
                 ('missing','cardinality'),('root_mode','attributes'),('mount','volume'),('corrupt','readback')]:
    fs,out,code=fixture(key)
    check(key,(out.get('state'),out.get('reason'),code,len(fs.files)),('HOLD',want,1,53 if key=='corrupt' else 0))
print('PASS PC ONLY. No station call. No user inputs. Linux environment and file system substituted.')
