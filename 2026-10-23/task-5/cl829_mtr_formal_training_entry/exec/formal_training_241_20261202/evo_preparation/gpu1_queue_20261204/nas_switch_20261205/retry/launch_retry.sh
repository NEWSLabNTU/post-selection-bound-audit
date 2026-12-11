set -euo pipefail
umask 077
/usr/bin/python3 -I -S -B - <<'CL829_LAUNCH_RETRY'
import base64,hashlib,json,os,subprocess
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
package=root/'evo_nas_retry_20261205'
control=root/'nas_retry_20261205'
receipt=package/'TARGET_NAS_PARSE_RECEIPT.json'
receipt_sha='a8e569289e1579cda42d5b8a150cd8583afbfb2769c6f3d3e338abd178e09081'
assert hashlib.sha256(receipt.read_bytes()).hexdigest()==receipt_sha
assert json.loads((root/'formal_training_nas_20261205/s20261006/exit.json').read_bytes())['exit_code']==12
assert (root/'formal_training_nas_20261205/serial_exit.json').is_file()
assert not (root/'formal_training_nas_retry_20261205').exists()
script=control/'run_three_seeds_nas.py'
assert hashlib.sha256(script.read_bytes()).hexdigest()=='33d86e95a7ee1510fb206ee498556924eecb720279de798b38f5103f3055ecb9'
assert not (control/'serial_submission.json').exists()
found=[]
for p in Path('/proc').iterdir():
    if not p.name.isdecimal():continue
    try:
        if p.stat().st_uid!=os.getuid():continue
        args=[x.decode('utf8','replace') for x in (p/'cmdline').read_bytes().split(b'\0') if x]
        watched=[str(root/name) for name in ('evo_nas_20261205/entry_evo/train_entry.py','evo_nas_retry_20261205/entry_evo/train_entry.py','nas_switch_20261205/run_three_seeds_nas.py', 'nas_retry_20261205/run_three_seeds_nas.py')]
        if any(arg in watched for arg in args):found.append(int(p.name))
    except (FileNotFoundError,ProcessLookupError):continue
assert not found,found
with (control/'serial_stdout.txt').open('xb') as out,(control/'serial_stderr.txt').open('xb') as err:
    process=subprocess.Popen(['/usr/bin/python3','-I','-S','-B',str(script),receipt_sha],cwd='/home/thsxw',stdin=subprocess.DEVNULL,stdout=out,stderr=err,start_new_session=True)
record={'observed_utc':datetime.now(timezone.utc).isoformat(),'pid':process.pid,'script':str(script),'script_sha256':hashlib.sha256(script.read_bytes()).hexdigest(),'parse_receipt_sha256':receipt_sha,'scope':'Finite continuation from completed checkpoint with NAS archive retry; no training auto-restart loop'}
with (control/'serial_submission.json').open('x') as handle:json.dump(record,handle,sort_keys=True,indent=2)
print('CL829_RETRY_SUBMITTED',json.dumps(record,sort_keys=True))
paths=[package/name for name in ('TARGET_NAS_PARSE_RECEIPT.json','MTR_WOMD_S20261006_NAS.json','MTR_WOMD_S20261007_NAS.json','MTR_WOMD_S20261008_NAS.json','application_nas.json','registration_s20261006_nas.json','restart_s20261006_nas.json')]
paths += [package/'entry_evo/mtr_runtime.py',control/'run_three_seeds_nas.py',control/'stage_and_boundary.json',control/'serial_submission.json']
files=[]
for path in paths:
    raw=path.read_bytes();files.append({'name':path.name,'path':str(path),'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),'base64':base64.b64encode(raw).decode()})
print('CL829_RETRY_FILES',json.dumps(files,sort_keys=True))
CL829_LAUNCH_RETRY
