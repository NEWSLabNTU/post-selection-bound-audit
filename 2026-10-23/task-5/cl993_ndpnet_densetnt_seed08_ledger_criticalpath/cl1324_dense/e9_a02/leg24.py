"""Dedicated binary SSH leg, independent from the tmux process.
Only opaque C19 ciphertext touches the two private FIFO endpoints. No TCP endpoint."""
import os,json,sys,select,stat,time,hashlib,socket,pwd
from pathlib import Path
ROOT={'118':Path('/mnt/renegade/thsxw/DenseTNT_CL1324_E9_a02'),
      '241':Path('/home/thsxw/womd_recv_v1/DenseTNT_CL1324_E9_a02')}
HOST={'118':'newslab-118-server','241':'newslab-server-241'}
def need(x):
    if not x:raise RuntimeError('hold')
def wire(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def ident(x):return sha(wire(x))
def here(host):
    need(socket.gethostname()==HOST[host] and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
    need(os.getuid()==os.geteuid()==1000090 and __debug__ and sys.flags.isolated and sys.dont_write_bytecode)
    p=ROOT[host]
    need(p.resolve(strict=True)==p and p.stat().st_uid==os.getuid() and stat.S_IMODE(p.stat().st_mode)==0o700)
    return p
def checked(p,f,mode):
    a=os.fstat(f)
    need(os.path.samestat(a,p.lstat()) and a.st_uid==os.getuid() and a.st_nlink==1)
    need(stat.S_IMODE(a.st_mode)==0o600 and mode(a.st_mode))
    return [a.st_dev,a.st_ino]
def read(p):
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        checked(p,f.fileno(),stat.S_ISREG)
        b=f.read()
    x=json.loads(b);need(wire(x)==b)
    return x
def mark(p,x):
    # The completion directory is the visibility barrier, including for non-atomic files.
    b=wire(x)
    with os.fdopen(os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600),'wb') as f:
        need(f.write(b)==len(b));f.flush();os.fsync(f.fileno())
    need(read(p)==x)
    os.mkdir(str(p)+'.done',0o700)
    d=os.open(p.parent,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(d)
    finally:os.close(d)
def wait(p,by):
    end=time.monotonic()+by-time.time()
    while time.time()<by and time.monotonic()<end:
        if any(os.path.lexists(p.parent/n) for n in ('fault','leg-fault')):raise RuntimeError('hold')
        if os.path.lexists(str(p)+'.done'):
            need(stat.S_ISDIR(os.lstat(str(p)+'.done').st_mode))
            return read(p)
        time.sleep(.2)
    raise TimeoutError
def link(root,tag,by,worker):
    a,b=root/'incoming',root/'outgoing'
    if not worker:a,b=b,a
    n='worker' if worker else 'leg'
    peer='leg' if worker else 'worker'
    r=os.open(a,os.O_RDONLY|os.O_NONBLOCK|os.O_NOFOLLOW)
    token=checked(a,r,stat.S_ISFIFO)
    mark(root/(n+'-rx'),[tag,token])
    expected=wait(root/(peer+'-rx'),by)
    w=os.open(b,os.O_WRONLY|os.O_NONBLOCK|os.O_NOFOLLOW)
    need(expected==[tag,checked(b,w,stat.S_ISFIFO)] and min(r,w)>2)
    mark(root/(n+'-tx'),tag)
    need(wait(root/(peer+'-tx'),by)==tag)
    return r,w
def transfer(root,tag,by):
    r,w=link(root,tag,by,False)
    # Independent EOF in each direction. Never retain a writer on the other side.
    routes={0:w,r:1}
    for f in (0,1):os.set_blocking(f,False)
    end=time.monotonic()+by-time.time()
    count={0:0,r:0}
    while routes:
        remaining=min(end-time.monotonic(),by-time.time());need(remaining>0)
        ready=select.select(list(routes),[],[],remaining)[0];need(ready)
        for src in ready:
            dst=routes[src]
            b=os.read(src,4096)
            if not b:
                os.close(dst);os.close(src);del routes[src]
                continue
            count[src]+=len(b);need(count[src]<=36000000)
            while b:
                delay=min(end-time.monotonic(),by-time.time());need(delay>0)
                need(select.select([],[dst],[],delay)[1])
                n=os.write(dst,b);need(n>0);b=b[n:]
    need(min(count.values())>0 and wait(root/'handoff',by)['event']==tag)
    mark(root/'leg-closed',dict(event=tag,eof=True,rx=count[0],tx=count[r]))
def main(host,tag):
    root=here(host)
    permit=read(root/'session')
    need(ident(permit)==tag and permit['host']==host)
    by=permit['handoff_by']
    need(time.time()<by and wait(root/'armed',by)==tag)
    mark(root/'leg-start',dict(pid=os.getpid(),event=tag))
    transfer(root,tag,by)
if __name__=='__main__':
    try:main(*sys.argv[1:])
    except BaseException as ex:
        try:mark(here(sys.argv[1])/'leg-fault',dict(error=type(ex).__name__,at=time.time_ns()))
        finally:os._exit(1)
    os._exit(0)
