from pathlib import Path
import json,hashlib
H=Path(__file__).resolve().parent
docs={}
for line in (H/'TERMINAL_DETAILS_01_RAW.txt').read_text(encoding='utf-8-sig').splitlines():
 if line.startswith('FILE '):
  rec=json.loads(line[5:]); b=rec['text'].encode(); assert hashlib.sha256(b).hexdigest()==rec['sha256']; docs[rec['path']]=json.loads(b)
  target=H/'originals'/Path(rec['path']).parent.name/Path(rec['path']).name
  target.parent.mkdir(parents=True,exist_ok=True)
  if target.exists(): assert target.read_bytes()==b
  else: target.write_bytes(b)
for path,d in docs.items():
 if path.endswith('/run_record.json'):
  print('RUN_KEYS',path,sorted(d))
  print('RUN_BIND',json.dumps({k:v for k,v in d.items() if k not in ('resolved_fields','sample_manifest','env_whitelist','versions','runtime','config')},ensure_ascii=False))
 elif path.endswith('/run_end_record.json'): print('END',path,json.dumps(d))
 elif '/configs/formal-' in path:
  print('CONFIG_KEYS',path,sorted(d))
  print('CODE',json.dumps(d.get('fields',{}).get('entry_code_sha256')))
