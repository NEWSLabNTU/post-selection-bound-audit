set -euo pipefail
python3 -I -S -B - <<'PY'
import pathlib,json,hashlib
src=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src')
for rel in ('ScenarioNet/scenarionet/common_utils.py','MetaDrive/metadrive/scenario/scenario_description.py'):
 p=src/rel
 if p.is_file():
  b=p.read_bytes();print(json.dumps({'kind':'source_code','path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'code':b.decode()}))
root=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1')
for name in ('dataset_summary.pkl','dataset_mapping.pkl','scenarios/sd_nuplan_v1.1_d82968fd52805109.pkl'):
 p=root/name;print(json.dumps({'kind':'metadata_stat_only','path':str(p),'bytes':p.stat().st_size}))
PY
