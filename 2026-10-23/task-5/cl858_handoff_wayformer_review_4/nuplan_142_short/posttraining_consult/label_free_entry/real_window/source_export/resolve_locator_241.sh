set -euo pipefail
python3 -I -S -B - <<'PY'
import json,hashlib,pathlib
p=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json')
b=p.read_bytes(); d=json.loads(b)
print(json.dumps({'kind':'manifest_locator','path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'keys':list(d)}))
rows=[s for s in d['scenes'] if s.get('recording_id')=='2021.05.13.17.53.42_veh-35' and int(s.get('actual_anchor_timestamp_us',0))==1620928605001142]
print(json.dumps({'kind':'selected_window','matches':len(rows),'scenes':rows}))
base=p.parent.parent
print(json.dumps({'kind':'catalogue_names','root':str(base),'entries':[q.name for q in base.iterdir()]}))
for sub in ('inputs','scripts'):
    q=base/sub
    if q.is_dir(): print(json.dumps({'kind':'catalogue_names','root':str(q),'entries':[x.name for x in q.iterdir()]}))
PY
