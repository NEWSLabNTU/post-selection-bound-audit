nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
date -Iseconds
python3 -B - <<'PY'
import pathlib,json,hashlib,shutil,subprocess
root=pathlib.Path('/mnt/evo/thsxw/womd_train')
p=root/'cl208_logs/shards/00008'
paths={name:p/name for name in ['config_audit.json','pilot_result.json','writer_stop.json','determinism_00008.json','pipeline_exit.json','conversion_guard.json']}
paths['conversion_stats.json']=root/'converted_v1/00008/conversion_stats.json'
for name,f in paths.items():
    if f.exists():
        b=f.read_bytes();print('AGGREGATE_JSON',json.dumps(dict(name=name,remote_sha256=hashlib.sha256(b).hexdigest(),value=json.loads(b)),ensure_ascii=True))
if (p/'pipeline_exit.json').exists() and not (p/'determinism_00008.json').exists():
    print('ERROR_TAIL',json.dumps((p/'pipeline.err').read_text(errors='replace').splitlines()[-30:],ensure_ascii=True))
def total(d):return sum(f.stat().st_size for f in d.rglob('*') if f.is_file())
process=subprocess.run(['ps','-p','2471019','-o','pid=,stat=,args='],capture_output=True,text=True)
storage=dict(free_bytes=shutil.disk_usage('/mnt/evo').free,cache_bytes=total(root/'cache_v1'),converted_bytes=total(root/'converted_v1'),logs_bytes=total(root/'cl208_logs'),cache_roots=sorted(f.name for f in (root/'cache_v1').iterdir()),done_count=sum(1 for f in (root/'cache_v1').glob('*/DONE.json')),task_pid=process.stdout.strip(),task_pid_ps_rc=process.returncode)
print('STORAGE_JSON',json.dumps(storage))
PY
df -B1 /mnt/evo
