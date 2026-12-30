import json, hashlib, sys, io, os, stat, builtins, subprocess
from pathlib import Path
from types import SimpleNamespace as NS
D=Path(__file__).resolve().parent
def check(label,a,b):
    print(label,'observed',a,'expected',b,flush=True)
    if type(a)!=type(b) or a!=b:
        raise AssertionError(label)
def pin(f,h):
    b=(D/f).read_bytes()
    check(f,hashlib.sha256(b).hexdigest(),h)
    return b
pc=pin('build.py','a8aebce82faf19188cf95ba8f2782cd91d71ba899cf0dc9a9484f4dd01ea51f3')
module=pin('protocol.py','afca12db098980dbd8029543b9a5aa2094145eb538e7308335ce3ec3042db060')
sample=pin('example.json','5ae88545016f23e9b06377574409d929dc8b96a8126f25415e16d35ff6200d93')
request=pin('example_only/request.sh','ef2637534efd1c66aa7d04bb39be3c708d248080a72b287ab9d0c80cae661f21')
table=pin('example_only/FILES.tsv','f229d37684232e3a686a1e0855fe04f42af803415b8358e866dcd1cf5d4c6541')
bash=subprocess.run(['C:/Program Files/Git/bin/bash.exe','--noprofile','--norc','-n','-s'],input=request,capture_output=True)
check('local syntax',(bash.returncode,bash.stdout,bash.stderr),(0,b'',b''))
g={'__name__':'local','__file__':str(D/'build.py')}
exec(compile(pc,'build.py','exec'),g)
a=json.loads(sample)
check('pack roundtrip',g['pack'](a)==(table,request,10489,2),True)
for name,value in [('source',['../input.py','a.py',a[0][2]]),('sha',[a[0][0],a[0][1],'0'*64]),('empty',[])]:
    try:g['pack']([value])
    except ValueError as exc:code=str(exc)
    else:code='missed'
    check(name,code,{'source':'local-component','sha':'content','empty':'triple'}[name])
for path,want in [('launch_ab_29j.sh','original'),('admission/AB_29J_STAGE.tsv','original'),('../a.py','component'),('a/./b.py','component'),
                  ('/a.py','component'),('a\\b.py','component'),('a.txt','extension'),('attempts/test.json','forbidden'),
                  ('t5/admin_test/x.py','forbidden'),('admin_test.py','forbidden'),('a//b.py','component'),('x.py','duplicate')]:
    row=[a[0][0],path,a[0][2]]
    try:g['pack']([row,row])
    except Exception as exc:code=str(exc)
    else:code='missed'
    check(path,code,want)
