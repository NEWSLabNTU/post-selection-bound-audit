set -euo pipefail
python3 -I -S -B - <<'PY'
import pathlib,json,hashlib
base=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1')
root=base/'runtime/task_D_dev_conversion_2026-10-23_v1'
for p in (root/'reports',root/'logs',base/'data/scenarionet/task_D_dev_anchors_2026-10-23_v1'):
 if p.is_dir():print(json.dumps({'kind':'metadata_names','path':str(p),'entries':[q.name for q in p.iterdir()]}))
src=base/'env/miniforge3/envs/convert_nuplan/src'
for rel in ('nuplan-devkit/nuplan/database/maps_db/gpkg_mapsdb.py','ScenarioNet/scenarionet/converter/nuplan/block_utils/route_utils.py','nuplan-devkit/nuplan/database/nuplan_db/query_session.py'):
 p=src/rel;b=p.read_bytes();print(json.dumps({'kind':'source_code','path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'code':b.decode()}))
for p in (root/'dev_reservation.json',root/'reports/dev_production_result.json'):
 if p.is_file():
  b=p.read_bytes();print(json.dumps({'kind':'conversion_metadata','path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'data':json.loads(b)}))
PY
