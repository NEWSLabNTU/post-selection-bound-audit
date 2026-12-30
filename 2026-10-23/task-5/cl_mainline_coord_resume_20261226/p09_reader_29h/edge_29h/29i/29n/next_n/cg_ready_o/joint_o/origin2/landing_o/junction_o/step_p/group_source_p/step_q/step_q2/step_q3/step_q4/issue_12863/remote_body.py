"""Build fragment. Supplied constants come only from the single authorized request."""
import base64
import hashlib
import json
import os
from pathlib import Path
import sys
import types
import zlib


def require(value):
    if not value:
        raise RuntimeError('software binding')


def load(name):
    module=types.ModuleType(name)
    exec(compile(bodies[name+'.py'],name+'.py','exec',dont_inherit=True),module.__dict__)
    return module


def perform():
    global bodies
    data=json.loads(zlib.decompress(base64.b64decode(PACK,validate=True)))
    bodies={name:base64.b64decode(blob,validate=True) for name,blob in data.items()}
    require({name:hashlib.sha256(buf).hexdigest() for name,buf in bodies.items()}==PINS)
    require(hashlib.sha256(RECEIPT).hexdigest()==EXPECTED)
    host=load('host_q2')
    routes=load('routes_q3')
    installer=load('install_independent_q4')
    idx=bodies['MANIFEST_Q2.json']
    root=host.ROOT
    code=root/host.CODE
    extra=root/'oversight'
    require(os.getuid()==os.geteuid()==host.OWNER and root.resolve(strict=True)==root)
    require(host._directory(root.lstat())==(2065,36447877))
    require(host._directory(code.lstat())==(2065,36447878))
    require(not os.path.lexists(extra))
    observed=(str(code.resolve(strict=True)),str(extra.resolve(strict=False)))
    require(observed==APPROVED)
    installed=installer.install(host,routes,index=idx,receipt=RECEIPT,approved=APPROVED,
                   actual=observed,parent_pin=(2065,36447877,host.OWNER),
                   software={name:bodies[name] for name in installer.PINS})
    require(str(extra.resolve(strict=True))==observed[1])
    return installed


if __name__=='__main__':
    try:
        result=perform()
        require(sys.stdout.buffer.write(result)==len(result))
        sys.stdout.buffer.flush()
    except BaseException:
        raise SystemExit(1) from None
