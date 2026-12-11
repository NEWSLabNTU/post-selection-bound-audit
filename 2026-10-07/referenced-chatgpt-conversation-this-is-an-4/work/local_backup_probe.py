"""Read headers/source manifests of four old result archives; no extraction or models."""
import hashlib,json,re,tarfile
from pathlib import Path
root=Path('C:/Users/12254/Downloads')
names=['confirmation_results_backup_v1.tar.gz','skillformer_cutoff_full106_backup.tar.gz','skillformer_cutoff_sensitivity_backup.tar.gz','skillformer_r2_results_backup.tar.gz']
outputs=[]
for name in names:
 p=root/name;members=[];source_records=[]
 with tarfile.open(p,'r:gz') as tf:
  for m in tf:
   members.append(dict(name=m.name,bytes=m.size))
   base=Path(m.name).name
   if not m.isfile() or m.size>1000000:continue
   if re.search(r'(manifest|provenance|training_contract|training_data|source_metadata|reference)\.json$',base):
    raw=tf.extractfile(m).read()
    try:d=json.loads(raw)
    except ValueError:continue
    if not isinstance(d,dict):continue
    fields={k:v for k,v in d.items() if re.search(r'checkpoint|vae|z_stats|train.*source|train.*record|training_manifest|input.*sha|source.*sha|native|config|limitations',k,re.I)}
    source_records.append(dict(member=m.name,SHA256=hashlib.sha256(raw).hexdigest(),source_fields=fields))
   if re.search(r'(compute.*(z|latent).*stat|train_VAE|z.*stat)\.py$',base,re.I):
    raw=tf.extractfile(m).read();text=raw.decode(errors='replace')
    source_records.append(dict(member=m.name,SHA256=hashlib.sha256(raw).hexdigest(),source_code=text))
 outputs.append(dict(path=str(p),members=members,source_records=source_records,archive_written=False,content_fields_not_read=['raw_DB','NPZ','Numpy_arrays','model_weights','scene_gains']))
print(json.dumps(dict(archives=outputs,new_or_sealed_recording_access=False,model_forward=False,training=False),ensure_ascii=False))
