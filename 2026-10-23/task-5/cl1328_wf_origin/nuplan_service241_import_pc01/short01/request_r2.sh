set -euo pipefail
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES=""
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB - <<'WF241_IMPORT_ONLY'
"""241 software-only candidate. Original supervised fresh interpreter -I -B.
No application inputs, endpoint initialization, credential creation or exchange.
External parent authenticates this complete source and retains real exit.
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


"""Narrow process-local imports for two CPython 3.10-only original environments."""
import sys,sysconfig,hashlib,importlib.util
from pathlib import Path
SYS=Path('/usr/lib/python3/dist-packages')
PINS={'cryptography/__init__.py':'a99f7ff7ac49f1abbe00a91d9362aaeb444a37bcc66a29bff1863fac0cb7fd06',
      'cryptography/hazmat/bindings/_openssl.abi3.so':'16796d8efa823abedf5cbb00d251605941534ec45516a3c5057394e64747e576',
      'cryptography/hazmat/primitives/asymmetric/ed25519.py':'438d9fd42a6796df544d27e1dbd4fcc5c74482235a896af65a2737b0bfde2679',
      'cryptography/hazmat/primitives/asymmetric/x25519.py':'fa76da1a5813d6cb9f3bd21cfaeaf0283aa5f036b453718bea164920ca878157',
      'cryptography/hazmat/primitives/ciphers/aead.py':'78acd51f699ffb968549a04e1bd26724001ded70677fdc38047d94bb6653d35c',
      '_cffi_backend.cpython-310-x86_64-linux-gnu.so':'1e3dcc3e5f0e3f2d9a897c1dff1ddfbac26d50e7fdd7f88b16bdf57a0101a214'}
def pin(p,h):
    if p.resolve(strict=True)!=p or hashlib.sha256(p.read_bytes()).hexdigest()!=h:raise ValueError('dependency')
def bind():
    if sysconfig.get_config_var('SOABI')!='cpython-310-x86_64-linux-gnu':raise ValueError('ABI')
    for n,h in PINS.items():pin(SYS/n,h)
    import numpy
    p=Path(numpy.__file__).resolve()
    pin(p,'6ae17b070c0f70a8e3cad89a510a256942e5a1f37ea5feb120cec167ed2a6236')
    pin(p.parent/'_core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so','c634eaf05367af02b815cf3d2020fbeee9b47426af1fe26cf3189e4798932dc5')
    for name,f in (('_cffi_backend','_cffi_backend.cpython-310-x86_64-linux-gnu.so'),
                   ('cryptography','cryptography/__init__.py')):
        spec=importlib.util.spec_from_file_location(name,SYS/f)
        if name not in sys.modules:
            mod=importlib.util.module_from_spec(spec);sys.modules[name]=mod
            spec.loader.exec_module(mod)
        pin(Path(sys.modules[name].__file__),PINS[f])
    from cryptography.hazmat.backends.openssl.backend import backend
    if backend is None:raise ValueError('backend')

def verify_only():
    import pwd
    need(sys.argv==['-'] and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(sys.executable==PY and hashlib.sha256(Path(PY).resolve(strict=True).read_bytes()).hexdigest()==EXE)
    need('TMUX' not in os.environ and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and 'SSLKEYLOGFILE' not in os.environ)
    need(not any(k.split('.')[0] in ('cryptography','_cffi_backend','channel30') for k in sys.modules))
    original=tuple(sys.path)
    bind()
    need(numpy_version()=='2.2.6')
    npmod=sys.modules['numpy']
    ext=sys.modules['numpy._core._multiarray_umath']
    need(Path(ext.__file__).resolve(strict=True)==Path(npmod.__file__).resolve(strict=True).parent/'_core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so')
    need(tuple(sys.path)==original)
    from cryptography.hazmat.primitives.asymmetric import x25519, ed25519
    from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
    from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    for obj in (x25519.X25519PrivateKey,x25519.X25519PublicKey,ed25519.Ed25519PrivateKey,ed25519.Ed25519PublicKey,Encoding.Raw,PublicFormat.Raw,HKDF,hashes.SHA256,AESGCM):
        need(obj is not None)
    for k,module in tuple(sys.modules.items()):
        if k=='cryptography' or k.startswith('cryptography.'):
            need((SYS/'cryptography') in Path(module.__file__).resolve(strict=True).parents)
    for k in ('cryptography.hazmat.primitives.asymmetric.ed25519',
              'cryptography.hazmat.primitives.asymmetric.x25519',
              'cryptography.hazmat.primitives.ciphers.aead',
              'cryptography.hazmat.bindings._openssl','_cffi_backend'):
        p=Path(sys.modules[k].__file__)
        pin(p,PINS[p.relative_to(SYS).as_posix()])
    need(tuple(sys.path)==original)

    need(not any(k in sys.modules for k in ('channel30','phase','bind241_r4')))
    return dict(status='IMPORT_ONLY',mode='foreground',symbols=9,python=EXE,dependency_source=DEP,
                numpy=numpy_version(),abi=sysconfig.get_config_var('SOABI'),
                pinned_backend_files=len(PINS),path_unchanged=True)

def numpy_version():
    return sys.modules['numpy'].__version__

if __name__=='__main__':
    import json
    try:
        receipt=verify_only()
    except BaseException as err:
        print('HOLD',type(err).__name__,flush=True)
        raise SystemExit(2)
    print(json.dumps(receipt,sort_keys=True),flush=True)
WF241_IMPORT_ONLY
