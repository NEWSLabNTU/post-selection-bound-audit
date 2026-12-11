set -euo pipefail
umask 077
/usr/bin/python3 -I -S -B - <<'CL829_CUDA_SUBMIT'
import base64,hashlib,json,os,subprocess
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');package=root/'evo_nas_cuda_recovery15';control=root/'nas_cuda_recovery15'
receipt=package/'TARGET_NAS_PARSE_RECEIPT.json';receipt_sha='53c591d9372c5f510aefa2c99168c242541db450954702e8bc0d92ec72765d0d'
assert hashlib.sha256(receipt.read_bytes()).hexdigest()==receipt_sha
assert json.loads((root/'fr14/s20261006/exit.json').read_bytes())['exit_code']!=0
assert not (root/'fr15').exists()
script=control/'run_three_seeds_nas.py'
assert hashlib.sha256(script.read_bytes()).hexdigest()=='df18d06119852207a11e8fde06774d72d17dc6605c638be088502b6c77a208c5'
assert not (control/'serial_submission.json').exists()
found=[]
watched=[str(root/name) for name in ('evo_nas_cuda_recovery14/entry_evo/train_entry.py','evo_nas_cuda_recovery15/entry_evo/train_entry.py','nas_cuda_recovery14/run_three_seeds_nas.py','nas_cuda_recovery15/run_three_seeds_nas.py')]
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
record={'observed_utc':datetime.now(timezone.utc).isoformat(),'pid':process.pid,'script':str(script),'script_sha256':hashlib.sha256(script.read_bytes()).hexdigest(),'parse_receipt_sha256':receipt_sha,'scope':'Eighth recovery (zero-step a0014 out of GPU memory); resume complete epoch35 with short private fr15; retain failure and all checkpoints; no native-code/recipe or hardware change or automatic training restart'}
with (control/'serial_submission.json').open('x') as f:json.dump(record,f,indent=2,sort_keys=True)
print('CL829_CUDA_SUBMITTED',json.dumps(record,sort_keys=True))
paths=[package/n for n in ('TARGET_NAS_PARSE_RECEIPT.json','MTR_WOMD_S20261006_NAS.json','MTR_WOMD_S20261007_NAS.json','MTR_WOMD_S20261008_NAS.json','application_nas.json','registration_s20261006_nas.json','restart_s20261006_nas.json')]+[control/'serial_submission.json']
files=[]
for path in paths:
    raw=path.read_bytes();files.append({'name':path.name,'path':str(path),'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),'base64':base64.b64encode(raw).decode()})
print('CL829_CUDA_FILES',json.dumps(files,sort_keys=True))
CL829_CUDA_SUBMIT
echo CL829_SUBMIT15_DONE
set -euo pipefail
/usr/bin/python3 -I -S -B - <<'CL829_CUDA_VERIFY'
import base64,hashlib,json,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');work=root/'fr15'
out=root/'runs/cl829-mtr-womd-s20261006-a0015';deadline=time.monotonic()+700
def read(p):return json.loads(p.read_bytes()) if p.is_file() else None
def lastrow(p):
    with p.open('rb') as f:f.seek(max(0,p.stat().st_size-8192));return json.loads(f.read().splitlines()[-1])
while True:
    failure=read(work/'s20261006/exit.json')
    if failure:raise RuntimeError('Recovery child exited; preserve and inspect: '+json.dumps(failure))
    paths=list((out/'runs').glob('*/step_log_rank0.jsonl'))
    if len(paths)==1 and paths[0].stat().st_size:
        step=lastrow(paths[0])
        if step['batch_idx']>=7:
            assert step['epoch']==36 and step['global_step']>=66537,step
            break
    if time.monotonic()>deadline:raise TimeoutError('No qualified resumed progress yet; retain native job and inspect startup')
    time.sleep(20)
run=paths[0].parent;record=read(run/'run_record.json');launch=read(work/'s20261006/launch.json')
events=[json.loads(l) for l in (run/'run_events.jsonl').read_bytes().splitlines()]
old=read(root/'evo_nas_cuda_recovery14/MTR_WOMD_S20261006_NAS.json')
assert record['values']['entry_code_sha256']==old['fields']['entry_code_sha256']['value']
assert record['binding_config_sha256']=='62db9531ad516569962af558c6aa42f1116d3b300ee781918c9e359822ffefcb'
assert record['config_file_sha256']==launch['config_sha256']=='7bc4f6ad21d57e305317dc8b244b3f0d3edea09079d074a1ede40d55b333812b'
assert any(e.get('kind')=='rng_restored' and e['at_completed_epoch']==35 for e in events)
with paths[0].open('rb') as f:first=json.loads(f.readline())
assert first['epoch']==36 and first['global_step']==66535
proc=Path('/proc')/str(launch['pid']);fields=(proc/'stat').read_text().rsplit(')',1)[1].split()
assert fields[19]==str(launch['start_ticks'])
result={'observed_utc':datetime.now(timezone.utc).isoformat(),'launch':launch,'first_step':first,'last_step':step,
    'step_age_seconds':time.time()-paths[0].stat().st_mtime,'serial_launch':read(work/'serial_launch.json'),
    'serial_exit':read(work/'serial_exit.json'),'native_end':read(run/'run_end_record.json'),
    'all_entry_code_unchanged':True,'config_and_canonical_binding_equal':True,'native_process_state':fields[0],
    'process_io':(proc/'io').read_text(),'runtime_tmpdir':[v.decode().split('=',1)[1] for v in (proc/'environ').read_bytes().split(bytes([0])) if v.startswith(b'TMPDIR=')],'replica':record['values']['mtr']['replica'],
    'recovery_events':[e for e in events if e.get('kind') in ('parent_chain_verified','rng_restored') or e.get('kind','').startswith('nas_')],
    'later_seeds_launched':{str(seed):(work/('s'+str(seed))/'launch.json').is_file() for seed in (20261007,20261008)}}
print('CL829_CUDA_READBACK',json.dumps(result,sort_keys=True))
files=[]
for name,p in [('run_record.json',run/'run_record.json'),('serial_launch.json',work/'serial_launch.json')]:
    raw=p.read_bytes();files.append({'name':name,'path':str(p),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'base64':base64.b64encode(raw).decode()})
print('CL829_CUDA_RUNTIME_FILES',json.dumps(files,sort_keys=True))
CL829_CUDA_VERIFY
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
echo CL829_VERIFY15_END
