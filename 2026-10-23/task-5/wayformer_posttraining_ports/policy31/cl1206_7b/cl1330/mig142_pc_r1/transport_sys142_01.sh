nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader || exit $?
set -eu
date -Is
hostname
if [ -x /usr/bin/python3.10 ]; then
CUDA_VISIBLE_DEVICES='' /usr/bin/python3.10 -IB - <<'CHECK_TRANSPORT_IMPORTS'
import sys,sysconfig,hashlib,importlib
from pathlib import Path
def show(label,p):
    path=Path(p).resolve(strict=True)
    print(label,p,str(path),hashlib.sha256(path.read_bytes()).hexdigest())
abi=sysconfig.get_config_var('SOABI')
print('expect cpython-310-aarch64-linux-gnu observed',abi,'python',sys.version.split()[0])
show('interpreter',sys.executable)
if abi=='cpython-310-aarch64-linux-gnu':
    for name,syms in (
        ('cffi',('FFI',)),('_cffi_backend',('FFI',)),('cryptography',()),
        ('cryptography.hazmat.backends.openssl.backend',('backend',)),
        ('cryptography.hazmat.bindings.openssl.binding',('Binding',)),
        ('cryptography.hazmat.primitives.asymmetric.x25519',('X25519PrivateKey.generate','X25519PrivateKey.exchange','X25519PrivateKey.public_key','X25519PublicKey.from_public_bytes','X25519PublicKey.public_bytes')),
        ('cryptography.hazmat.primitives.asymmetric.ed25519',('Ed25519PrivateKey.generate','Ed25519PrivateKey.public_key','Ed25519PrivateKey.sign','Ed25519PublicKey.from_public_bytes','Ed25519PublicKey.public_bytes','Ed25519PublicKey.verify')),
        ('cryptography.hazmat.primitives.serialization',('Encoding.Raw','PublicFormat.Raw')),
        ('cryptography.hazmat.primitives.kdf.hkdf',('HKDF.derive',)),
        ('cryptography.hazmat.primitives.hashes',('SHA256',)),
        ('cryptography.hazmat.primitives.ciphers.aead',('AESGCM.encrypt','AESGCM.decrypt'))):
        try:m=importlib.import_module(name)
        except (OSError,ImportError) as ex:
            print('UNAVAILABLE',name,type(ex).__name__,str(ex))
            continue
        show(name,m.__file__)
        if hasattr(m,'__version__'): print(name,'version',m.__version__)
        for attr in syms:
            obj=m
            for part in attr.split('.'):obj=getattr(obj,part,None)
            print('expect present',attr,'observed',obj is not None)
        if name.endswith('openssl.backend') and hasattr(m,'backend'):
            print('OpenSSL',m.backend.openssl_version_text())
    for name in ('cryptography.hazmat.bindings._openssl','cryptography.hazmat.bindings._rust'):
        if name in sys.modules:show(name,sys.modules[name].__file__)
CHECK_TRANSPORT_IMPORTS
else
printf 'UNAVAILABLE /usr/bin/python3.10\n'
fi
date -Is
