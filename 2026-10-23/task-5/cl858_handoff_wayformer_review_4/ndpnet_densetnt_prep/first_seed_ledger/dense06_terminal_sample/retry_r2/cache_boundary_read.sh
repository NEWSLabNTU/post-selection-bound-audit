python3 -B - <<'PY'
from pathlib import Path
import hashlib
w=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
for rel,ranges in [('sources/densetnt/formal/native/utils_cython.pyx',[(86,336),(390,580)]),('sources/densetnt/formal/densetnt.yaml',[(1,100)]),('sources/densetnt/formal/native/modeling/decoder.py',[(200,360)]),('entry/shared_actions.py',[(1,100)])]:
 p=w/rel;print('FILE',rel,'SHA',hashlib.sha256(p.read_bytes()).hexdigest());ls=p.read_text().splitlines()
 for a,b in ranges:
  for i in range(a-1,min(b,len(ls))): print(str(i+1)+': '+ls[i])
PY
