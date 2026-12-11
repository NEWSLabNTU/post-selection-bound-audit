import ast,base64,hashlib,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
files={name:(HERE/name).read_bytes() for name in ['prepare_inputs_supp03.py','input_exclusion.py']}
for name,data in files.items():ast.parse(data,filename=name)
payload={name:base64.b64encode(data).decode() for name,data in files.items()}
bindings={name:hashlib.sha256(data).hexdigest() for name,data in files.items()}
script="""nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
python3 -B - <<'DEPLOY'
import base64,pathlib,hashlib,json,shutil,datetime
p=pathlib.Path('/mnt/evo/thsxw/womd_probe/stage1')
assert not pathlib.Path('/proc/1581847').exists(),'Prior input process is still present'
assert shutil.disk_usage('/mnt/evo').free>=50_000_000_000
assert sorted(q.name for q in p.glob('STOP_*'))==['STOP_inputs_shared']
assert hashlib.sha256((p/'STOP_inputs_shared').read_bytes()).hexdigest()=='5743f30b6319e239d0382b2853d1550f67073c2d5cfff4a65b244b011cbec82e'
payload=json.loads(base64.b64decode('PAYLOAD'))
bindings=json.loads(base64.b64decode('BINDINGS'))
for name,encoded in payload.items():
    data=base64.b64decode(encoded);assert hashlib.sha256(data).hexdigest()==bindings[name]
    with (p/'code'/name).open('xb') as f:f.write(data)
archive=p/'stop02_archive';archive.mkdir()
(p/'STOP_inputs_shared').rename(archive/'STOP_inputs_shared')
record=dict(kind='retrospective',time=datetime.datetime.now().astimezone().isoformat(),
    original_start='2026-11-14T23:58:35+08:00',original_end='2026-11-14T23:59:25+08:00',
    pid=1581847,deserialized_scenarios=485,purpose='生成输入；反序列化后立即清除未来帧',
    file_set='converted_file references for original stage0/windows.jsonl indices 0..484',note='事后补记，补充03')
with (p/'INPUT_PROCESS_ACCESS.jsonl').open('x') as f:f.write(json.dumps(record,ensure_ascii=False)+'\\n')
with (p/'RUN_STATE.md').open('a') as f:
    f.write('\\nSupplement03: resume from original window index 484; exact empty-mask IndexError exclusion only; maximum59.\\n')
    f.write('Disk preflight: stage1 allocated370839552B, cache/484765833.520661157B, projected cache4559772782.016529B, two full ledgers36644796892B, projected remaining149165836725.98346B. Retain original full format.\\n')
DEPLOY
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export MPLCONFIGDIR=/mnt/evo/thsxw/womd_probe/stage1/mpl
setsid nohup nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /mnt/evo/thsxw/womd_probe/stage1/code/prepare_inputs_supp03.py > /mnt/evo/thsxw/womd_probe/stage1/inputs_supp03.log 2>&1 < /dev/null &
pid=$!
printf '\\nSupplement03 input PID: %s; launch time: %s\\n' "$pid" "$(date -Iseconds)" >> /mnt/evo/thsxw/womd_probe/stage1/RUN_STATE.md
printf 'INPUT_SUPP03_PID=%s\\n' "$pid"
""".replace('PAYLOAD',base64.b64encode(json.dumps(payload).encode()).decode()).replace('BINDINGS',base64.b64encode(json.dumps(bindings).encode()).decode())
with (HERE/'deploy_inputs_supp03_241.sh').open('x',encoding='utf-8',newline='\n') as f:f.write(script)
print(json.dumps(bindings))
