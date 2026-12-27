set -eu
A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
date -Is
CUDA_VISIBLE_DEVICES="" "$A/venv/bin/python" -B - "$A" <<'PY'
import sys,hashlib,json,os,importlib.util
from pathlib import Path as P
A=P(sys.argv[1]);J=P('/mnt/disk1/thsxw/cl1167_ndpnet_repeat243')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(J/'code/expected.json')=='bbda643a361d19fb05ab9c121482e3995a2e2ad520ef547957454842499ae260'
e=json.loads((J/'code/expected.json').read_bytes())
prefix='/home/thsxw/ndp_hours118_20261211/'
for k,h in e['absolute'].items():
 if k.startswith(prefix):
  p=A/k[len(prefix):];print('SOURCE',p,h,sha(p) if p.is_file() else 'absent')
D=A/'sources/deps'
q=sorted((p for p in D.rglob('*') if p.is_file() and not p.is_symlink()),key=lambda p:str(p.relative_to(D)).encode())
t=''.join(f'{sha(p)}  ./{p.relative_to(D)}\n' for p in q)
print('DEPS',D.exists(),len(q),hashlib.sha256(t.encode()).hexdigest())
for name in ['torch','torch_geometric','torch_cluster','torch_scatter','numpy']:
 b=P(importlib.util.find_spec(name).origin)
 print('LOAD',b,sha(b))
for seed in ('20261006','20261007','20261008'):
 print('HISTORY',seed,[(p.name,p.stat().st_mtime_ns) for p in (J/'runs').glob('a_'+seed+'_p?_t?.DONE')])
print('R4',sha(J/'code/n0_ledger_r4.py'))
print('INDEX',sha(A/'native_v1/windows.jsonl'))
PY