root='/home/thsxw/cl436_womd_reader/p12_29j'
uid=1000090
class FS:
    O_RDONLY=0;O_WRONLY=1;O_CREAT=64;O_EXCL=128;O_NOFOLLOW=131072;O_DIRECTORY=65536
    def __init__(self,case):
        self.case=case
        self.entries={}
        self.fds={}
        self.files={}
        self.i=0
        self.readback=0
        self.environ={'CUDA_VISIBLE_DEVICES':''}
        for p in ['/home','/home/thsxw','/home/thsxw/cl436_womd_reader',root,root+'/admission']:
            self.add(p,stat.S_IFDIR|0o700)
        old=self.entries[root]
        old.st_ino=36447371
        if case=='old':self.add(root+'/admission/check.py',stat.S_IFREG|0o600)
        if case=='rootino':old.st_ino-=1
        if case=='rootdev':old.st_dev+=1
        if case=='rootuid':old.st_uid+=1
        if case=='rootmode':old.st_mode |=0o020
        if case=='link':self.entries[root+'/admission'].st_mode=stat.S_IFLNK|0o777
        if case=='destlink':self.add(root+'/admission/check.py',stat.S_IFLNK|0o777)
    def add(self,p,mode):
        if p in self.entries:raise FileExistsError
        self.entries[p]=NS(st_mode=mode,st_ino=len(self.entries)+1,st_dev=2065,st_uid=uid,st_nlink=1)
    def open(self,k,flags,mode=None,dir_fd=None):
        p=self.fds[dir_fd]+'/'+k if dir_fd else k
        assert flags & self.O_NOFOLLOW
        if flags & self.O_WRONLY:
            assert flags == 1|64|128|131072
            self.add(p,stat.S_IFREG|mode)
            self.files[p]=io.BytesIO()
        elif p not in self.entries:raise FileNotFoundError
        if stat.S_ISLNK(self.entries[p].st_mode): raise NotADirectoryError
        self.i+=1
        self.fds[self.i]=p
        return self.i
    def close(self,fd): del self.fds[fd]
    def mkdir(self,k,mode,dir_fd):self.add(self.fds[dir_fd]+'/'+k,stat.S_IFDIR|mode)
    def fsync(self,fd):assert fd in self.fds
    def stat(self,k,dir_fd,follow_symlinks):
        assert follow_symlinks is False
        name=self.fds[dir_fd]+'/'+k
        if name not in self.entries:raise FileNotFoundError
        return self.entries[name]
    def fstat(self,fd):return self.entries[self.fds[fd]]
    def fstatvfs(self,fd):
        return NS(f_bavail=0 if self.case=='low' else 9999,f_frsize=4096,f_favail=1 if self.case=='inodes' else 9999)
    def fdopen(self,fd,mode):
        stream=self.files[self.fds[fd]]
        if mode=='wb':
            class W(io.BytesIO):
                def close(w):
                    if not w.closed:
                        stream.write(w.getvalue())
                        super().close()
            return W()
        self.readback+=1
        return io.BytesIO(stream.getvalue()+(b'?' if self.case=='corrupt' else b''))
    def getuid(self):return uid
    geteuid=getuid
    def uname(self):return NS(nodename='newslab-server-241' if self.case!='wronghost' else 'other')
    def umask(self,m):assert m==0o077

src=request.split(b"<<'PY_AB_DELTA'\n")[1].split(b'\nPY_AB_DELTA\n')[0].decode('ascii')
def go(case):
    fs=FS(case)
    s=NS(implementation=NS(name='cpython'),version_info=(3,10,22),flags=NS(isolated=True,no_site=True,dont_write_bytecode=True),
         executable='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
    mapping={'sys':s,'os':fs,'pwd':NS(getpwuid=lambda uid:NS(pw_name='thsxw'))}
    def imp(name,*a,**kw):return mapping[name] if name in mapping else builtins.__import__(name,*a,**kw)
    out=[]
    g={'__builtins__':dict(vars(builtins),__import__=imp,print=lambda line,**kw:out.append(json.loads(line)))}
    main,tail=src.rsplit('\nraise SystemExit(main())',1)
    assert not tail.strip()
    exec(compile(main,'<payload>','exec'),g)
    if case=='swap':g['ITEMS'][0]=(g['ITEMS'][0][0],g['ITEMS'][1][1])
    code=g['main']()
    assert len(out)==1
    return fs,out[0],code
fs,out,code=go('ok')
check('success',(code,out.get('state')),(0,'DELTA_READ_BACK'))
check('all additions',(len(fs.files),fs.readback,out['bytes'],out['dirs_added']),(2,2,10489,1))
check('readback', {k:v.getvalue() for k,v in fs.files.items()}=={root+'/delta_example/review.py':module,root+'/admission/check.py':pc}, True)
check('files', set(stat.S_IMODE(fs.entries[p].st_mode) for p in fs.files),{0o600})
check('dir',stat.S_IMODE(fs.entries[root+'/delta_example'].st_mode),0o700)
for case,want in [('wronghost','host'),('old','exists'),('link','NotADirectoryError'),('destlink','exists'),('rootino','identity'),('rootuid','owner'),('rootdev','volume'),('rootmode','private-dir'),('inodes','capacity'),('low','capacity'),('swap','bundle'),('corrupt','readback')]:
    fs,out,code=go(case)
    check(case,(code,out.get('state'),out.get('reason'),len(fs.files)),(1,'HOLD',want,2 if case=='corrupt' else 0))
print('PASS LOCAL ONLY. No station call or live material. In-memory Linux filesystem and identity substitutes.')
