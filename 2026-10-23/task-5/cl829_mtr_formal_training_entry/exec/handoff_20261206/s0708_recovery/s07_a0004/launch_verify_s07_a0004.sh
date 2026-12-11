set -euo pipefail
umask 077
/usr/bin/python3 -I -S -B - <<'CL829_S0708_SUBMIT'
import hashlib,json,os,subprocess
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');package=root/'evo_nas_s07_a0004';control=root/'nas_s07_a0004'
receipt=package/'TARGET_NAS_PARSE_RECEIPT.json';receipt_sha='e0387e78f740a1e0f49ca3dfe9f806b8f02be2ccee5aa5bae2fe1d10f317b551'
assert hashlib.sha256(receipt.read_bytes()).hexdigest()==receipt_sha
assert json.loads((root/'f703'/'s20261007'/'exit.json').read_bytes())['exit_code']!=0
assert not (root/'f704').exists()
script=control/'run_seeds_s07_a0004.py'
assert hashlib.sha256(script.read_bytes()).hexdigest()=='dedbee5e1c05e4a9173247e67de3d06af69d75e77c4fa9ecee974c2e27a5ff54'
assert not (control/'serial_submission.json').exists()
watched=[str(root/n) for n in ['evo_nas_s07_a0003/entry_evo/train_entry.py', 'evo_nas_s07_a0004/entry_evo/train_entry.py', 'nas_s07_a0003/run_seeds_s07_a0003.py', 'nas_s07_a0004/run_seeds_s07_a0004.py']]
found=[]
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
record={'observed_utc':datetime.now(timezone.utc).isoformat(),'pid':process.pid,'script':str(script),'script_sha256':'dedbee5e1c05e4a9173247e67de3d06af69d75e77c4fa9ecee974c2e27a5ff54','parse_receipt_sha256':receipt_sha,'scope':'seed-07/08 recovery s07_a0004 under the user standing rule of 2026-12-07 19:4x'}
with (control/'serial_submission.json').open('x') as f:json.dump(record,f,indent=2,sort_keys=True)
print('CL829_S0708_SUBMITTED',json.dumps(record,sort_keys=True))
CL829_S0708_SUBMIT
echo CL829_S0708_SUBMIT_DONE
/usr/bin/python3 -I -S -B - <<'CL829_S0708_VERIFY'
import json,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');work=root/'f704';seeddir='s20261007'
out=root/'runs'/'cl829-mtr-womd-s20261007-a0004';deadline=time.monotonic()+1200
def read(p):return json.loads(p.read_bytes()) if p.is_file() else None
def lastrow(p):
    with p.open('rb') as f:f.seek(max(0,p.stat().st_size-8192));return json.loads(f.read().splitlines()[-1])
while True:
    failure=read(work/seeddir/'exit.json')
    if failure:raise RuntimeError('Recovery child exited; preserve and inspect: '+json.dumps(failure))
    if read(work/'serial_exit.json'):raise RuntimeError('Driver ended: '+json.dumps(read(work/'serial_exit.json')))
    paths=list((out/'runs').glob('*/step_log_rank0.jsonl')) if (out/'runs').is_dir() else []
    if len(paths)==1 and paths[0].stat().st_size:
        step=lastrow(paths[0])
        if step['batch_idx']>=7:
            assert step['epoch']==21 and step['global_step']>=38020,step
            break
    if time.monotonic()>deadline:raise TimeoutError('No qualified progress yet (the driver may still wait for GPU memory); retain and inspect')
    time.sleep(20)
run=paths[0].parent;record=read(run/'run_record.json');launch=read(work/seeddir/'launch.json')
events=[json.loads(l) for l in (run/'run_events.jsonl').read_bytes().splitlines()]
assert record['binding_config_sha256']=='e104b3bcb40aa26bef228fe66c9a9387c36f132ffa7e538a8317e51b7db19241'
assert record['config_file_sha256']==launch['config_sha256']=='7365156ae09c2ace309ed06e3b3b6e957e6b8687c7afbc53d22a43e5b58cb622'
rng=20
assert rng is None or any(e.get('kind')=='rng_restored' and e['at_completed_epoch']==rng for e in events)
with paths[0].open('rb') as f:first=json.loads(f.readline())
assert first['epoch']==21 and first['global_step']==38020,first
proc=Path('/proc')/str(launch['pid']);fields=(proc/'stat').read_text().rsplit(')',1)[1].split()
assert fields[19]==str(launch['start_ticks'])
result={'observed_utc':datetime.now(timezone.utc).isoformat(),'launch':launch,'first_step':first,'last_step':step,
    'step_age_seconds':time.time()-paths[0].stat().st_mtime,'serial_launch':read(work/'serial_launch.json'),
    'admission':read(work/seeddir/'admission.json'),'serial_exit':read(work/'serial_exit.json'),'native_end':read(run/'run_end_record.json'),
    'binding_config_sha256_equal':True,'config_sha256_equal':True,'native_process_state':fields[0],
    'process_io':(proc/'io').read_text(),'replica':record['values']['mtr']['replica'],
    'recovery_events':[e for e in events if e.get('kind') in ('parent_chain_verified','rng_restored') or e.get('kind','').startswith('nas_')],
    'later_seeds_launched':{str(s):(work/('s'+str(s))/'launch.json').is_file() for s in []}}
print('CL829_CUDA_READBACK',json.dumps(result,sort_keys=True))
CL829_S0708_VERIFY
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
echo CL829_S0708_VERIFY_END
