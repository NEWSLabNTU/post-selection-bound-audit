"""Read only the 15 pilot ScenarioNet summary files and aggregate time-grid metadata."""
import base64,json,shlex,subprocess,sys
remote=r'''
import json, pathlib, re, numpy as np
from scenarionet.common_utils import read_dataset_summary
root=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/cache/gate_s_pilot_v0_1/published')
out=[]
for rec in sorted(p for p in root.iterdir() if p.is_dir()):
 summary,names,mapping=read_dataset_summary(str(rec))
 lengths={}; types={}; unknown=0; bad_dt=0; spans={}
 for name in names:
  x=summary[name]; ts=x.get('ts',[])
  if isinstance(ts,str): ts=np.fromstring(ts.strip('[]'),sep=' ')
  else: ts=np.asarray(ts)
  n=int(ts.size); lengths[str(n)]=lengths.get(str(n),0)+1
  span=None if n==0 else float(ts[-1]-ts[0]); spans[str(round(span,6))]=spans.get(str(round(span,6)),0)+1
  if n>1 and not np.allclose(np.diff(ts),0.1,rtol=0,atol=1e-7): bad_dt+=1
  typ=x.get('scenario_type'); unknown+=int(typ is None or str(typ).lower() in {'unknown','none',''}); types[str(typ)]=types.get(str(typ),0)+1
 out.append({'recording_id':rec.name,'scenarios':len(names),'length_counts':lengths,'span_seconds_counts':spans,'non_0p1_dt':bad_dt,'unknown_type':unknown,'scenario_type_counts':types})
print(json.dumps(out,sort_keys=True))
'''
code=base64.urlsafe_b64encode(remote.encode()).decode()
boot=f"import base64;exec(base64.urlsafe_b64decode('{code}').decode())"
cmd=" ".join(shlex.quote(x) for x in ['nice','-n','19','ionice','-c3','/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python','-B','-c',boot])
cp=subprocess.run(['ssh.exe','-o','BatchMode=yes','-o','ConnectTimeout=15','-i',r'C:\Users\12254\.ssh\id_ed25519','thsxw@10.4.42.243',cmd],text=True,capture_output=True,timeout=120)
if cp.returncode: sys.stderr.write(cp.stderr);raise SystemExit(cp.returncode)
path=__import__('pathlib').Path(__file__).with_name('PILOT_SUMMARY_LENGTH_DISTRIBUTION_2026-10-23.json')
path.write_text(json.dumps(json.loads(cp.stdout),indent=2,sort_keys=True)+'\n',encoding='utf-8')
print(path)
