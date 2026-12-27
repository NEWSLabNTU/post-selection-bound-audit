"""PC candidate. Send unchanged on stdin to /usr/bin/python3 -IBS - only after review."""
import hashlib, json, os, re, socket, stat, sys
from pathlib import Path

BASE = Path('/home/thsxw/MT_CL1330_ORDER_HIGH_07')
CODE = BASE.with_name(BASE.name + '_code')
ARM = BASE / 'formal'
UID = 1000090
PINS = {
    CODE/'FILES': 'f103d4e107232e9b6147450159c84213bf0ae628666fd1ab3a82085ae0d09aed',
    CODE/'grant.json': '73d7b93c43d9664bfe3ed748991ece5bb5a9a193f44f5992c08b3142dee18f1e',
    ARM/'START': '531d98bc5dfa96b4ad36256c8b4f495d570bcc1fa9dc090c7dad23cdf5d35de9',
    ARM/'produce.exit': '36a18634e27edff448b58ca2a6baf6dd866986eaf9cb8969d424f23dc0c7cd94',
    BASE/'HOLD': '8e79dbe96a43d052e59e2dd3a47ba2caf2a7be56b6850c7f5fcb2f7bb790c8f0',
}
LIMITS = {'worker.py':138, 'supervisor.py':182, 'highest_order.py':180,
          'construct.py':82, 'original.py':165, 'verify_order.py':198,
          'concurrent139.py':184, 'evidence.py':71, 'verify_ordercert.py':75}
KINDS = ('ValueError','TypeError','KeyError','AssertionError','AttributeError',
         'IndexError','RuntimeError','ImportError','ModuleNotFoundError','Bad',
         'Refused','PermissionError','FileNotFoundError','OSError','MemoryError',
         'OutOfMemoryError','CalledProcessError','TimeoutExpired','StopIteration',
         'NameError','UnboundLocalError','OverflowError','JSONDecodeError')
def require(v):
    if not v:
        raise ValueError

def stable(s):
    return (s.st_dev,s.st_ino,s.st_mode,s.st_uid,s.st_nlink,s.st_size,s.st_mtime_ns,s.st_ctime_ns)

def absent(p):
    try:
        p.lstat()
    except FileNotFoundError:
        return
    raise ValueError

def take(p, log=False):
    require(p.resolve(strict=True)==p)
    s=p.lstat()
    require(stat.S_ISREG(s.st_mode) and s.st_uid==UID and s.st_size>0)
    if log:
        require(p==ARM/'produce.log' and s.st_nlink==1 and stat.S_IMODE(s.st_mode)==0o600)
    else:
        require(stat.S_IMODE(s.st_mode) in (0o400,0o600) and s.st_size<=65536)
    fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
    try:
        require(stable(s)==stable(os.fstat(fd)))
        n=min(65536,s.st_size)
        data=os.pread(fd,n,s.st_size-n)
        require(len(data)==n and stable(s)==stable(os.fstat(fd))==stable(p.lstat()))
        return data if n==s.st_size else data.partition(b'\n')[2]
    finally:
        os.close(fd)

def scope():
    require(sys.argv==['-'] and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode)
    require(socket.gethostname()=='newslab-server139' and os.getuid()==os.geteuid()==UID)
    for p in (BASE,CODE,ARM):
        s=p.lstat()
        require(p.resolve(strict=True)==p and stat.S_ISDIR(s.st_mode) and
                s.st_uid==UID and stat.S_IMODE(s.st_mode)==0o700)
    for p in (BASE/'CLOSED',BASE/'DEFERRED',BASE/'certificate',ARM/'CLOSED',
              ARM/'HOST_CHECK_RECEIPT.json',ARM/'PRODUCED',ARM/'verify.exit'):
        absent(p)
    for p,h in PINS.items():
        require(hashlib.sha256(take(p)).hexdigest()==h)
    require(take(CODE/'EXIT')==take(BASE/'EXIT')==b'1\n')

def project(raw):
    unknown={'kind':'unknown','frames':[]}
    if not raw.endswith(b'\n'):
        return unknown
    lines=raw.split(b'\n')
    title=b'Traceback (most recent call last):'
    if title not in lines:
        return unknown
    tail=lines[len(lines)-lines[::-1].index(title):]
    frames=[]
    worker=False
    for line in tail:
        if not line or line.startswith(b'    '):
            continue
        m=re.fullmatch(rb'  File "([^"\n]+)", line ([1-9][0-9]{0,5}), in .+',line)
        if m:
            for name,limit in LIMITS.items():
                if m[1]==os.fsencode(CODE/name) and int(m[2])<=limit:
                    worker |= name=='worker.py'
                    frames.append((name,int(m[2])))
            continue
        if not worker:
            return unknown
        token=line.partition(b':')[0].rsplit(b'.',1)[-1]
        kind=next((k for k in KINDS if k.encode()==token),'unknown')
        return dict(kind=kind,frames=frames[-6:])
    return unknown

if __name__=='__main__':
    try:
        scope()
        result=project(take(ARM/'produce.log',True))
        print(json.dumps(result,separators=(',',':')))
    except BaseException:
        sys.exit(47)
