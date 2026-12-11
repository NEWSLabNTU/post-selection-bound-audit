nvidia-smi -i 1 --query-gpu=uuid,memory.used,utilization.gpu --format=csv || exit $?
python3 -I -S -B - <<'PY'
from pathlib import Path
import json,hashlib,os
from datetime import datetime,timezone
root=Path('/tmp3/thsxw_mtr_formal')
name='cl829-mtr-nuplan-s20261006-a0001'
job=root/'control/cl829-mtr-nuplan-s20261006'/('runner-'+name)
out=root/'runs'/name
nas=Path('/home/thsxw/labdrive_home/mtr_formal/nuplan/20261006')
s={'time':datetime.now(timezone.utc).isoformat(),'attempt':name,'output_exists':out.is_dir()}
def tail(p,limit):
 with p.open('rb') as f:
  f.seek(max(0,os.fstat(f.fileno()).st_size-limit))
  return f.read().decode('utf8','replace')
for n in ('runner','training','admission','terminal'):
 p=job/(n+'.json')
 if p.is_file(): s[n]=json.loads(p.read_bytes())
for n in ('runner','training'):
 if n not in s: continue
 fact=s[n]; proc=Path('/proc',str(fact['pid']))
 try:
  st=(proc/'stat').read_text().rsplit(')',1)[1].split()
  s[n+'_live']=(st[0]!='Z' and st[19]==fact['start_ticks'] and Path('/proc/sys/kernel/random/boot_id').read_text().strip()==fact['boot_id'])
  s[n+'_proc_io']=(proc/'io').read_text().splitlines()[:1]
 except FileNotFoundError: s[n+'_live']=False
for p in out.glob('runs/*/step_log_rank0.jsonl'):
 with p.open('rb') as f: s['first_step']=json.loads(f.readline())
 lines=tail(p,8192).splitlines()
 for line in reversed(lines):
  try: s['last_step']=json.loads(line);break
  except ValueError: pass
for p in out.glob('runs/*/run_end_record.json'): s['end_record']=json.loads(p.read_bytes())
p=out/'RUN_LINEAGE.jsonl'
s['completed']=[]
if p.is_file():
 for line in p.read_bytes().splitlines():
  try: row=json.loads(line)
  except ValueError: continue
  if row.get('kind')!='checkpoint_complete': continue
  src=Path(row['checkpoint_path']); dst=nas/(src.name+'.replica')
  files=[Path(str(src)+'.tensor_digests.json'),Path(str(dst)+'.tensor_digests.json')]
  facts=[]
  for f in files:
   if f.is_file():
    b=f.read_bytes(); facts.append({'path':str(f),'sha256':hashlib.sha256(b).hexdigest()})
  s['completed'].append({'lineage_row':row,'epoch':row['epoch'],'global_step':row['global_step'],'source':str(src),'source_sha256':row['checkpoint_sha256'],'replica':str(dst),'replica_exists':dst.is_file(),'receipts':facts})
 s['lineage_sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
for n in ('stdout','stderr','runner'):
 p=job/(n+'.log')
 if p.exists(): s[n+'_tail']=tail(p,1600)
print('OBS '+json.dumps(s,ensure_ascii=True))
PY
