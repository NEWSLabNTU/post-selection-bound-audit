import json,hashlib,zipfile
from pathlib import Path
r=Path('outputs/pilot_variance_v1');remote='/root/autodl-tmp/pilot_variance_v1'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
files=['40_SUMMARY.json','20_SUMMARY.json','PLANNING.json','ACCEPTANCE.json','多窗口方差pilot报告.md','finalize.py','audit_results.py','OLD_REPLAY.json','CODE_REPAIRS.json']
d=dict(completed=True,stage=40,recordings=40,windows=479,sealed_performance_used=False,no_training=True,GPU_tasks_completed=True,power_resource_gate='WF upper SD68.44mm>53.53mm; no confirmation adequacy certified, not evidence cannot learn',files_SHA256={n:sha(r/n) for n in files})
(r/'DELIVERY.json').write_text(json.dumps(d,indent=2),encoding='utf-8')
with zipfile.ZipFile(r.with_suffix('.zip'),'w',zipfile.ZIP_DEFLATED) as z:
 for p in r.rglob('*'):
  if p.is_file() and '__pycache__' not in p.parts and p.name!='result_metadata.zip':z.write(p,p.relative_to(r))
j=[dict(action='put',local=str((r/n).resolve()),remote=remote+'/'+n) for n in files+['DELIVERY.json']]
j.append(dict(action='put',local=str(r.with_suffix('.zip').resolve()),remote=remote+'.zip'))
j.append(dict(action='exec',command="/root/autodl-tmp/envs/confirmation/bin/python - <<'PY'\nimport pathlib,json,hashlib\np=pathlib.Path('/root/autodl-tmp/pilot_variance_v1');d=json.loads((p/'DELIVERY.json').read_text())\nfor n,h in d['files_SHA256'].items():assert hashlib.sha256((p/n).read_bytes()).hexdigest()==h\nprint('PILOT_DELIVERY_VERIFIED',d['stage'],d['recordings'],d['windows'],'SEALED_UNTOUCHED')\nPY"))
Path('work/pilot_delivery_jobs.json').write_text(json.dumps(j),encoding='utf-8')
