from pathlib import Path
import hashlib,sys,json,re,base64
w=Path(__file__).resolve().parent
lines=[]
for name in ['cl1201_status133_15102235','cl1201_status133_15103051',sys.argv[1]]:
    lines.extend((w.parent/'n0_entry/records'/name).read_text().splitlines())
J='/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/n0_ndp08_133'
e=(w/'exact_s0.py').read_bytes()
h=hashlib.sha256(e).hexdigest()
assert h=='fbac5dadddf06c6766f148bd46c0a81f52b5d06534c798b2b2429072f243e537'
paths=['formal_s0_20261008.npz','formal_s0_20261008.json','card_two.txt','venv/bin/python']
items=[l for l in (w/'sums133').read_text().splitlines() if any(l.endswith('/'+p) for p in paths)]
assert len(items)==4
for k in ['two','p1','p2']:
    sha=next(l[:64] for l in lines if re.fullmatch('[0-9a-f]{64}  '+k+r'\.json',l))
    items.append(f'{sha}  {J}/{k}.json')
    terminal=(w.parent/'n0_entry/records'/sys.argv[1]).read_text().splitlines()
    idx=next(i for i,l in enumerate(terminal) if l.endswith(' DONE '+k))
    val=next(l for l in reversed(terminal[:idx]) if l.startswith('N0_RESULT '))
    s=json.loads(val[10:])['S0_0']['sha256']
    items.append(f'{s}  {J}/{k}/S0_0.sqlite')
manifest='\n'.join(items)+'\n'
(w/'identity133.sha256').open('xb').write(manifest.encode())
shell=f"""set -euo pipefail
cd {J}
date -Is
hostname
sha256sum -c - <<'INPUTS'
{manifest}INPUTS
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python -IB - <<'PY'
import base64,hashlib
src=base64.b64decode('{base64.b64encode(e).decode()}')
digest=hashlib.sha256(src).hexdigest()
print('REPORT_CODE_SHA256',digest,flush=True)
if digest!='{h}':raise SystemExit('CONFLICT code')
exec(compile(src,'exact_s0.py','exec'))
PY
date -Is
"""
(w/'exact133.sh').open('xb').write(shell.encode())
print(manifest)
for k in ['exact_s0.py','identity133.sha256','exact133.sh']:
 print(k,hashlib.sha256((w/k).read_bytes()).hexdigest())
