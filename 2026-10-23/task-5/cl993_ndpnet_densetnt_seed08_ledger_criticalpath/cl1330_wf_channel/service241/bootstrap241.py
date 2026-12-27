"""Only the externally verified, fresh 241 transfer service may call station().
Stage this and dependencies24.py as service code. Do not add them to the
scientific environment or invoke them in build, compare, project or apply.
The original trusted bootstrap verifies the full WF code tree before imports.
"""
import hashlib
import os
from pathlib import Path
import resource
import socket
import sys

PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
EXE='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
DEP='c446ea37020f75a89d03f70f9f2a1233270fd18aaf3acba7730beaf170c12acf'


def need(ok):
    if not ok:
        raise ValueError('241 transfer dependency HOLD')


def station(custodian,spec):
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(sys.executable==PY and hashlib.sha256(Path(PY).resolve(strict=True).read_bytes()).hexdigest()==EXE)
    need(os.environ.get('TMUX') and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and 'SSLKEYLOGFILE' not in os.environ)
    need(not any(k.split('.')[0] in ('cryptography','_cffi_backend','channel30') for k in sys.modules))
    path=Path(__file__).resolve(strict=True).with_name('dependencies24.py')
    need(path.resolve(strict=True)==path and hashlib.sha256(path.read_bytes()).hexdigest()==DEP)
    from . import dependencies24 as dep
    need(Path(dep.__file__)==path)
    original=tuple(sys.path)
    dep.bind()
    need(tuple(sys.path)==original)
    from bind241_r4 import Station241
    obj=Station241(custodian,spec)
    for k,module in tuple(sys.modules.items()):
        if k=='cryptography' or k.startswith('cryptography.'):
            need((dep.SYS/'cryptography') in Path(module.__file__).resolve(strict=True).parents)
    for k in ('cryptography.hazmat.primitives.asymmetric.ed25519',
              'cryptography.hazmat.primitives.asymmetric.x25519',
              'cryptography.hazmat.primitives.ciphers.aead',
              'cryptography.hazmat.bindings._openssl','_cffi_backend'):
        p=Path(sys.modules[k].__file__)
        dep.pin(p,dep.PINS[p.relative_to(dep.SYS).as_posix()])
    need(tuple(sys.path)==original)
    return obj
