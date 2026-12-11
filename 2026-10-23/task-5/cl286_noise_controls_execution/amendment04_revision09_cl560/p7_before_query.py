"""Read-only exact pre-run binding sizes and new-root lstat, no data file reads."""
from pathlib import Path
import hashlib,json
SOURCE=Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl558_p2_01')
NEW=SOURCE.parent/'cl560_p7_01'
try:s=NEW.lstat();exists=True
except FileNotFoundError:exists=False
binding_path=SOURCE/'fixture_bindings.json';raw=binding_path.read_bytes();binding=json.loads(raw)
rows=[dict(key=k,path=v['path'],size_bytes=Path(v['path']).stat().st_size,expected_sha256=v['sha256']) for k,v in binding['files'].items()]
unique={r['path']:r['size_bytes'] for r in rows}
print(json.dumps(dict(new_root=str(NEW),new_root_exists=exists,binding_path=str(binding_path),binding_sha256=hashlib.sha256(raw).hexdigest(),entries=len(rows),total_entry_bytes=sum(r['size_bytes'] for r in rows),unique_paths=len(unique),total_unique_bytes=sum(unique.values()),files=rows,scope='file sizes from stat; no contents of listed files opened')))
