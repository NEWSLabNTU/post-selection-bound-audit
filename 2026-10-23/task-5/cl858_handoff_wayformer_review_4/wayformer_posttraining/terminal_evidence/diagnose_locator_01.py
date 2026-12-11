from pathlib import Path
import json,hashlib
H=Path(__file__).resolve().parent
R=H.parents[2]
c=json.loads((H/'originals/configs/formal-s20261008-v1.json').read_bytes())
for name,expected in c['fields']['entry_code_sha256']['value'].items():
 row=dict(file=name,expected=expected)
 for loc in ('entry','entry_v2'):
  row[loc]=hashlib.sha256((R/'cl471_wayformer_training'/loc/name).read_bytes()).hexdigest()
 print(json.dumps(row))
