nvidia-smi
set -eu
python3 - <<'PY'
import pathlib,json,datetime
B=pathlib.Path('/home/thsxw/womd_training/cl213');R=B/'restart_v2'
r=dict(at=datetime.datetime.now().astimezone().isoformat())
for name in ['orchestration','stop_exit_observations','stop_gpu','void_directories','restart_STOP','short_pipeline_terminal','short_repeat_result','formal_initial_launches','formal_schedule_stop']:
 p=R/(name+'.json');r[name]=json.loads(p.read_text()) if p.exists() else None
r['short']={}
for name in ('short_a','short_b'):
 d=R/name;r['short'][name]={}
 for key in ('launch','exit'):
  p=d/(key+'.json');r['short'][name][key]=json.loads(p.read_text()) if p.exists() else None
r['old_terminals']={}
for seed in (20261006,20261007):
 name='womd-s%d-v1'%seed;d=B/name;d=d if d.exists() else B/(name+'_VOID_data_order_seed');p=d/'job/terminal.json';r['old_terminals'][str(seed)]=json.loads(p.read_text()) if p.exists() else None
print('RESTART_STATUS '+json.dumps(r))
PY
python3 - <<'PY'
import pathlib,json,time,datetime
B=pathlib.Path('/home/thsxw/womd_training/cl213')
for seed in (20261006,20261007):
 name='womd-s%d-v1'%seed;d=B/name;d=d if d.exists() else B/(name+'_VOID_data_order_seed')
 files=list((d/'runtime'/name).glob('runs/*/step_log_rank0.jsonl'))
 if not files:continue
 with files[0].open('rb') as f:
  f.seek(max(0,files[0].stat().st_size-16384));lines=f.read().splitlines()
 last=json.loads(lines[-1]);print('STOP_PROGRESS',json.dumps(dict(seed=seed,at=datetime.datetime.now().astimezone().isoformat(),modified=time.ctime(files[0].stat().st_mtime),last={k:v for k,v in last.items() if k in ['epoch','global_step','batch_idx','time','timestamp','elapsed_seconds','wall_time']},keys=list(last))))
PY
