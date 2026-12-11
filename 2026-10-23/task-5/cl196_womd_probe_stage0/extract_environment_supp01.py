import base64
import hashlib
import json
from pathlib import Path

here=Path(__file__).resolve().parent
out=here/'environment_supp01'
out.mkdir(exist_ok=True)
found=0
for logfile in sorted((here/'phase_b/ssh_log').glob('*/stdout.txt')):
    for line in logfile.read_text(encoding='utf-8',errors='replace').splitlines():
        if line.startswith('ENV_FILE_JSON '):
            row=json.loads(line.split(' ',1)[1])
            relative=Path(row['name'])
            assert not relative.is_absolute() and '..' not in relative.parts
            data=base64.b64decode(row['base64'])
            assert hashlib.sha256(data).hexdigest()==row['sha256']
            target=out/relative
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(data)
            found+=1
        if line.startswith('ENV_METADATA_JSON '):
            row=json.loads(line.split(' ',1)[1])
            (out/'metadata.json').write_text(json.dumps(row,indent=2),encoding='utf-8')
            print(json.dumps(row))
print('Verified environment files:',found)
assert found==17
