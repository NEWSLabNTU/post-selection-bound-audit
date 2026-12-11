set -eu
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
ionice -c2 -n7 nice -n 19 python3 -B - <<'PY'
import base64,datetime,gzip,hashlib,json,shutil
from pathlib import Path
r=Path('/home/thsxw/ndpnet_densetnt_evalprep_20261203')
b=Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1')
shared=Path('/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203')
expected='83db559aaeb17960ea9e345d8c14c1fd52449a1a7119bb7d71e3578bd71aa794'
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(8*1024*1024),b''):h.update(chunk)
    return h.hexdigest()
summary=json.loads((b/'native_v1/readback_118_summary.json').read_text())
assert summary['observed_windows']==summary['ordered_id_matches']==5858 and summary['missing']==summary['duplicates']==0
shared.mkdir(exist_ok=True)
dst=shared/'native_history_complete_v1.tar'
if dst.exists():
    observed=digest(dst)
    assert observed==expected,('existing shared artifact differs',observed)
    status='credited_existing_identical'
else:
    with (b/'native_v1.tar').open('rb') as src,dst.open('xb') as out:shutil.copyfileobj(src,out,length=8*1024*1024)
    observed=digest(dst)
    assert observed==expected,(observed,expected)
    status='copied_and_read_back'
print('SHARED_ARCHIVE_READBACK',json.dumps(dict(path=str(dst),bytes=dst.stat().st_size,expected_sha256=expected,observed_sha256=observed,status=status,time=datetime.datetime.now().astimezone().isoformat(),space=shutil.disk_usage(shared)._asdict())),flush=True)
paths={('native/'+name):b/'native_v1'/name for name in ('windows.jsonl','summary.json','readback_118.jsonl','readback_118_summary.json')}
for model in ('ndpnet','densetnt'):
    for name in ('receipt.json','rehearsal.json','predictions.sqlite'):paths[model+'/'+name]=r/('rehearsal_'+model+'_r3')/name
for name,p in paths.items():
    raw=p.read_bytes();print('FILE',json.dumps(dict(name=name,sha256=hashlib.sha256(raw).hexdigest(),gzip_b64=base64.b64encode(gzip.compress(raw)).decode())),flush=True)
for name in ('predict_ledger_r3.py','shared_actions.py','readback_118_recovery.py','scenario_descriptor_set.pb'):
    p=r/name;print('DELIVERED_CODE',json.dumps(dict(path=str(p),sha256=digest(p))))
PY
