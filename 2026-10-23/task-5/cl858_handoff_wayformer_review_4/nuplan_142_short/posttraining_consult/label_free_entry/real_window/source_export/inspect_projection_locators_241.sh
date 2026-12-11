set -euo pipefail
python3 -I -S -B - <<'PY'
import json,pathlib,hashlib
root=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1')
p=root/'production_manifest.json'
b=p.read_bytes(); d=json.loads(b)
print(json.dumps({'kind':'production_locator','path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'keys':list(d)}))
for k,v in d.items():
    if isinstance(v,(str,int,float,bool)) or v is None:
        print(json.dumps({'kind':'production_scalar','key':k,'value':v}))
    elif isinstance(v,dict):
        print(json.dumps({'kind':'production_object_keys','key':k,'keys':list(v)}))
    elif isinstance(v,list):
        print(json.dumps({'kind':'production_list','key':k,'count':len(v)}))
        selected=[r for r in v if isinstance(r,dict) and (r.get('recording_id')=='2021.05.13.17.53.42_veh-35' or r.get('scenario_id')=='d82968fd52805109')]
        if selected: print(json.dumps({'kind':'production_selected','key':k,'rows':selected}))
p=root/'.runtime'
if p.is_dir(): print(json.dumps({'kind':'runtime_names','path':str(p),'entries':[x.name for x in p.iterdir()]}))
# The actual mixed pickle is neither opened nor hashed. Only its directory entry
# is resolved; the manifest's scene digest is a declared locator identity.
scene=root/'scenarios/sd_nuplan_v1.1_d82968fd52805109.pkl'
print(json.dumps({'kind':'scene_stat_only','path':str(scene),'resolved_path':str(scene.resolve()),'bytes':scene.stat().st_size}))
p=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/code/wayformer_read_config.json')
b=p.read_bytes()
print(json.dumps({'kind':'producer_config','path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'config':json.loads(b)}))
p=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/provenance.jsonl')
hits=[]
with p.open() as f:
    for number,line in enumerate(f,1):
        row=json.loads(line)
        if str(row.get('scenario_id'))=='d82968fd52805109' and str(row.get('center_objects_id'))=='ego':
            hits.append({'line':number,'line_sha256':hashlib.sha256(line.encode()).hexdigest(),'fields':{k:row[k] for k in ('group_name','scenario_id','center_objects_id','slot_object_ids') if k in row}})
print(json.dumps({'kind':'native_slot_provenance','path':str(p),'selected':hits}))
PY
