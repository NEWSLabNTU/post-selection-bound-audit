nvidia-smi --help >/dev/null 2>&1 || exit 71
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES=''
exec /usr/bin/python3 -I -B -S - <<'PARENT29'
# Sole operand: the existing four-field administrative parent receipt.
# No event, registration, summary, worker commit, historic log or account payload.
import hashlib,os,resource,signal,socket,stat,sys
from contextlib import ExitStack

EXPECT='298681a9a5c04f203f12e91a925b90f464cb10a6ed4a2153625fd80dc59c2124'
UID=1000090
HOME='/home/thsxw'
COMP=('WF_CPU_CL1328','state')
NAME='CPU.parent27'
MAIN='WF-MAIN-CL1313-a01'
SIZE=244
OK=b'{"downstream_release":false,"mode":"IDENTITY","rows":[{"parent":"CODE_REFERENCE_MATCH"}]}\n'
ABSENT=b'{"downstream_release":false,"mode":"IDENTITY","rows":[{"parent":"NOT_FOUND"}]}\n'

def need(v):
    if not v:raise ValueError()

def same(raw,reference):
    need(type(raw) is bytes and len(raw)==SIZE)
    return hashlib.sha256(b'WF29B-code-reference\x00'+hashlib.sha256(raw).digest()).hexdigest()==reference

def ident(s):
    return (s.st_dev,s.st_ino,s.st_mode,s.st_uid,s.st_nlink,s.st_size,s.st_mtime_ns,s.st_ctime_ns)

def owner(s,folder):
    need(s.st_uid==UID and stat.S_IMODE(s.st_mode)==(0o700 if folder else 0o600))
    if folder:
        need(stat.S_ISDIR(s.st_mode))
    else:
        need(stat.S_ISREG(s.st_mode) and s.st_nlink==1 and s.st_size==SIZE)

def guards(home,state):
    # Only nonexistence of the three original administrative stop markers.
    for root,name in ((state,'CPU.HOLD'),(home,MAIN+'/HOLD.json'),(home,MAIN+'.server23/HOLD.json')):
        if root==home:
            parent,base=name.split('/')
            d=os.open(parent,os.O_RDONLY|os.O_CLOEXEC|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=home)
            try:
                need(os.fstat(d).st_uid==UID)
                try:os.stat(base,dir_fd=d,follow_symlinks=False)
                except FileNotFoundError:continue
            finally:
                os.close(d)
        else:
            try:os.stat(name,dir_fd=state,follow_symlinks=False)
            except FileNotFoundError:continue
        raise ValueError()

def verify_context():
    need(os.getuid()==os.geteuid()==UID and socket.gethostname()=='newslab-server-241')
    need(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and not sys.flags.optimize)
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='' and sys.argv==['-'])
    need(os.path.realpath(HOME)==HOME)

def inspect():
    verify_context()
    with ExitStack() as s:
        chain=[]
        def directory(parent,name):
            st=os.stat(name,dir_fd=parent,follow_symlinks=False)
            owner(st,True)
            d=os.open(name,os.O_RDONLY|os.O_CLOEXEC|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=parent)
            s.callback(os.close,d)
            need(ident(os.fstat(d))[:4]==ident(st)[:4])
            chain.append((parent,name,d,ident(st)[:4]))
            return d
        home=directory(None,HOME)
        state=directory(directory(home,COMP[0]),COMP[1])
        guards(home,state)
        try:
            before=os.stat(NAME,dir_fd=state,follow_symlinks=False)
        except FileNotFoundError:
            result=ABSENT
        else:
            owner(before,False)
            fd=os.open(NAME,os.O_RDONLY|os.O_CLOEXEC|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=state)
            s.callback(os.close,fd)
            need(ident(before)==ident(os.fstat(fd)))
            raw=os.read(fd,SIZE+1)
            need(ident(before)==ident(os.fstat(fd))==ident(os.stat(NAME,dir_fd=state,follow_symlinks=False)))
            need(same(raw,EXPECT))
            result=OK
        for parent,name,d,record in chain:
            need(ident(os.stat(name,dir_fd=parent,follow_symlinks=False))[:4]==record==ident(os.fstat(d))[:4])
        if result==OK:
            need(ident(os.stat(NAME,dir_fd=state,follow_symlinks=False))==ident(before)==ident(os.fstat(fd)))
        return result

if __name__=='__main__':
    try:
        resource.setrlimit(resource.RLIMIT_CORE,(0,0))
        resource.setrlimit(resource.RLIMIT_AS,(536870912,536870912))
        resource.setrlimit(resource.RLIMIT_CPU,(10,10))
        signal.alarm(20)
        status=inspect()
        need(status in (OK,ABSENT))
        need(sys.stdout.buffer.write(status)==len(status))
        sys.stdout.buffer.flush()
    except BaseException:
        sys.exit(47)
PARENT29
