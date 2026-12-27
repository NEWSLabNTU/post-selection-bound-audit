"""Test only. Lets the unchanged Linux programs run on this PC inside one synthetic root.
Stands in for: account numbers, file modes, change times, directory sync, O_ flags, host name, one file link, nvidia-smi,
vmstat, id, free space and the runtime's python. It is NOT Linux: what these calls really do there stays unproved here."""
import os,sys,stat,json,types,subprocess,time,socket,shutil
R=os.environ['WALK_ROOT']
UID=1000090
PY=os.environ['WALK_PY']
SITE=os.path.dirname(os.path.abspath(__file__))
def host():
    for i in range(20):
        try:
            with open(os.path.join(R,'host.json'),encoding='utf-8') as f:return json.load(f)
        except (PermissionError,ValueError):real['sleep'](.05)
    raise RuntimeError('host.json')
class St:
    def __init__(self,r):
        self._r=r
        if stat.S_ISDIR(r.st_mode):m=stat.S_IFDIR|0o700
        else:m=stat.S_IFMT(r.st_mode)|(0o600 if r.st_mode&0o200 else 0o400)
        self.st_mode,self.st_uid,self.st_gid=m,UID,UID
        # Linux change time: at least the last write and the creation.
        self.st_ctime_ns=max(r.st_mtime_ns,r.st_birthtime_ns)
    def __getattr__(self,n):return getattr(self._r,n)
real=dict(stat=os.stat,lstat=os.lstat,fstat=os.fstat,open=os.open,fsync=os.fsync,sleep=time.sleep,Popen=subprocess.Popen,realpath=os.path.realpath)
def root_owned(p):return str(p).replace('\\','/').startswith(R.replace('\\','/')+'/usr/')
def wrap(p,s):
    s=St(s)
    if root_owned(p):s.st_uid=0
    return s
PROCDIR=os.path.normcase(os.path.normpath(os.path.join(R,'proc')))
def alive(pid):
    import ctypes
    k=ctypes.WinDLL('kernel32');h=k.OpenProcess(0x1000,False,pid)
    if not h:return False
    code=ctypes.c_ulong();k.GetExitCodeProcess(h,ctypes.byref(code));k.CloseHandle(h);return code.value==259
def _stat(p,*a,**k):
    try:return wrap(p,real['stat'](p,*a,**k))
    except FileNotFoundError:
        # A process folder of /proc, for the one question whether that process still exists.
        d,n=os.path.split(os.path.normcase(os.path.normpath(str(p))))
        if d==PROCDIR and n.isdigit() and alive(int(n)):return wrap(d,real['stat'](d))
        raise
os.stat=_stat
os.lstat=lambda p,*a,**k:wrap(p,real['lstat'](p,*a,**k))
names={}
def _fstat(fd):
    s=St(real['fstat'](fd))
    if names.get(fd):s.st_uid=0
    return s
os.fstat=_fstat
class Entry:
    def __init__(self,d,n):self.name=n;self.path=os.path.join(str(d),n)
    def stat(self,follow_symlinks=True):return os.stat(self.path,follow_symlinks=follow_symlinks)
    def is_dir(self,follow_symlinks=True):return stat.S_ISDIR(self.stat(follow_symlinks=follow_symlinks).st_mode)
    def is_file(self,follow_symlinks=True):return stat.S_ISREG(self.stat(follow_symlinks=follow_symlinks).st_mode)
    def is_symlink(self):return stat.S_ISLNK(os.lstat(self.path).st_mode)
    def is_junction(self):return False
class Scan(list):
    """os.scandir gives an iterator that can also be used with 'with'."""
    def __enter__(self):return self
    def __exit__(self,*a):pass
    def close(self):pass
os.scandir=lambda d='.':Scan(Entry(d,n) for n in os.listdir(d))
for n in ('O_NOFOLLOW','O_NONBLOCK','O_DIRECTORY'):setattr(os,n,0)
def _open(p,flags,*a,**k):
    if os.path.isdir(p):fd=real['open'](os.devnull,os.O_RDONLY)
    else:fd=real['open'](p,flags|os.O_BINARY,*a,**k)
    names[fd]=root_owned(p)
    return fd
os.open=_open
def _fsync(fd):
    try:real['fsync'](fd)
    except OSError:pass
