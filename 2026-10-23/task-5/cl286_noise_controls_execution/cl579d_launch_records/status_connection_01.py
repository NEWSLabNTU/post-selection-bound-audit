"""Read existing local connection evidence only; no SSH or process actions."""
from pathlib import Path
import json,time,datetime,hashlib
C=Path(__file__).resolve().parent;R=C/'records';T=C.parent/'p14nc579a_r2c_01/task/truth_run_01'
folders=sorted((T/'connections').glob('*'),key=lambda p:p.stat().st_mtime)[-4:]
rows=[]
for p in folders:
 files=[]
 for f in sorted(p.iterdir()):
  if f.is_file() and (f.name.endswith('.exit.json') or f.name=='connection_failure.json' or f.name.endswith('.stderr.txt')):
   files.append(dict(path=str(f),text=f.read_text(encoding='utf-8',errors='replace')[-4000:]))
 rows.append(dict(folder=str(p),modified=datetime.datetime.fromtimestamp(p.stat().st_mtime,datetime.timezone(datetime.timedelta(hours=8))).isoformat(),files=files))
result=dict(observed_at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),connections=rows,script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
with (R/('connection_status_'+str(time.time_ns())+'.json')).open('x',encoding='utf-8') as f:json.dump(result,f,indent=2)
print(json.dumps(result))
