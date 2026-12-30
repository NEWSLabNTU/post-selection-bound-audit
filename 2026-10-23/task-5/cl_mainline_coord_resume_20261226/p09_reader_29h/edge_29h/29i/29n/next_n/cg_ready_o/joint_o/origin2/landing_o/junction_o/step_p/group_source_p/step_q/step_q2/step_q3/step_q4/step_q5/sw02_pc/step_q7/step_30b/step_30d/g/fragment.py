"""Software-only request body. Constants prepended by the PC packer."""
import base64
import hashlib
import json
import os
import sys
import types
import zlib

TARGET = 'P09F.zip'
ROOT = (2065,36447877)
CODE = (2065,36447878)
SUP = (2065,36447904)
BUNDLE = '2d423ef1e169a4bd4e752f2d4a0858700381f3ad7cccc8b7c12c015c26fc4674'
LOADER = '490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7'
HOST_INDEX = '47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542'
ORIGINAL = '077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38'
SW02 = '193075c968d7e5adfbdfbfadd7d0078296e4d743494d2f5a9c9d54a3d4033d88'


def require(ok):
    if not ok:
        raise RuntimeError('software only')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def unpack(text):
    return zlib.decompress(base64.b64decode(text,validate=True))


def install():
    raw = base64.b64decode(ZIP, validate=True)
    loader, index = unpack(HOST), unpack(INDEX)
    require(len(raw)==10715 and digest(raw)==BUNDLE)
    require(digest(loader)==LOADER and digest(index)==HOST_INDEX and digest(RECEIPT)==ORIGINAL)
    host = types.ModuleType('host_q2')
    exec(compile(loader,'host_q2.py','exec',dont_inherit=True),vars(host))
    require(host.ROOT.as_posix()=='/home/thsxw/wf_cg_dev_29o_a01' and host.OWNER==1000090)
    host.read_image(index=index,expected=HOST_INDEX,installation=RECEIPT)
    require(host.ROOT.resolve(strict=True)==host.ROOT)
    base = os.open(host.ROOT,os.O_RDONLY|os.O_DIRECTORY|os.O_CLOEXEC|os.O_NOFOLLOW)
    try:
        require(host._directory(os.fstat(base))==ROOT)
        with host._at(base,'software',False) as (code,cid), host._at(base,'oversight',False) as (sup,sid):
            require((cid,sid)==(CODE,SUP))
            require(set(os.listdir(sup))==set(EXTRA))
            for name,(size,pin) in EXTRA.items():
                require(digest(host._read(sup,name,size)[0])==pin)
            require(host._directory(host.ROOT.lstat())==ROOT)
            created = host._create(base,TARGET,raw)
            os.fsync(base)
            require(host._read(base,TARGET,len(raw))==(raw,created))
            require(host._directory(os.fstat(base))==ROOT==host._directory(host.ROOT.lstat()))
        result = host.wire(dict(kind='CL812_SWG_ONLY',uid=host.OWNER,root=ROOT,code=CODE,
                           oversight=SUP,prior=SW02,source=ORIGINAL,loader=LOADER,
                           path=str(host.ROOT/TARGET),identity=created[0],size=len(raw),sha256=BUNDLE))
    finally:
        os.close(base)
    return result


try:
    reply = install()
    require(sys.stdout.buffer.write(reply)==len(reply))
    sys.stdout.buffer.flush()
except BaseException:
    raise SystemExit(1) from None
