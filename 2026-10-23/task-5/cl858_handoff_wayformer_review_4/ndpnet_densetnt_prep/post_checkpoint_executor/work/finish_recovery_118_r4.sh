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
summary=json.loads((b/'native_v1/readback_118_r3_summary.json').read_text())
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
wrapper=r/'run_ledger_recovery_r4.sh'
with wrapper.open('xb') as f:f.write(base64.b64decode('IyEvdXNyL2Jpbi9lbnYgYmFzaA0Kc2V0IC1ldQ0KIyBNT0RFTCBTRUVEIERFVklDRTsgQ1VEQV9WSVNJQkxFX0RFVklDRVMgaXMgYXNzaWduZWQgYnkgdGhlIGxhdGVyIHJ1biBvd25lci4NCm1vZGVsPSQxDQpzZWVkPSQyDQpkZXZpY2U9JHszOi1jcHV9DQpSPS9ob21lL3Roc3h3L25kcG5ldF9kZW5zZXRudF9ldmFscHJlcF8yMDI2MTIwMw0KQj0vbW50L3JlbmVnYWRlL3Roc3h3L25kcG5ldF9kZW5zZXRudF9ldmFscHJlcF8yMDI2MTIwMy9yZWNvdmVyeV92MS9uYXRpdmVfdjENCk89L2hvbWUvdGhzeHcvbGFiZHJpdmVfaG9tZS9uZHBuZXRfZGVuc2V0bnRfZXZhbHByZXBfMjAyNjEyMDMNCmNhc2UgIiRzZWVkIiBpbiAyMDI2MTAwNnwyMDI2MTAwNykgOzsgKikgZWNobyAnVW5zdXBwb3J0ZWQgc2VlZCcgPiYyOyBleGl0IDI7OyBlc2FjDQpjYXNlICIkbW9kZWwiIGluDQogbmRwbmV0KSBjaGVja3BvaW50PS9ob21lL3Roc3h3L25kcG5ldF93b21kX3ByZXBfMjAyNjEyMDIvZm9ybWFsXzA2XzA3LyRzZWVkL2Vwb2NoMzIuY2twdCA7Ow0KIGRlbnNldG50KSBjaGVja3BvaW50PS9ob21lL3Roc3h3L25kcG5ldF9kZW5zZXRudF9kZW5zZV9saW51eF8yMDI2MTIwMi9zZXJpYWxfMjAyNjEwMDZfMjAyNjEwMDcvZm9ybWFsXyRzZWVkL2xhc3QucHQgOzsNCiAqKSBlY2hvICdVbnN1cHBvcnRlZCBtb2RlbCcgPiYyOyBleGl0IDI7Ow0KZXNhYw0KZXhwb3J0IFRNUERJUj0iJFIvcnVudGltZSIgWERHX0NBQ0hFX0hPTUU9IiRSL3J1bnRpbWUiIFhER19DT05GSUdfSE9NRT0iJFIvcnVudGltZSIgTVBMQ09ORklHRElSPSIkUi9ydW50aW1lIiBUT1JDSF9IT01FPSIkUi9ydW50aW1lIiBDVURBX0NBQ0hFX1BBVEg9IiRSL3J1bnRpbWUiDQpleHBvcnQgUFlUSE9ORE9OVFdSSVRFQllURUNPREU9MSBPTVBfTlVNX1RIUkVBRFM9MSBPUEVOQkxBU19OVU1fVEhSRUFEUz0xIE1LTF9OVU1fVEhSRUFEUz0xDQpjZCAiJFIiDQpleGVjIC9ob21lL3Roc3h3L2NsODIwL2NsODIzL3ZlbnYvYmluL3B5dGhvbiAtQiBwcmVkaWN0X2xlZGdlcl9yNC5weSAtLW1vZGVsICIkbW9kZWwiIC0tc2VlZCAiJHNlZWQiIC0tY2hlY2twb2ludCAiJGNoZWNrcG9pbnQiIC0taW5wdXRzICIkQiIgLS1vdXRwdXQgIiRPL2xlZGdlcl8ke21vZGVsfV8ke3NlZWR9IiAtLWRldmljZSAiJGRldmljZSINCg=='))
paths={('native/'+name):b/'native_v1'/name for name in ('windows.jsonl','summary.json','readback_118_r3.jsonl','readback_118_r3_summary.json')}
for model in ('ndpnet','densetnt'):
    for name in ('receipt.json','rehearsal.json','predictions.sqlite'):paths[model+'/'+name]=r/('rehearsal_'+model+'_r3')/name
for model in ('ndpnet','densetnt'):
    for name in ('receipt.json','rehearsal.json','predictions.sqlite'):paths['tie_'+model+'/'+name]=r/('tie_'+model+'_r4')/name
for name,p in paths.items():
    raw=p.read_bytes();print('FILE',json.dumps(dict(name=name,sha256=hashlib.sha256(raw).hexdigest(),gzip_b64=base64.b64encode(gzip.compress(raw)).decode())),flush=True)
for name in ('run_ledger_recovery_r4.sh','predict_ledger_r4.py','registered_pool.py','shared_actions.py','readback_118_r3.py','scenario_descriptor_set.pb'):
    p=r/name;print('DELIVERED_CODE',json.dumps(dict(path=str(p),sha256=digest(p))))
PY
