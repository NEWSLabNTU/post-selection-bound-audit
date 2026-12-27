set -euo pipefail
python3 -I -S -B - <<'PY'
import pathlib,json,hashlib
base=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1')
p=base/'runtime/task_D_dev_conversion_2026-10-23_v1/lists/dev2915.cbound.json'
b=p.read_bytes();assert hashlib.sha256(b).hexdigest()=='7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d'
d=json.loads(b); rows=d if isinstance(d,list) else next(d[k] for k in ('rows','anchors','entries','candidates') if k in d)
selected=[r for r in rows if r.get('recording_id')=='2021.05.13.17.53.42_veh-35' and int(r.get('actual_anchor_timestamp_us',0))==1620928605001142]
assert len(selected)==1
print(json.dumps({'kind':'registered_row','path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'rows':selected}))
row=selected[0]
dbroot=base/'data/extracted/nuplan_v1.1_split_v2'
for p in (dbroot/row['member_path'],base/'data/raw/nuplan/maps/extracted/nuplan-maps-v1.0',base/'env/miniforge3/envs/convert_nuplan/bin/python'):
 r={'kind':'route_stat','path':str(p),'exists':p.exists(),'resolved':str(p.resolve())}
 if p.is_file():r['bytes']=p.stat().st_size
 if p.is_dir() and 'maps' in str(p):r['map_metadata']=json.loads((p/'nuplan-maps-v1.0.json').read_bytes())
 print(json.dumps(r))
for rel in ('runtime/task_D_dev_conversion_2026-10-23_v1','code/task_D_dev_conversion_2026-10-23_v1'):
 p=base/rel
 if p.is_dir():print(json.dumps({'kind':'catalogue','path':str(p),'entries':[x.name for x in p.iterdir()]}))
src=base/'env/miniforge3/envs/convert_nuplan/src'
for rel in ('ScenarioNet/scenarionet/converter/nuplan/utils.py','ScenarioNet/scenarionet/converter/utils.py','nuplan-devkit/nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario.py','nuplan-devkit/nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario_utils.py','nuplan-devkit/nuplan/database/nuplan_db/nuplan_scenario_queries.py'):
 p=src/rel;b=p.read_bytes()
 print(json.dumps({'kind':'source_code','path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'code':b.decode()}))
PY
