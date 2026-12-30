"""Build one ordinary software request. No wrapper call or credentials."""
from pathlib import Path
import zlib,hashlib
D=Path(__file__).resolve().parent
P=D.parent/'preflight'
S='cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82'
Z='5c7f00be25149fde47ace85ac0267ed803e605296e7f3a5bc6718f1684d8e36f'
M='8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790'
HEAD=b"""nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'ND_INSTALL_ONLY_29O'
"""
END=b'raise SystemExit(main())\nND_INSTALL_ONLY_29O\n'
def h(b):return hashlib.sha256(b).hexdigest()
def get(n,pin):
    b=(P/n).read_bytes()
    if h(b)!=pin:raise ValueError(n)
    return b
def item(name,b):
    s=zlib.compress(b,9).hex()
    return (name+'=(\n'+''.join("'"+s[i:i+512]+"'\n" for i in range(0,len(s),512))+')\n').encode('ascii')
def render():
    core=get('software.py',S)+(D/'remote.py.in').read_bytes()
    data=item('ZIP_HEX',get('software.zip',Z))+item('BILL_HEX',get('SOFTWARE.tsv',M))
    return HEAD+core+data+("PIN='"+Z+"'\n").encode()+END
if __name__=='__main__':
    b=render()
    print('request',len(b),h(b))
    print('LF only observed',b'\r' not in b,'expected True')
    assert b'\r' not in b and b.isascii()
    print('RESULT: PASS')
