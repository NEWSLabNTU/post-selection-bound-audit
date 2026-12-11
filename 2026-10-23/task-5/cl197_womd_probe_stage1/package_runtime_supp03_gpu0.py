"""Freeze the remaining wrappers and unchanged bound numerical modules for server execution."""
import ast,base64,hashlib,json
from pathlib import Path
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent
files={name:HERE/name for name in ['cl197_runtime.py','seed_worker.py','score_and_analyze.py','statistics_core.py']}
files.update({
    'cl152_desc.py':ROOT/'cl152_seed2_oracle_descriptives/cl152_desc.py',
    'cl155_posthoc.py':ROOT/'cl155_seed2_posthoc_analyses/cl155_posthoc.py',
    'cl172_analysis.py':ROOT/'cl172_additivity_and_cheap_estimators/cl172_analysis.py',
    'cl172_sampler.py':ROOT/'cl172_additivity_and_cheap_estimators/cl172_sampler.py',
    'scorer/ego_scorer.py':ROOT/'cl100_f3_scorer/ego_scorer.py',
    'scorer/reference_predictors.py':ROOT/'cl100_f3_scorer/reference_predictors.py',
})
payload={};manifest={}
for name,p in files.items():
    data=p.read_bytes();ast.parse(data,filename=name)
    manifest[name]=hashlib.sha256(data).hexdigest();payload[name]=base64.b64encode(data).decode()
with (HERE/'RUNTIME_BINDINGS_SUPP03_GPU0.json').open('x',encoding='utf-8') as f:json.dump(manifest,f,indent=2)
script="""nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
python3 -B - <<'DEPLOY'
import base64,hashlib,json,pathlib,shutil
root=pathlib.Path('/mnt/evo/thsxw/womd_probe/stage1')
assert not list(root.glob('STOP_*')),'STOP: existing stop marker'
assert (root/'DONE_inputs_shared').exists(),'STOP: inputs not done'
assert shutil.disk_usage('/mnt/evo').free>=50_000_000_000,'STOP: insufficient disk'
payload=json.loads(base64.b64decode('PAYLOAD'))
manifest=json.loads(base64.b64decode('MANIFEST'))
for name,encoded in payload.items():
    data=base64.b64decode(encoded)
    assert hashlib.sha256(data).hexdigest()==manifest[name]
    p=root/'code'/name;p.parent.mkdir(exist_ok=True)
    with p.open('xb') as f:f.write(data)
with (root/'RUNTIME_BINDINGS.json').open('x') as f:json.dump(manifest,f,indent=2)
print('RUNTIME_DEPLOYED',len(manifest))
DEPLOY
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export MPLCONFIGDIR=/mnt/evo/thsxw/womd_probe/stage1/mpl
setsid nohup nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /mnt/evo/thsxw/womd_probe/stage1/code/cl197_runtime.py > /mnt/evo/thsxw/womd_probe/stage1/controller.log 2>&1 < /dev/null &
pid=$!
printf 'CONTROLLER_PID=%s\\n' "$pid"
""".replace('PAYLOAD',base64.b64encode(json.dumps(payload).encode()).decode()).replace('MANIFEST',base64.b64encode(json.dumps(manifest).encode()).decode())
with (HERE/'deploy_runtime_supp03_gpu0_241.sh').open('x',encoding='utf-8',newline='\n') as f:f.write(script)
print(json.dumps(manifest,indent=2))
