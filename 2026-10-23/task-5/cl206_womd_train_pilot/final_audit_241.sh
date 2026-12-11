nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
date -Iseconds
python3 -B - <<'PY'
import pathlib,hashlib,json,shutil,subprocess
p=pathlib.Path('/mnt/evo/thsxw/womd_train/pilot')
names=['verify_raw.py','TRAIN_SHARDS_v1.txt','config_pilot.py','write_native_pilot.py','convert_training_pilot.py','cl133_guard.py','writer_bindings.json','run_pilot_241.sh','raw_verification.json','config_audit.json','pilot_result.json','pipeline_exit.json']
hashes={n:hashlib.sha256((p/n).read_bytes()).hexdigest() for n in names}
site=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages')
probe=[]
for f in [site/'urllib3/util/connection.py',site/'requests/packages/urllib3/util/connection.py']:
    if f.exists():
        lines=f.read_text().splitlines()
        for i,l in enumerate(lines):
            if 'sock.bind(("::1", 0))' in l or "sock.bind(('::1', 0))" in l:
                probe.append(dict(path=str(f),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),lines=[dict(line=j+1,text=lines[j]) for j in range(max(0,i-6),min(len(lines),i+8))]))
proc=subprocess.run(['ps','-p','1847919,1949398','-o','pid=,stat=,args='],capture_output=True,text=True)
print('FINAL_AUDIT_JSON',json.dumps(dict(deployed_file_sha256=hashes,free_bytes=shutil.disk_usage('/mnt/evo').free,task_pid_check=proc.stdout.strip(),task_pid_ps_rc=proc.returncode,ipv6_probe_source=probe),ensure_ascii=True))
PY
df -B1 /mnt/evo
