nvidia-smi -i 0 --query-gpu=timestamp,uuid,driver_version,mig.mode.current --format=csv,noheader || exit $?
set -euo pipefail
date -Is
hostname
id -un
nvidia-smi -L | awk '/^GPU /{ok=($2=="0:")} ok'
nvidia-smi -i 0 | awk '/Processes:/{done=1} /MIG devices:/{show=1} show && !done'
printf 'expected arm-a100 GPU0 GPU-d675772b-2b14-5155-8855-14786b425f58 570.124.06 GI/CI 0/0 MIG-1f985427-c4d5-5325-8248-9d6294931ce8 7g.40gb 40443MiB\n'
awk '/^(MemTotal|MemAvailable|SwapFree):/{print}' /proc/meminfo
df -B1 --output=fstype,size,avail,target /tmp3/thsxw_wf
stat -c 'parent %n owner=%U mode=%a type=%F' -- /tmp3/thsxw_wf
P=/home/thsxw/cl464/venv310/bin/python
printf 'expected 03bb5d246e83c44204ef38044b062fdc46c2835881874e763c44c48b4304c490 Python 3.10.12 torch 2.11.0+cu128 numpy 2.2.6 runtime 12.8.90\n'
sha256sum "$P"
export CUDA_VISIBLE_DEVICES='' CUDA_CACHE_DISABLE=1
"$P" -IB - <<'PY142_STACK'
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
PY142_STACK
date -Is
