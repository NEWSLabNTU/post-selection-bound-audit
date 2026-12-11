nvidia-smi
python3 - <<'PY'
import pathlib,json,datetime,time
R=pathlib.Path('/home/thsxw/womd_training/cl213/restart_v2')
for seed in (20261006,20261007):
 name='womd-s%d-v2'%seed;d=R/name;p=next((d/'runtime'/name).glob('runs/*/step_log_rank0.jsonl'))
 with p.open('rb') as f:f.seek(max(0,p.stat().st_size-8192));rows=f.read().splitlines()
 last=json.loads(rows[-1]);print('ETA_STATUS',json.dumps(dict(seed=seed,at=datetime.datetime.now().astimezone().isoformat(),timestamp=time.time(),epoch=last['epoch'],global_step=last['global_step'],batch_idx=last['batch_idx'])))
PY
