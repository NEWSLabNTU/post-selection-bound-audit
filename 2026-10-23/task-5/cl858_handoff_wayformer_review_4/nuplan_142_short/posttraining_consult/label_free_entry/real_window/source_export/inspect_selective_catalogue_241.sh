set -euo pipefail
python3 -I -S -B - <<'PY'
import json, pathlib, hashlib
root=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133')
for p in (root,root/'code',root/'data',root/'inputs',root/'manifests',root/'data/scenarionet/task_D_dev_anchors_2026-10-23_v1'):
    if p.is_dir():
        names=[{'name':q.name,'directory':q.is_dir()} for q in p.iterdir()]
        print(json.dumps({'kind':'catalogue_names','path':str(p),'entries':names}))
manifest=root/'code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json'
d=json.loads(manifest.read_bytes())
print(json.dumps({'kind':'manifest_derivation','derived_from':d.get('derived_from'),'order':d.get('order')}))
p=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/code/base_dataset_provenance_cl133.py')
b=p.read_bytes()
print(json.dumps({'kind':'producer_code','path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'code':b.decode()}))
PY
