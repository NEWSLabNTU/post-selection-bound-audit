nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
date -Iseconds
python3 -B - <<'PY'
import pathlib,json,hashlib,shutil,re
p=pathlib.Path('/mnt/evo/thsxw/womd_train/pilot')
names=['raw_verification.json','config_audit.json','conversion_guard.json','converted/00008/conversion_stats.json','pilot_result.json','writer_stop.json','pipeline_exit.json','nuplan_values.json','womd_values.json','nuplan_resolved.json','womd_resolved.json','womd_values_bound_to_cache.json','preprocess_exceptions_aggregate.json']
for name in names:
    f=p/name
    if f.exists():
        b=f.read_bytes(); value=json.loads(b)
        print('AGGREGATE_JSON',json.dumps(dict(name=name,sha256=hashlib.sha256(b).hexdigest(),value=value),ensure_ascii=True))
check=p/'raw_sha256_check.txt'
if check.exists():
    lines=check.read_text().splitlines()
    print('RAW_CHECK_COUNTS',json.dumps(dict(lines=len(lines),ok=sum(l.endswith(': OK') for l in lines),failed=sum('FAILED' in l for l in lines))))
f=p/'pipeline.out'
if f.exists():
    lines=f.read_text(errors='replace').splitlines()
    kept=[l for l in lines if re.fullmatch(r'\d+/\d+ data processed',l) or l.startswith(('CONFIG_AUDIT_PASS','PILOT_PASS'))]
    print('PROGRESS',json.dumps(kept[-4:]))
f=p/'pipeline.err'
if (p/'pipeline_exit.json').exists() and f.exists():
    print('PIPELINE_STDERR_TAIL',json.dumps(f.read_text(errors='replace').splitlines()[-35:],ensure_ascii=True))
f=p/'raw_verify.err'
if f.exists() and f.stat().st_size:
    print('RAW_VERIFY_STDERR',json.dumps(f.read_text(errors='replace').splitlines()[-20:],ensure_ascii=True))
def size(d): return sum(f.stat().st_size for f in d.rglob('*') if f.is_file()) if d.exists() else 0
summary=dict(free_bytes=shutil.disk_usage('/mnt/evo').free,pilot_total_logical_bytes=size(p),converted_total_bytes=size(p/'converted/00008'),cache_total_bytes=size(p/'cache'),native_work_bytes=size(p/'native_work'),runtime_bytes=size(p/'runtime'))
summary['other_pilot_bytes']=summary['pilot_total_logical_bytes']-summary['converted_total_bytes']-summary['cache_total_bytes']
print('STORAGE_JSON',json.dumps(summary))
PY
df -B1 /mnt/evo
