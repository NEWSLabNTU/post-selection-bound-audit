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
