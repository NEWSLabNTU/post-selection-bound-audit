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
