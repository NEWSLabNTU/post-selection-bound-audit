set -eu
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
ionice -c2 -n7 nice -n 19 python3 -B - <<'PY'
import base64,gzip,hashlib,json,datetime
from pathlib import Path
r=Path('/home/thsxw/ndpnet_densetnt_evalprep_20261203')
b=Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/buffered_v1/native_v1')
paths={('native/'+name):b/name for name in ('windows.jsonl','summary.json','readback_118.jsonl','readback_118_summary.json')}
for model in ('ndpnet','densetnt'):
    for name in ('receipt.json','rehearsal.json','predictions.sqlite'):paths[model+'/'+name]=r/('rehearsal_'+model+'_r3')/name
for name,p in paths.items():
    raw=p.read_bytes();print('FILE',json.dumps(dict(name=name,sha256=hashlib.sha256(raw).hexdigest(),gzip_b64=base64.b64encode(gzip.compress(raw)).decode())))
for name in ('predict_ledger_r3.py','run_ledger_r3.sh','shared_actions.py','readback_118.py','scenario_descriptor_set.pb'):
    p=r/name;print('DELIVERED_CODE',json.dumps(dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest())))
p=Path('/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/native_history_complete_v1.tar')
h=hashlib.sha256()
with p.open('rb') as f:
    for chunk in iter(lambda:f.read(8*1024*1024),b''):h.update(chunk)
print('SHARED_ARCHIVE_READBACK',json.dumps(dict(path=str(p),sha256=h.hexdigest(),bytes=p.stat().st_size,time=datetime.datetime.now().astimezone().isoformat())))
PY
