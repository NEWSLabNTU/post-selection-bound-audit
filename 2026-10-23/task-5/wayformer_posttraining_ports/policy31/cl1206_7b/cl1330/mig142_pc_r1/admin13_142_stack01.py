import os,sys,sysconfig,stat,hashlib,importlib,importlib.metadata
p='/tmp3/thsxw_wf/wf1206'
try:
    st=os.lstat(p)
except FileNotFoundError:
    print('expected UNOPENED single name',p,'observed ABSENT')
else:
    print('expected UNOPENED single name',p,'observed EXISTS')
print('parent W+X',os.access(os.path.dirname(p),os.W_OK|os.X_OK))
print('python',sys.version.split()[0],sys.executable,sysconfig.get_config_var('SOABI'))
for key in ['torch','numpy','nvidia-cuda-runtime-cu12','omegaconf','cryptography','cffi']:
    try:print('version',key,importlib.metadata.version(key))
    except importlib.metadata.PackageNotFoundError: print('metadata not visible',key)
for mod,names in [('_cffi_backend',()),('cryptography',()),('cryptography.hazmat.backends.openssl.backend',('backend',)),('cryptography.hazmat.primitives.asymmetric.x25519',('X25519PrivateKey',)),('cryptography.hazmat.primitives.asymmetric.ed25519',('Ed25519PrivateKey',)),('cryptography.hazmat.primitives.serialization',('Encoding','PublicFormat')),('cryptography.hazmat.primitives.kdf.hkdf',('HKDF',)),('cryptography.hazmat.primitives.hashes',('SHA256',)),('cryptography.hazmat.primitives.ciphers.aead',('AESGCM',))]:
    if mod.startswith('cryptography.') and not crypt:break
    try:m=importlib.import_module(mod)
    except (ImportError,OSError) as ex:
        print('not available',mod,type(ex).__name__,str(ex))
        if mod=='cryptography':crypt=False
        continue
    if mod=='cryptography':crypt=True
    print('imports',mod,'symbols',all(hasattr(m,k) for k in names),getattr(m,'__version__',''),m.__file__)
