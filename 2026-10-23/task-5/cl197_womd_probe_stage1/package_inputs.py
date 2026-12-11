"""Build an auditable, exclusive-create remote deployment script; local CL197 writes only."""
import ast,base64,hashlib
from pathlib import Path
here=Path(__file__).resolve().parent
src=here/'prepare_inputs.py'
data=src.read_bytes();ast.parse(data)
h=hashlib.sha256(data).hexdigest()
script="""nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
python3 -B - <<'DEPLOY'
import base64,pathlib,hashlib,shutil,datetime
p=pathlib.Path('/mnt/evo/thsxw/womd_probe/stage1')
assert shutil.disk_usage('/mnt/evo').free>=50_000_000_000,'STOP: insufficient disk'
p.mkdir(exist_ok=False)
(p/'code').mkdir()
data=base64.b64decode('PAYLOAD')
assert hashlib.sha256(data).hexdigest()=='DIGEST'
with (p/'code/prepare_inputs.py').open('xb') as f:f.write(data)
with (p/'RUN_STATE.md').open('x') as f:
    f.write('# CL197 run state\\n\\nInput generation: shared CPU process; no GPU allocation.\\n')
    f.write('Deployment time: '+datetime.datetime.now().astimezone().isoformat()+'\\n')
DEPLOY
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export MPLCONFIGDIR=/mnt/evo/thsxw/womd_probe/stage1/mpl
setsid nohup nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /mnt/evo/thsxw/womd_probe/stage1/code/prepare_inputs.py > /mnt/evo/thsxw/womd_probe/stage1/inputs.log 2>&1 < /dev/null &
pid=$!
printf '\\nInput PID: %s; launch time: %s\\n' "$pid" "$(date -Iseconds)" >> /mnt/evo/thsxw/womd_probe/stage1/RUN_STATE.md
printf 'INPUT_PID=%s\\n' "$pid"
""".replace('PAYLOAD',base64.b64encode(data).decode()).replace('DIGEST',h)
with (here/'deploy_inputs_241.sh').open('x',encoding='utf-8',newline='\n') as f:f.write(script)
print('prepare_inputs.py SHA256',h)