os.fsync=_fsync
os.fchmod=lambda fd,mode:None
_readlink=os.readlink
def _link(p,*a,**k):
    # /proc/N/cwd is a link on the host; here a small file holds its target.
    d,n=os.path.split(os.path.normpath(str(p)))
    if n=='cwd' and os.path.normcase(os.path.dirname(d))==PROCDIR and os.path.isfile(p):
        with open(p,encoding='utf-8') as f:return f.read()
    return _readlink(p,*a,**k)
os.readlink=_link
os.getuid=os.geteuid=os.getgid=lambda:UID
os.statvfs=lambda p:types.SimpleNamespace(f_bavail=host().get('blocks',100)*2**18,f_frsize=4096,f_favail=host().get('inodes',10**6))
os.sched_getaffinity=lambda p:set(range(32))
os.getloadavg=lambda:(0.5,0.5,0.5)
def _realpath(p,**k):
    z=real['realpath'](p,**k)
    # python -> python3.10 is a link on the host; plain users cannot make file links on this PC.
    return z+'3.10' if z.replace('\\','/').endswith('/runtime/bin/python') else z
os.path.realpath=_realpath
shutil.disk_usage=lambda p:types.SimpleNamespace(total=2*10**12,used=10**12,free=10**12)
socket.gethostname=lambda:'newslab-server139'
sys.modules['resource']=types.SimpleNamespace(getrlimit=lambda x:(1024,4096),RLIMIT_NOFILE=7)
time.sleep=lambda s:real['sleep'](min(s,s/240))
# host.json may move the clock of programs that start later ('ahead', in ns); used for the end of the permitted window only.
_ahead=host().get('ahead',0) if os.path.exists(os.path.join(R,'host.json')) else 0
if _ahead:
    _now=time.time_ns;time.time_ns=lambda:_now()+_ahead
for stream in (sys.stdout,sys.stderr):
    if hasattr(stream,'reconfigure'):stream.reconfigure(newline='\n')
def check_output(args,**k):
    name=args[0].rsplit('/',1)[-1];h=host()
    for s in ('07','08') if h.get('dynamic') else ():
        # Each certificate that computes takes what 08 C was measured to take.
        d=os.path.join(R,'h','MT_CL1330_ORDER_CERT_'+s,'certificate')
        if os.path.exists(os.path.join(d,'HOST_CHECK_RECEIPT.json')) and not os.path.exists(os.path.join(d,'produce.exit')):h['free']-=6444
    if name=='nvidia-smi':
        q=next(a for a in args if a.startswith('--query'))
        fields=dict(index='0',uuid=h['uuid'],driver_version=h['driver'])
        fields.update({'memory.free':str(h['free']),'utilization.gpu':str(h['util'])})
        if q.startswith('--query-compute-apps'):
            rows=[dict(pid=str(p),gpu_uuid=h['uuid'],used_gpu_memory='6444') for p in (h['apps']+([os.getpid()] if 'gpu_uuid' in q else []))]
            out='\n'.join(', '.join(r[f] for f in q.split('=',1)[1].split(',')) for r in rows)
        else:out=', '.join(fields[f] for f in q.split('=',1)[1].split(','))
        out+='\n'
    elif name=='id':out='thsxw\n'
    elif name=='vmstat':
        out='procs memory swap io system cpu\n r b swpd free buff cache si so bi bo in cs us sy id wa st\n'+' 1 0 0 1 1 1 0 0 5 5 1 1 5 1 94 0 0\n'*4
    else:raise RuntimeError('unexpected program '+str(args[0]))
    return out if k.get('text') else out.encode()
subprocess.check_output=check_output
RUNTIME=os.path.normcase(os.path.normpath(os.path.join(R,'vt','thsxw_mtr_womd07_139_20261210','runtime','bin','python')))
class Popen(real['Popen']):
    def __init__(self,args,env=None,**k):
        if os.path.normcase(os.path.normpath(str(args[0])))!=RUNTIME:raise RuntimeError('unexpected child '+str(args[0]))
        drive=R[:2]
        inherited=env.get('PYTHONPATH','').replace(':'+drive,os.pathsep+drive)
        env=dict(env,SYSTEMROOT=os.environ['SYSTEMROOT'],WALK_ROOT=R,WALK_PY=PY,PYTHONNODEBUGRANGES='1',
                 PYTHONPATH=os.pathsep.join(x for x in (SITE,inherited) if x))
        super().__init__([PY,*args[1:]],env=env,**k)
subprocess.Popen=Popen
