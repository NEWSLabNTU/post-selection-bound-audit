"""30I ordinary software installation only, no live activation."""
import base64
import hashlib
import os
import sys
import types
import zlib


def need(ok):
    if not ok:
        raise ValueError('software mismatch')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def decode(value):
    return zlib.decompress(base64.b64decode(value,validate=True))


def install():
    host=types.ModuleType('host_q2')
    loader,index=decode(HOST),decode(INDEX)
    need(sha(loader)=='490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7')
    need(sha(index)=='47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542')
    need(sha(RECEIPT)=='077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38')
    exec(compile(loader,'host_q2.py','exec',dont_inherit=True),vars(host))
    need(host.ROOT.as_posix()=='/home/thsxw/wf_cg_dev_29o_a01' and host.OWNER==1000090)
    host.read_image(index=index,expected=sha(index),installation=RECEIPT)
    need(host.ROOT.resolve(strict=True)==host.ROOT)
    parent=(2065,36447877)
    target='limits06_30i'
    need(tuple(PINS)==tuple(BLOBS)==('parent30h_l.py','host30h_l.py','cl812_limits30h.py'))
    bodies={k:decode(v) for k,v in BLOBS.items()}
    need({k:(len(v),sha(v)) for k,v in bodies.items()}==PINS)
    base=os.open(host.ROOT,os.O_RDONLY|os.O_DIRECTORY|os.O_CLOEXEC|os.O_NOFOLLOW)
    try:
        need(host._directory(os.fstat(base))==parent==host._directory(host.ROOT.lstat()))
        with host._at(base,'software',False) as (_,code), host._at(base,'oversight',False) as (sup,old):
            need(code==(2065,36447878) and old==(2065,36447904))
            need(set(os.listdir(sup))==set(EXTRA))
            for k,(size,pin) in EXTRA.items():
                need(sha(host._read(sup,k,size)[0])==pin)
            need(host._directory(host.ROOT.lstat())==parent)
            with host._at(base,target,True) as (out,ident):
                need(not os.listdir(out))
                made={k:host._create(out,k,v) for k,v in bodies.items()}
                os.fsync(out)
                need(set(os.listdir(out))==set(PINS))
                for k,v in bodies.items():
                    need(host._read(out,k,len(v))==(v,made[k]))
                need(len({ident,code,old,parent,*(v[0] for v in made.values())})==7)
            os.fsync(base)
        need(host._directory(os.fstat(base))==parent==host._directory(host.ROOT.lstat()))
        return host.wire(dict(kind='CL812_LIMITS_ONLY',root=parent,code=code,oversight=old,
                    path=str(host.ROOT/target),identity=ident,uid=host.OWNER,
                    loader=sha(loader),pins=PINS,files={k:v[0] for k,v in made.items()}))
    finally:
        os.close(base)


try:
    raw=install()
    need(sys.stdout.buffer.write(raw)==len(raw))
    sys.stdout.buffer.flush()
except BaseException:
    raise SystemExit(1) from None
