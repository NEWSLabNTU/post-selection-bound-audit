"""30I ordinary software installation only, no live activation."""
import base64
import hashlib
import json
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
    need(sha(loader)=='1b9091d5b566286c8095bddbb2f37497e5614b4d4fee53e0f17682b42294bc44')
    need(sha(index)=='e87c4dbb67ab91e2731505aa20572f73e149cdc13c2ff2837a2164e966d9b9e1')
    # Pin each approved installation line separately, including its LF.
    sw01_sha='86470b8bc607e1ba74c756ab6f56c550a17f45bb165cab5881ddb0d64d7ba82b'
    sw02_sha='780303bdf619cdd8c17d4d7a77f8e63acc613d1103a07357eba2c3638d1631da'
    need(sha(RECEIPT)==sw01_sha and sha(PEER_RECEIPT)==sw02_sha)
    peer=json.loads(PEER_RECEIPT)
    need(peer['kind']=='CL812_SOFTWARE_ONLY' and peer['host']==sha(index)
         and peer['host_receipt']==sw01_sha and peer['manifest']=='25d73dd3cb3e435a56e217916abfd01293cd949479bfa608d0cdf900ce8ebd03'
         and peer['addition']=={k:v[1] for k,v in EXTRA.items()})
    exec(compile(loader,'host_q2.py','exec',dont_inherit=True),vars(host))
    need(host.ROOT.as_posix()=='/home/thsxw/wf_cg_dev_29o_a02' and host.OWNER==1000090)
    host.read_image(index=index,expected=sha(index),installation=RECEIPT)
    need(host.ROOT.resolve(strict=True)==host.ROOT)
    installed=json.loads(RECEIPT)
    parent=tuple(installed['root'])
    need(peer['roots']==[str(host.ROOT/'software'),str(host.ROOT/'oversight')])
    target='limits06_30i'
    need(tuple(PINS)==tuple(BLOBS)==('parent30h_l.py','host30h_l.py','cl812_limits30h.py'))
    bodies={k:decode(v) for k,v in BLOBS.items()}
    need({k:(len(v),sha(v)) for k,v in bodies.items()}==PINS)
    base=os.open(host.ROOT,os.O_RDONLY|os.O_DIRECTORY|os.O_CLOEXEC|os.O_NOFOLLOW)
    try:
        need(host._directory(os.fstat(base))==parent==host._directory(host.ROOT.lstat()))
        with host._at(base,'software',False) as (_,code), host._at(base,'oversight',False) as (sup,old):
            need(code==tuple(installed['code']) and (*old,host.OWNER)==tuple(peer['identity']))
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
