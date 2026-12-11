#!/usr/bin/env python3
"""Low-cost read-only snapshot for the authorized v0.27 run."""
import json,os,sqlite3,subprocess,time
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1');R=P/'runtime/task_D_train_s02_continuation_v0_27';L=P/'runtime/task_D_train_s02_continuation_v0_27_launch'
gpu=subprocess.run(['nvidia-smi','--query-gpu=timestamp,utilization.gpu,memory.used','--format=csv,noheader'],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30)
def process(pid):
 try:
  root=Path('/proc')/str(pid);raw=(root/'stat').read_text();fields=raw.rsplit(')',1)[1].split()
  return {'exists':True,'pid':pid,'ppid':int(fields[1]),'sid':int(fields[3]),'tty_nr':int(fields[4]),'start_ticks':int(fields[19]),
   'cmdline':[x.decode(errors='replace') for x in (root/'cmdline').read_bytes().split(b'\0') if x]}
 except FileNotFoundError:return {'exists':False,'pid':pid}
launch=json.loads((L/'launch.json').read_text());out={'unix_ns':time.time_ns(),'gpu':gpu.stdout.strip(),'controller':process(launch['controller_pid']),'supervisor':process(launch['supervisor_pid'])}
out['controller_logs']={p.name:{'size':p.stat().st_size,'mtime_ns':p.stat().st_mtime_ns} for p in (L/'controller.stdout',L/'controller.stderr')}
out['exit']=json.loads((L/'exit.json').read_text()) if (L/'exit.json').is_file() else None
out['top_level']=[p.name for p in R.iterdir()] if R.is_dir() else []
b=R/'train-s02-batch-0002';out['batch2']={'exists':b.is_dir()}
if b.is_dir():
 out['batch2']['files']={p.name:{'size':p.stat().st_size,'mtime_ns':p.stat().st_mtime_ns} for p in b.iterdir() if p.is_file()}
 scenes=b/'scenes';out['batch2']['recording_dirs']=len(list((scenes/'recordings').iterdir())) if (scenes/'recordings').is_dir() else 0
 out['batch2']['scenario_files']=sum(1 for p in scenes.rglob('sd_nuplan_v1.1_*.pkl')) if scenes.is_dir() else 0
 out['batch2']['accepted']=(b/'ACCEPTED_BATCH.json').is_file();out['batch2']['failed']=(R/'FAILED.json').is_file()
 for name in ('dispatch.launch.json','dispatch.exit.json','autobot.result.json','autobot.launch.json','e_native.launch.json','e_native.exit.json','ACCEPTED_BATCH.json'):
  p=b/name
  if p.is_file():out['batch2'][name]=json.loads(p.read_text())
db=P/'runtime/cross_stage_scheduler_v1/cross_stage_ledger.sqlite3';c=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True);c.row_factory=sqlite3.Row;c.execute('PRAGMA query_only=ON')
try:out['unsettled']=[dict(r) for r in c.execute("SELECT * FROM reservations WHERE state IN ('ACTIVE','HELD') ORDER BY rowid")]
finally:c.close()
u=os.statvfs(P);out['free_bytes']=u.f_bavail*u.f_frsize
print(json.dumps(out,sort_keys=True))
