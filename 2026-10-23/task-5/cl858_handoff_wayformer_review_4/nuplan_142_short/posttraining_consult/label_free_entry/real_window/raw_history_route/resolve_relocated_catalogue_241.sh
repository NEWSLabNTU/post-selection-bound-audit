set -euo pipefail
python3 -I -S -B - <<'PY'
import pathlib,json,hashlib
roots=['/mnt/evo/thsxw/unitraj_av2_v1','/home/thsxw/cl133']
for root in roots:
 p=pathlib.Path(root)
 if p.is_dir():print(json.dumps({'kind':'catalogue','path':root,'entries':[x.name for x in p.iterdir()]}))
base=pathlib.Path(roots[0])
for rel in ('runtime/task_D_dev_conversion_2026-10-23_v1','runtime/task_D_dev_conversion_2026-10-23_v1/lists','data/extracted','data/raw/nuplan/maps/extracted/nuplan-maps-v1.0','env/miniforge3/envs/convert_nuplan/bin/python'):
 p=base/rel
 r={'kind':'route_stat','path':str(p),'exists':p.exists(),'resolved':str(p.resolve())}
 if p.is_dir():r['entries']=[x.name for x in p.iterdir()]
 print(json.dumps(r))
p=base/'runtime/task_D_dev_conversion_2026-10-23_v1/lists/dev2915.cbound.json'
if p.is_file():
 b=p.read_bytes();d=json.loads(b)
 rows=d if isinstance(d,list) else next(d[k] for k in ('rows','anchors','entries','candidates') if k in d)
 selected=[r for r in rows if r.get('recording_id')=='2021.05.13.17.53.42_veh-35' and int(r.get('actual_anchor_timestamp_us',0))==1620928605001142]
 print(json.dumps({'kind':'registered_row','path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'matches':len(selected),'rows':selected}))
PY
