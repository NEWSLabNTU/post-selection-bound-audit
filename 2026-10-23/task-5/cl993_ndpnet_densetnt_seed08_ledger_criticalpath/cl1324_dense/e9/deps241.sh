set -eu
test "$(hostname)" = newslab-server-241
test "$(id -un)" = thsxw
date -Is
for py in /usr/bin/python3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python; do
"$py" -IB - <<'PY'
import hashlib,sys,sysconfig,platform,importlib.metadata as md,importlib.util as util
from pathlib import Path
def pin(f):return hashlib.sha256(f.read_bytes()).hexdigest()
print('interpreter',sys.executable,sys.version.split()[0],sysconfig.get_config_var('SOABI'),platform.machine(),pin(Path(sys.executable).resolve()))
for mod in ('cryptography','numpy','_cffi_backend','cffi','scipy'):
    spec=util.find_spec(mod)
    if spec is None:
        print(mod,'absent')
        continue
    p=Path(spec.origin).resolve()
    try:version=md.version(mod if mod!='_cffi_backend' else 'cffi')
    except md.PackageNotFoundError:version='unknown'
    print(mod,version,p,pin(p))
    paths={'cryptography':('hazmat/bindings/_rust*.so','hazmat/bindings/_openssl*.so','hazmat/primitives/ciphers/aead.py','hazmat/primitives/asymmetric/ed25519.py','hazmat/primitives/asymmetric/x25519.py'),'numpy':('core/_multiarray_umath*.so','_core/_multiarray_umath*.so')}
    for pattern in paths.get(mod,()):
        for f in sorted(p.parent.glob(pattern)):print('member',f.name,pin(f))
PY
done
date -Is
