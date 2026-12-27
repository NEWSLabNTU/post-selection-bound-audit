"""WF nuPlan 142 only. One fresh transfer process per authorized phase.

The custodian must authenticate this file, the complete role tree, environment
and permit, and own the lock and STOP path before calling. No stage or GO here.
Call enter142 OR bind then use the original ends13.enter142, never both.
Any exception terminates this process through the original STOP path.
"""
import hashlib
import importlib
import importlib.util
import os
from pathlib import Path
import socket
import sys
import sysconfig

PY = Path('/home/thsxw/cl464/venv310/bin/python')
PY_SHA = '03bb5d246e83c44204ef38044b062fdc46c2835881874e763c44c48b4304c490'
ABI = 'cpython-310-aarch64-linux-gnu'
SYSTEM = Path('/usr/lib/python3/dist-packages')
PHASES = {'project': 'receive_history', 's20261006': 'send_s20261006',
          's20261007': 'send_s20261007', 's20261008': 'send_s20261008'}
# Exact system modules observed by #3264. The original environment remains
# responsible for all numerical imports and its separate inventory checks.
PINS = {
    '_cffi_backend': ('_cffi_backend.cpython-310-aarch64-linux-gnu.so', '4f7901b3814da9d326403051bbfc78bd92531f177703a6e013abe38e7fd289e7'),
    'cryptography': ('cryptography/__init__.py', 'a99f7ff7ac49f1abbe00a91d9362aaeb444a37bcc66a29bff1863fac0cb7fd06'),
    'cryptography.hazmat.backends.openssl.backend': ('cryptography/hazmat/backends/openssl/backend.py', '63ade458f2e4a53e0e6b24b85df6aaa6e4bf305f982e8eb124da83a1936ae74a'),
    'cryptography.hazmat.bindings.openssl.binding': ('cryptography/hazmat/bindings/openssl/binding.py', '75ebc91225f159a0c11524741cddb99c94b2114b734ae0c2b42c7676f9f07ce4'),
    'cryptography.hazmat.primitives.asymmetric.x25519': ('cryptography/hazmat/primitives/asymmetric/x25519.py', 'fa76da1a5813d6cb9f3bd21cfaeaf0283aa5f036b453718bea164920ca878157'),
    'cryptography.hazmat.primitives.asymmetric.ed25519': ('cryptography/hazmat/primitives/asymmetric/ed25519.py', '438d9fd42a6796df544d27e1dbd4fcc5c74482235a896af65a2737b0bfde2679'),
    'cryptography.hazmat.primitives.serialization': ('cryptography/hazmat/primitives/serialization/__init__.py', '4402c4b6117bc118e53324ef4aad3d5e62907b2ef8b6c49d0c20ac0da0fac905'),
    'cryptography.hazmat.primitives.kdf.hkdf': ('cryptography/hazmat/primitives/kdf/hkdf.py', '76847bd308ce700e7a87186142d57633e7a46a38e3af98684f917c28cc6865da'),
    'cryptography.hazmat.primitives.hashes': ('cryptography/hazmat/primitives/hashes.py', '70b34970a2ac23c13a66110d2a4a69b09ffc4ba5bdef2d2d1f35daf8004186d6'),
    'cryptography.hazmat.primitives.ciphers.aead': ('cryptography/hazmat/primitives/ciphers/aead.py', '78acd51f699ffb968549a04e1bd26724001ded70677fdc38047d94bb6653d35c'),
    'cryptography.hazmat.bindings._openssl': ('cryptography/hazmat/bindings/_openssl.abi3.so', 'fc7b5b1a1b5f20bcf73a8d97256927bcad1407d7f171f3d8873e2f9c6897e782'),
}


def _require(ok):
    if not ok:
        raise RuntimeError('WF 142 transfer dependency hold')


def _file(path, digest):
    _require(path.resolve(strict=True) == path and path.is_file())
    _require(hashlib.sha256(path.read_bytes()).hexdigest() == digest)


def _load(name):
    path = SYSTEM / PINS[name][0]
    spec = importlib.util.spec_from_file_location(name, path)
    _require(spec is not None and spec.loader is not None and name not in sys.modules)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    _require(sys.modules[name] is module)


def bind():
    _require(sys.flags.isolated and sys.dont_write_bytecode and __debug__)
    _require(sys.implementation.name == 'cpython' and sys.version_info[:3] == (3, 10, 12))
    _require(sysconfig.get_config_var('SOABI') == ABI and socket.gethostname() == 'arm-a100')
    _require(Path(sys.executable) == PY and Path(sys.prefix) == PY.parent.parent)
    _require(os.environ.get('CUDA_VISIBLE_DEVICES') == '')
    _file(PY.resolve(strict=True), PY_SHA)
    _file(Path('/proc/self/exe').resolve(strict=True), PY_SHA)
    _require(not any(n.split('.')[0] in ('cryptography', '_cffi_backend', 'channel30',
                                         'endpoint142', 'port30_142') for n in sys.modules))
    before = tuple(sys.path)
    _require(str(SYSTEM) not in before)
    for rel, digest in PINS.values():
        _file(SYSTEM / rel, digest)
    _load('_cffi_backend')
    _load('cryptography')
    for name, (rel, digest) in PINS.items():
        module = importlib.import_module(name)
        path = SYSTEM / rel
        _require(Path(module.__file__) == path and Path(module.__spec__.origin) == path)
        _file(path, digest)
    _require(sys.modules['_cffi_backend'].__version__ == '1.15.0')
    _require(sys.modules['cryptography'].__version__ == '3.4.8')
    backend = sys.modules['cryptography.hazmat.backends.openssl.backend'].backend
    _require(backend.openssl_version_text() == 'OpenSSL 3.0.2 15 Mar 2022')
    _require(tuple(sys.path) == before)
    return True


def enter142(service, ctx, prior, spec):
    stage = spec['stage']
    permit = ctx.permit
    _require(stage in PHASES and permit['phase'] == PHASES[stage])
    _require(type(permit['attempt']) is int and permit['attempt'] == 1)
    _require(permit['truth_join'] is False)
    bind()
    # Existing authenticated module paths only. No new Offer until prepare.
    import ends13
    import endpoint142
    return ends13.enter142(endpoint142, service, ctx, prior, spec)
