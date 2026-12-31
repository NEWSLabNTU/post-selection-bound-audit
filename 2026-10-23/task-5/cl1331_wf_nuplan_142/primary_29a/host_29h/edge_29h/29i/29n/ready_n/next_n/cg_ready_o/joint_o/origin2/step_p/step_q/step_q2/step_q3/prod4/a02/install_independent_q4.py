"""Software-owner library only. No CLI, permission changes, inference or execution."""
from hashlib import sha256
from pathlib import Path
import os
import stat

HOST='e87c4dbb67ab91e2731505aa20572f73e149cdc13c2ff2837a2164e966d9b9e1'
INDEX='25d73dd3cb3e435a56e217916abfd01293cd949479bfa608d0cdf900ce8ebd03'
ROOT='/home/thsxw/wf_cg_dev_29o_a02/software'
PINS={
    'MODULES_Q2.sha256': '25d73dd3cb3e435a56e217916abfd01293cd949479bfa608d0cdf900ce8ebd03',
    'local29p.py': 'c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6',
    'bounded_q.py': '12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3',
    'linux_q.py': '462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa',
    'live_q2.py': 'b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632',
}


def need(condition):
    if not condition:
        raise ValueError('independent software')


def check_set(software):
    need(type(software) is dict and set(software)==set(PINS))
    for name,h in PINS.items():
        need(type(software[name]) is bytes and sha256(software[name]).hexdigest()==h)
    return software['MODULES_Q2.sha256'],{n:software[n] for n in PINS if n.endswith('.py')}


def _identity(st):
    need(stat.S_ISDIR(st.st_mode) and st.st_ino>0)
    return st.st_dev,st.st_ino,st.st_uid


def _tree(routes,approved,actual):
    a,b=routes.roots(approved,actual)
    need(str(a)==ROOT and routes.HOST_INDEX==HOST and routes.SUP_INDEX==INDEX
         and tuple(PINS)[1:]==routes.EXTRA)
    return Path(b)


def _report(host,paths,identity,receipt,shared):
    need(len(shared)==16)
    return host.wire(dict(kind='CL812_SOFTWARE_ONLY',host=HOST,host_receipt=sha256(receipt).hexdigest(),
                     roots=list(paths),identity=list(identity),manifest=INDEX,
                     addition=PINS,shared=list(shared),alias='cl812_live_q2'))


def _join(host,routes,index,files,receipt,approved,actual,directory,ident):
    need(_identity(directory.lstat())==ident)
    extra=routes.read_addition(approved=approved,actual=actual)
    common=routes.concordance(index,files,*extra)
    need(_identity(directory.lstat())==ident)
    return _report(host,approved,ident,receipt,common)


def install(host,routes,*,index,receipt,approved,actual,parent_pin,software):
    """Once, by the verified installer with access to both *software* roots only."""
    dst=_tree(routes,approved,actual)
    files=host.read_image(index=index,expected=HOST,installation=receipt)
    staged=dict(software)
    routes.concordance(index,files,*check_set(staged))
    need(dst.parent.resolve(strict=True)==dst.parent)
    flags=os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC
    base=os.open(dst.parent,flags)
    try:
        need(_identity(os.fstat(base))==parent_pin==_identity(dst.parent.lstat()))
        os.mkdir(dst.name,mode=0o700,dir_fd=base)
        os.fsync(base)
        fd=os.open(dst.name,flags,dir_fd=base)
        try:
            ident=_identity(os.fstat(fd))
            need(ident==_identity(dst.lstat()) and ident[2]==os.geteuid()
                 and stat.S_IMODE(os.fstat(fd).st_mode)==0o700)
            for name,raw in staged.items():
                mode=os.O_EXCL|os.O_CREAT|os.O_WRONLY|os.O_CLOEXEC|os.O_NOFOLLOW
                with os.fdopen(os.open(name,mode,0o600,dir_fd=fd),'wb') as stream:
                    need(stream.write(raw)==len(raw))
                    stream.flush()
                    os.fsync(stream.fileno())
                need(routes._read(fd,name)==raw)
            os.fsync(fd)
            need(_identity(os.fstat(base))==parent_pin==_identity(dst.parent.lstat()))
            return _join(host,routes,index,files,receipt,approved,actual,dst,ident)
        finally:
            os.close(fd)
    finally:
        os.close(base)


def verify(host,routes,*,index,receipt,approved,actual,installed):
    """Separate independent readback. No creation, retry, repair or authority."""
    dst=_tree(routes,approved,actual)
    files=host.read_image(index=index,expected=HOST,installation=receipt)
    got=_join(host,routes,index,files,receipt,approved,actual,dst,_identity(dst.lstat()))
    need(type(installed) is bytes and installed==got)
    return got
