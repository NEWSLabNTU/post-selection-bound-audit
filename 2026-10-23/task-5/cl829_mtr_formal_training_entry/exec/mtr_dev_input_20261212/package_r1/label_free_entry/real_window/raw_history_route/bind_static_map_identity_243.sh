set -euo pipefail
python3 -I -S -B - <<'PY'
import pathlib,json,hashlib
root=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0')
meta=root/'nuplan-maps-v1.0.json';b=meta.read_bytes();d=json.loads(b)
name='us-nv-las-vegas-strip';p=root/name/d[name]['version']/'map.gpkg'
before=p.stat();h=hashlib.sha256()
with p.open('rb') as f:
 for block in iter(lambda:f.read(4<<20),b''):h.update(block)
after=p.stat();assert (before.st_size,before.st_mtime_ns,before.st_ino)==(after.st_size,after.st_mtime_ns,after.st_ino)
print(json.dumps({'kind':'static_map_identity','metadata_path':str(meta),'metadata_sha256':hashlib.sha256(b).hexdigest(),'map_name':name,'location_version':d[name]['version'],'gpkg_path':str(p),'bytes':after.st_size,'mtime_ns':after.st_mtime_ns,'sha256':h.hexdigest()}))
PY
