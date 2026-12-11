set -euo pipefail
python3 -I -S -B - <<'PY'
import pathlib,json,hashlib
root=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1')
p=root/'production_manifest.json'
d=json.loads(p.read_bytes())
print(json.dumps({'kind':'registered_input_locators','path':str(p),'list_inputs':d['list_inputs'],'identity_key':d['identity_key']}))
paths=[
'/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2',
'/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0',
'/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python',
'/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/ScenarioNet/scenarionet/converter/nuplan/utils.py',
'/home/thsxw/cl133/src/ScenarioNet/scenarionet/converter/nuplan/utils.py']
for path in paths:
 p=pathlib.Path(path)
 row={'kind':'route_stat','path':path,'exists':p.exists(),'resolved':str(p.resolve())}
 if p.is_file() and p.suffix=='.py':
  b=p.read_bytes();row.update(sha256=hashlib.sha256(b).hexdigest(),code=b.decode())
 if p.is_dir() and 'maps' in path:
  meta=p/'nuplan-maps-v1.0.json'
  if meta.is_file():row.update(map_metadata=json.loads(meta.read_bytes()),map_metadata_sha256=hashlib.sha256(meta.read_bytes()).hexdigest())
 print(json.dumps(row))
PY
