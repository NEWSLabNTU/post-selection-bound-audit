"""Build the passive, one-request software artifact. No transport or site execution."""
import base64
import hashlib
import json
from pathlib import Path
import sys
import types
import zlib

HERE=Path(__file__).resolve().parent
INPUTS='5370206c41ce8d266918bf5f9a04d0915fb98bb79aaf240ed3a93dece5f59e5f'
HOST='4d576c2e0750334b93ef085311dca61a1078a0a0eca4311c7d502d3a63e65125'
LIVE='590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d'


def check(key,actual,expected):
    print(key,'observed',actual,'expected',expected)
    if actual!=expected:
        raise SystemExit(1)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def body(path,pin):
    raw=Path(path).read_bytes()
    check(Path(path).name,sha(raw),pin)
    return raw


def encode(raw):
    return base64.b64encode(raw).decode('ascii')


def create(name,data):
    path=HERE/name
    with path.open('xb') as f:
        f.write(data)
    check(name+' readback',sha(path.read_bytes()),sha(data))
    print(name,'length',len(data))


def main():
    body(__file__,sys.argv[1])
    data=json.loads(body(HERE/'basis_q2.json',INPUTS))
    index={c:(p,h) for c,p,h in data['evidence']}
    boot=body(HERE/'host_q2.py',HOST)
    m=types.ModuleType('host_q2')
    exec(compile(boot,'host_q2.py','exec',dont_inherit=True),m.__dict__)
    objects={'host_q2.py':boot}
    origins=[]
    for c,name in data['modules']:
        path,pin=index[c]
        objects[name]=body(path,pin)
        origins.append([name,c,path,pin])
    objects['live_q2.py']=body(HERE/'live_q2_r2.py',LIVE)
    check('ordered software list',tuple(objects),m.SOFTWARE)
    check('count',len(objects),20)
    for key,raw in objects.items():
        compile(raw,key,'exec',dont_inherit=True)
    inv=m.manifest(objects)
    payload=encode(zlib.compress(m.wire(dict(manifest=encode(inv),
        files={key:encode(raw) for key,raw in objects.items()})),9))
    check('decoder',m._decode(payload,sha(inv))==(inv,objects),True)
    preamble="""#!/bin/bash
set -eu
nvidia-smi --query-gpu=index --format=csv,noheader,nounits >/dev/null
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -X utf8 - <<'CG_SOFTWARE_Q2'
"""
    # The external transport must pin this entire shell request before any dispatch.
    program="""import base64, hashlib, sys, types
BOOT = '%s'
CODE = '%s'
EXPECTED = '%s'
PAYLOAD = '%s'
try:
    raw=base64.b64decode(CODE,validate=True)
    if hashlib.sha256(raw).hexdigest()!=BOOT:
        raise RuntimeError('bootstrap')
    m=types.ModuleType('host_q2')
    exec(compile(raw,'host_q2.py','exec',dont_inherit=True),m.__dict__)
    receipt=m.install(PAYLOAD,expected=EXPECTED)
    sys.stdout.buffer.write(receipt)
    sys.stdout.buffer.flush()
except BaseException:
    raise SystemExit(1) from None
"""%(HOST,encode(boot),sha(inv),payload)
    compile(program,'<inactive-request>','exec',dont_inherit=True)
    request=(preamble+program+'CG_SOFTWARE_Q2\n').encode('ascii')
    create(m.INDEX,inv)
    create('install_only_q2.sh',request)
    print('payload',len(objects)+1,'logical bytes',len(inv)+sum(map(len,objects.values())))
    body(__file__,sys.argv[1])
    print('PASS packaged only, no site access')


if __name__=='__main__':
    main()
