set -euo pipefail
date -Iseconds
/usr/bin/python3 -I -S -B - <<'CL829_FAILURE'
import base64,hashlib,json,os,subprocess
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
work=root/'formal_training_evo_20261202/s20261006'
run=root/'runs/cl829-mtr-womd-s20261006-a0002/runs/ce4b35368e6840d9924353fbc17e76af'
record=json.loads((run/'run_record.json').read_bytes())
assert record['run_identity']=='cl829-mtr-womd-s20261006-a0002'
files={'stderr.txt':work/'stderr.txt','exit.json':work/'exit.json','run_events.jsonl':run/'run_events.jsonl'}
repo=Path(record['values']['unitraj_root'])
for name in ('unitraj/datasets/MTR_dataset.py','unitraj/datasets/base_dataset.py'):
    path=repo/name
    assert hashlib.sha256(path.read_bytes()).hexdigest()==record['values']['bound_source_sha256'][name]
    files['upstream/'+Path(name).name]=path
bundle={}
for name,path in files.items():
    raw=path.read_bytes()
    bundle[name]={'path':str(path),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'base64':base64.b64encode(raw).decode('ascii')}
inventory=[]
for path in sorted(run.rglob('*')):
    if path.is_file():inventory.append({'path':str(path),'bytes':path.stat().st_size})
samples={}
for name in ('step_log_rank0.jsonl','timing_rank0.jsonl'):
    path=run/name;raw=path.read_bytes();lines=raw.splitlines()
    samples[name]={'path':str(path),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'rows':len(lines),'first':json.loads(lines[0]) if lines else None,'last':json.loads(lines[-1]) if lines else None}
kernel=subprocess.run(['dmesg','--ctime'],capture_output=True,text=True)
hits=[line for line in kernel.stdout.splitlines() if any(word in line.lower() for word in ('out of memory','oom-kill','killed process','3150099'))]
requests=root/'control/cl829-mtr-womd-s20261006/requests'
acks=requests.parent/'acks'
result={'observed_utc':datetime.now(timezone.utc).isoformat(),'files':bundle,'run_dir':str(run),'run_file_inventory':inventory,'checkpoint_files':[item for item in inventory if Path(item['path']).suffix in ('.pt','.ckpt','.safetensors')],'step_samples':samples,'request_files':[str(p) for p in sorted(requests.glob('*')) if p.is_file()],'ack_files':[str(p) for p in sorted(acks.glob('*')) if p.is_file()],'meminfo':Path('/proc/meminfo').read_text(),'oom_kill_vmstat':[line for line in Path('/proc/vmstat').read_text().splitlines() if line.startswith('oom_kill ')],'kernel_read':{'returncode':kernel.returncode,'stderr':kernel.stderr,'matching_tail':hits[-20:]},'load_num_workers':record['values']['load_num_workers'],'unitraj_root':str(repo)}
print('CL829_FAILURE_BUNDLE',json.dumps(result,sort_keys=True))
CL829_FAILURE
