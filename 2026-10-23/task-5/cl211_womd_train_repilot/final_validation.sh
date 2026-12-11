nvidia-smi
set -eu
export CL211_RUN=full CL208_SHARD=00008 PYTHONHASHSEED=0 CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export MPLCONFIGDIR=/mnt/evo/thsxw/womd_train/cl211_logs/final_runtime/mpl XDG_CACHE_HOME=/mnt/evo/thsxw/womd_train/cl211_logs/final_runtime/cache TMPDIR=/mnt/evo/thsxw/womd_train/cl211_logs/final_runtime/tmp TORCH_HOME=/mnt/evo/thsxw/womd_train/cl211_logs/final_runtime/torch
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
cd /mnt/evo/thsxw/womd_train/cl211_logs/full_code
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import json,pathlib,hashlib,subprocess,shutil
from config_pilot import config
E,O,orig,values,old,cfg=config();l=pathlib.Path('/mnt/evo/thsxw/womd_train/cl211_logs');r=l.parent
v=json.loads((l/'full_reader_result.json').read_text())
for diff in v['configuration_differences']: values[diff['key']]=diff['after']
cfg=E.resolve_model_config(type('Runtime',(),{'OmegaConf':O}),values)
a,b=O.to_container(old,resolve=True),O.to_container(cfg,resolve=True)
assert set(a)==set(b)
diffs=[dict(key=k,before=a[k],after=b[k]) for k in a if a[k]!=b[k]]
assert all(x['key'] in {'cache_path','train_data_path','max_data_num','starting_frame','exp_name'} for x in diffs)
assert b['only_train_on_ego'] is False and b['past_len']==21 and b['future_len']==60
lines=(l/'archive_destination_verify.log').read_text().splitlines()
assert len(lines)==35777 and all(x.endswith(': OK') for x in lines)
result=dict(status='PASS',resolved_differences=diffs,archive_verified_files=len(lines),deleted_roots_absent=all(not (r/n).exists() for n in ['pilot','cache_v1','converted_v1','repilot_b']),stage1_source_absent=not pathlib.Path('/mnt/evo/thsxw/womd_probe/stage1').exists(),preserved_roots_present=all((r/n).is_dir() for n in ['raw','cache_v2','converted_v2','repilot_a']),script_sha256={str(p.relative_to(l)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (l/'full_code').iterdir() if p.is_file()},df=subprocess.check_output(['df','-B1','/mnt/evo'],text=True),free_bytes=shutil.disk_usage('/mnt/evo').free)
(l/'final_validation.json').write_text(json.dumps(result,indent=2));print('FINAL_VALIDATION '+json.dumps(result))
PY
