"""PC-only assembly. Pin the separate grant and review supplied by the original authority.
No SSH here. Copy exact admin bytes, never use a numeric round trip outside Python."""
from pathlib import Path
import json,hashlib,sys
D=Path(__file__).resolve().parent
T=D.parents[2]
C=T/'cl1324_keyan10'
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(v):return json.dumps(v,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()
def checked(p,h):
    b=p.read_bytes()
    assert sha(b)==h
    return b
def local(rel,h):
    p=(C/rel).resolve(strict=True)
    assert C in p.parents
    return checked(p,h)
assert __debug__
kit=json.loads(checked(D.parent/'KIT24.json','226815e53afcc73f20b171b9be0e05a497e851afe078311e4958c9bce7835e0a'))
files=json.loads(checked(D.parent/'b4/manifest.json','06587a321dee277fefe8645bca3e65a73718865473f55240dc3b12510d8ef4cd'))
checked(T/'cl131_post_seed2_tools/phase_b/ssh_log/9696_10.4.42.241/stdout.txt','69b317719669e409d4d024b37c8a24e39d8b8e174b92a74f735d58d75f74cbab')
checked(T/'cl1318_keyan10/OWNER_CL1318.txt','07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3')
checked(T/'cl_mainline_next_after1323_20261218/NEXT_KEYAN10_AFTER_CL1323.md','d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd')
grantfile,gpin,reviewfile,review,bundle=sys.argv[1:]
src={p:(D/p).read_bytes() for p in ('caller24.py','registry24_r2.py','pack24.py')}
assert sha(wire({k:sha(v) for k,v in src.items()}))==bundle
local(reviewfile,review)
raw=local(grantfile,gpin)
g=json.loads(raw)
assert raw==wire(g) and g['scope']=='evidence-only' and g['prior']=='unspent'
assert g['attempt'] and type(g['deadline'])==int and g['activated'] is False and g['private_chain_ready'] is True
assert g['close']=='833462aeed08591729e5c69e9acf24d4f847643a73173f5273595022002e3a44'
assert g['accepted']=='d7c4e7417c7d38a842d5ddda7a2de15275a36fb216012d010ee2dec22d6f7bc0'
assert g['B4_accepted']=='8260ed29fc4bec5bbef4ab6b57f5db2fd7ab2bc3cb2d4a76acc0edc80f7f1682'
assert g['external']['owner_source_ruling']=='07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3'
assert len(g['external'])==7
for h in (review,gpin,bundle,*g['external'].values()):
    assert len(h)==64 and bytes.fromhex(h).hex()==h
head=b"""set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
date -Is
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
"""
tail=b"""
import traceback
try:
    run24(json.loads(grant_bytes),gpin,review)
except BaseException as exc:
    print('B5_HOLD',type(exc).__name__,[(Path(t.filename).name,t.name,t.lineno) for t in traceback.extract_tb(exc.__traceback__)])
    raise SystemExit(1)
PY
date -Is
"""
body=b'\n'.join([head,src['caller24.py'],('bootstrap('+repr(kit)+','+repr(files)+')').encode(),
                 src['registry24_r2.py'],('grant_bytes,gpin,review='+repr((raw,gpin,review))).encode(),tail])
out=D/'evidence24.sh'
with out.open('xb') as f:f.write(body)
print(out,sha(out.read_bytes()))
