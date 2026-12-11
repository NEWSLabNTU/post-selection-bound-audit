set -euo pipefail
umask 077
/usr/bin/python3 -I -S -B - <<'CL829_CUDA_SUBMIT'
import base64,hashlib,json,os,subprocess
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');package=root/'evo_nas_cuda_recovery_20261205';control=root/'nas_cuda_recovery_20261205'
receipt=package/'TARGET_NAS_PARSE_RECEIPT.json';receipt_sha='7f2d9295f34c2fd74d52b7675c6a6a29b80465d520cf6d8d8c9383b459b9fe7d'
assert hashlib.sha256(receipt.read_bytes()).hexdigest()==receipt_sha
assert json.loads((root/'formal_training_nas_retry_20261205/s20261006/exit.json').read_bytes())['exit_code']==1
assert not (root/'formal_training_nas_cuda_recovery_20261205').exists()
script=control/'run_three_seeds_nas.py'
assert hashlib.sha256(script.read_bytes()).hexdigest()=='dfbd9459ced9a41b8ee3dd96746985dc112c8da5b7cd94d0a397a15a27246f50'
assert not (control/'serial_submission.json').exists()
found=[]
watched=[str(root/name) for name in ('evo_nas_retry_20261205/entry_evo/train_entry.py','evo_nas_cuda_recovery_20261205/entry_evo/train_entry.py','nas_retry_20261205/run_three_seeds_nas.py','nas_cuda_recovery_20261205/run_three_seeds_nas.py')]
for p in Path('/proc').iterdir():
    if not p.name.isdecimal():continue
    try:
        if p.stat().st_uid!=os.getuid():continue
        args=[a.decode('utf8','replace') for a in (p/'cmdline').read_bytes().split(b'\0') if a]
        if any(a in watched for a in args):found.append(int(p.name))
    except (FileNotFoundError,ProcessLookupError):continue
assert not found,found
with (control/'serial_stdout.txt').open('xb') as out,(control/'serial_stderr.txt').open('xb') as err:
    process=subprocess.Popen(['/usr/bin/python3','-I','-S','-B',str(script),receipt_sha],cwd='/home/thsxw',stdin=subprocess.DEVNULL,stdout=out,stderr=err,start_new_session=True)
record={'observed_utc':datetime.now(timezone.utc).isoformat(),'pid':process.pid,'script':str(script),'script_sha256':hashlib.sha256(script.read_bytes()).hexdigest(),'parse_receipt_sha256':receipt_sha,'scope':'Single CUDA infrastructure recovery of designated seed, resume complete epoch3; no code/recipe change; retain failed attempt; no automatic training restart'}
with (control/'serial_submission.json').open('x') as f:json.dump(record,f,indent=2,sort_keys=True)
print('CL829_CUDA_SUBMITTED',json.dumps(record,sort_keys=True))
paths=[package/n for n in ('TARGET_NAS_PARSE_RECEIPT.json','MTR_WOMD_S20261006_NAS.json','MTR_WOMD_S20261007_NAS.json','MTR_WOMD_S20261008_NAS.json','application_nas.json','registration_s20261006_nas.json','restart_s20261006_nas.json')]+[control/'serial_submission.json']
files=[]
for path in paths:
    raw=path.read_bytes();files.append({'name':path.name,'path':str(path),'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),'base64':base64.b64encode(raw).decode()})
print('CL829_CUDA_FILES',json.dumps(files,sort_keys=True))
CL829_CUDA_SUBMIT
