"""PC only after exact approval. Admin only, no SSH and no private event."""
from pathlib import Path
import hashlib,json,sys
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl1324_keyan10'
def wire(x):return json.dumps(x,sort_keys=True,allow_nan=False,ensure_ascii=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def check(f,h):
    b=f.read_bytes()
    assert sha(b)==h
    return b
assert __debug__
kit=json.loads(check(D.parent/'KIT24.json','226815e53afcc73f20b171b9be0e05a497e851afe078311e4958c9bce7835e0a'))
check(A/'OWNER_E9_24.txt','cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c')
check(A/'REQUEST_DENSE_CL1324.md','618d2362278b5def271313d58e067619b38c0e3c59490024efe0c9a544c8a036')
check(T/'cl131_post_seed2_tools/phase_b/ssh_log/9697_10.4.42.241/stdout.txt','1164b5fdd2f141abc5b86a9c602c0b1e16122a5d25d9eb8b0b8ed6e26217f55e')
release,pin,review,bundle=sys.argv[1:]
doc=check(A/release,pin)
g=json.loads(doc)
assert doc==wire(g) and g['bundle']==bundle
check(A/review,g['review'])
src=(D/'activation24.py').read_bytes()
assert sha(wire({'activation24.py':sha(src),'pack_activate.py':sha(Path(__file__).read_bytes())}))==bundle
head=b"""set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
date -Is
/usr/bin/python3 -IB - <<'PY'
"""
tail=('activate('+repr(kit)+',json.loads('+repr(doc)+'),'+repr(pin)+')\nPY\ndate -Is\n').encode()
out=D/'activate241.sh'
with out.open('xb') as f:f.write(head+src+b'\n'+tail)
print(out,sha(out.read_bytes()))
