set -euo pipefail
nvidia-smi
/usr/bin/python3 -I -S -B - <<'CL829_FETCH_FORMAL'
import base64, hashlib, io, json, zipfile
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
work=root/'formal_preparation_20261202'
results=json.loads((work/'final/TARGET_PARSE_RESULTS.json').read_bytes())
files=[]
for path in sorted((work/'final').glob('*.json')):
    files.append((path,'final/'+path.name))
app=Path(results['final_application']['path'])
files.append((app,'application/'+app.name))
for seed in (20261006,20261007,20261008):
    control=root/'control'/f'cl829-mtr-womd-s{seed}'
    for name in ('registration.json','receiver_ready.json'):
        files.append((control/name,f'control/s{seed}/'+name))
manifest=[]
stream=io.BytesIO()
with zipfile.ZipFile(stream,'w',zipfile.ZIP_DEFLATED) as bundle:
    for path,name in files:
        raw=path.read_bytes()
        bundle.writestr(name,raw)
        manifest.append({'member':name,'source_path':str(path),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
    bundle.writestr('BYTE_MANIFEST.json',(json.dumps(manifest,sort_keys=True,indent=2)+'\n').encode())
payload=stream.getvalue()
print('CL829_FINAL_BUNDLE_SHA256',hashlib.sha256(payload).hexdigest())
print('CL829_FINAL_BUNDLE_BASE64',base64.b64encode(payload).decode())
print('CL829_FINAL_BYTES',json.dumps(manifest,sort_keys=True))
CL829_FETCH_FORMAL
