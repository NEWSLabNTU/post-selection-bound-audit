"""Read narrow actual source excerpts that define nuPlan scenario time semantics."""
import base64, json, pathlib, shlex, subprocess, sys, zlib

remote=r'''
import hashlib,json,pathlib
roots=[
 pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/planning/scenario_builder/nuplan_db'),
 pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/database/nuplan_db'),
 pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/ScenarioNet/scenarionet/converter/nuplan'),
]
needles=('extraction_offset','get_time_point','_lidarpc_tokens','scenario_extraction_info','subsample_ratio','initial_lidar_token','get_sampled_sensor_tokens_in_time_window_from_db')
out=[]
for root in roots:
 for p in sorted(root.rglob('*.py')):
  text=p.read_text(encoding='utf-8',errors='replace'); lines=text.splitlines()
  hits=[i for i,line in enumerate(lines) if any(n in line for n in needles)]
  if not hits: continue
  keep=set()
  for i in hits:
   after=80 if 'get_sampled_sensor_tokens_in_time_window_from_db' in lines[i] else 12
   keep.update(range(max(0,i-8),min(len(lines),i+after)))
  blocks=[]; current=[]; last=None
  for i in sorted(keep):
   if last is not None and i!=last+1:
    blocks.append(current); current=[]
   current.append(f'{i+1}: {lines[i]}'); last=i
  if current: blocks.append(current)
  out.append({'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'blocks':['\n'.join(b) for b in blocks]})
print(json.dumps(out,sort_keys=True))
'''
enc=base64.urlsafe_b64encode(zlib.compress(remote.encode(),9)).decode()
boot=f"import base64,zlib;exec(zlib.decompress(base64.urlsafe_b64decode('{enc}')).decode())"
cmd=' '.join(shlex.quote(x) for x in ['nice','-n','19','ionice','-c3','python3','-B','-c',boot])
cp=subprocess.run(['ssh.exe','-o','BatchMode=yes','-o','ConnectTimeout=15','-i',r'C:\Users\12254\.ssh\id_ed25519','thsxw@10.4.42.243',cmd],text=True,capture_output=True,timeout=120)
if cp.returncode:
 sys.stderr.write(cp.stderr); raise SystemExit(cp.returncode)
path=pathlib.Path(__file__).with_name('ANCHOR_TIME_SEMANTICS_SOURCE_2026-10-23.json')
path.write_text(json.dumps(json.loads(cp.stdout),indent=2,sort_keys=True)+'\n',encoding='utf-8')
print(path)
