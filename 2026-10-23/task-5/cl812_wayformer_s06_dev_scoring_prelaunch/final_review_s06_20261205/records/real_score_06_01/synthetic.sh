set -eu
umask 077
r=/home/thsxw/cl812_s06_rehearsal_01
cd "$r/score_mask_01"
export PYTHONPATH="$r/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code"
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
run="$r/dec05_pair_01/run"
sub="$run/score_mask_r3_pair_01"
hash=$("$py" -B - "$run" "$sub" <<'PY'
from pathlib import Path
import json,sys,hashlib,shutil
run,sub=map(Path,sys.argv[1:])
sha=lambda b:hashlib.sha256(b).hexdigest()
raw=(run/'score.request.json').read_bytes()
assert sha(raw)=='0e43a7df34d41babe2a34b8a98a489650525e03f299a907a74392315736c45af'
req=json.loads(raw)
assert req['split']=='synthetic' and req['log']==str(run/'ACCESS_LOG.md') and req['h5_path']==str(run/'synthetic.h5') and req['run_root']==str(run)
assert (run/'ACCESS_LOG.md').resolve()==run/'ACCESS_LOG.md' and (run/'ACCESS_LOG.md').stat().st_nlink==1
required=sum(p.stat().st_size for name in ('score.primary','score.backup') for p in (run/name).rglob('*') if p.is_file())
assert shutil.disk_usage(run).free>required,'insufficient space for paired fixture outputs'
sub.mkdir()
req.update(destination=str(sub/'primary'),backup=str(sub/'backup'))
b=(json.dumps(req,sort_keys=True)+chr(10)).encode()
(sub/'request.json').write_bytes(b)
print(sha(b))
PY
)
"$py" -B "$r/score_mask_01/scoring_entries.py" score "$sub/request.json" "$hash"
"$py" -B - "$sub" <<'PY'
import hashlib,json,sys
from pathlib import Path
sub=Path(sys.argv[1])
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for block in iter(lambda:f.read(4<<20),b''):h.update(block)
 return h.hexdigest()
out={}
for role in ('formal','certificate'):
 p=sub/'primary'/role
 b=sub/'backup'/role
 rec=json.loads((p/'RECEIPT.json').read_bytes())
 assert rec['status']=='passed' and sha(p/'RECEIPT.json')==sha(b/'RECEIPT.json')
 for name,key in [('ACTIONS.jsonl','actions_sha256'),('WINDOWS.jsonl','windows_sha256')]:
  assert rec[key]==sha(p/name)==sha(b/name)
 out[role]=sha(p/'RECEIPT.json')
 rad=json.loads((sub/'primary'/(role.upper()+'_RADII_RECEIPT.json')).read_bytes())
 assert rad['status']=='passed' and rad['scoring_receipt_sha256']==out[role],rad['status']
assert not list((sub/'primary').glob('*FAILURE*.json'))
print(json.dumps(out))
PY
