"""Read-only one-existing-scenario-per-recording ego pose consistency check."""
import base64,csv,gzip,json,pathlib,shlex,subprocess,sys,zlib
here=pathlib.Path(__file__).parent
with gzip.open(here/'pilot_allowlist_134.csv.gz','rt',newline='',encoding='utf-8') as f:rows=list(csv.DictReader(f))
allow_json=json.dumps(rows,separators=(',',':'))
remote=r'''
import json,os,pathlib,time
import numpy as np
os.environ['NUPLAN_DATA_ROOT']='/mnt/disk1/thsxw/unitraj_av2_v1';os.environ['NUPLAN_MAPS_ROOT']='/mnt/disk1/thsxw/unitraj_av2_v1/data/maps/nuplan-maps-v1.0'
from scenarionet.common_utils import read_dataset_summary,read_scenario
from scenarionet.converter.nuplan.utils import get_nuplan_scenarios,parse_ego_vehicle_state_trajectory
rows=__ALLOWLIST__;root=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1');dbroot=root/'data/extracted/nuplan_v1.1_split_v2';maps=root/'data/maps/nuplan-maps-v1.0';pub=root/'data/cache/gate_s_pilot_v0_1/published'
groups={}
for r in rows:groups.setdefault(r['recording_id'],[]).append(r)
out=[];t0=time.monotonic()
for rec_id in sorted(groups):
 dbs=[dbroot/r['member_path'] for r in groups[rec_id]];summary,names,mapping=read_dataset_summary(str(pub/rec_id));name=names[0];stored=read_scenario(str(pub/rec_id),mapping,name);md=stored['metadata'];key=(str(md['log_name']),str(md['scenario_token']).lower())
 scenarios=get_nuplan_scenarios(str(dbs[0].parent),str(maps),logs=[p.stem for p in dbs]);matches=[s for s in scenarios if (str(s.log_name),str(s.scenario_name).lower())==key]
 if len(matches)!=1:out.append({'recording_id':rec_id,'name':name,'issue':'scenario_match_count','count':len(matches)});continue
 s=matches[0];st=s.get_ego_state_at_iteration(0);center=[st.waypoint.x,st.waypoint.y];expected=parse_ego_vehicle_state_trajectory(s,center)
 ep=np.asarray([[x['position'][0],x['position'][1],0.0] for x in expected]);eh=np.asarray([x['heading'] for x in expected]);sp=np.asarray(stored['tracks']['ego']['state']['position']);sh=np.asarray(stored['tracks']['ego']['state']['heading'])
 out.append({'recording_id':rec_id,'name':name,'scenario_token':key[1],'frames':len(expected),'position_dtype':str(sp.dtype),'heading_dtype':str(sh.dtype),'position_shape':list(sp.shape),'heading_shape':list(sh.shape),'position_array_equal':bool(np.array_equal(sp,ep)),'heading_array_equal':bool(np.array_equal(sh,eh)),'position_max_abs_error':float(np.max(np.abs(sp-ep))),'heading_max_abs_error':float(np.max(np.abs(sh-eh)))})
print('__RESULT__'+json.dumps({'schema':'pilot-ego-pose-sample-check-v1','scope':'one existing scenario per fixed-pilot recording; no conversion performed','elapsed_s':time.monotonic()-t0,'results':out},sort_keys=True))
'''.replace('__ALLOWLIST__',allow_json)
enc=base64.urlsafe_b64encode(zlib.compress(remote.encode(),9)).decode();boot=f"import base64,zlib;exec(zlib.decompress(base64.urlsafe_b64decode('{enc}')).decode())";cmd=' '.join(shlex.quote(x) for x in ['nice','-n','19','ionice','-c3',str('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python'),'-B','-c',boot])
cp=subprocess.run(['ssh.exe','-o','BatchMode=yes','-o','ConnectTimeout=15','-i',r'C:\Users\12254\.ssh\id_ed25519','thsxw@10.4.42.243',cmd],text=True,capture_output=True,timeout=900)
if cp.returncode:sys.stderr.write(cp.stderr);raise SystemExit(cp.returncode)
line=next((x[len('__RESULT__'):] for x in reversed(cp.stdout.splitlines()) if x.startswith('__RESULT__')),None)
if line is None:sys.stderr.write(cp.stdout);raise RuntimeError('missing result marker')
path=here/'PILOT_EGO_POSE_SAMPLE_CHECK_2026-10-23.json';path.write_text(json.dumps(json.loads(line),indent=2,sort_keys=True)+'\n',encoding='utf-8');print(path)
