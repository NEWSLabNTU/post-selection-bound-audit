"""Extract the four aggregate/source-stack stop artifacts, preserving exact server bytes."""
import base64,hashlib,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
source=HERE/'phase_b/ssh_log/0005_10.4.42.241/stdout.txt'
out=HERE/'stop02_evidence';out.mkdir(exist_ok=False)
allowed={'inputs_traceback.txt','STOP_inputs_shared','RUN_STATE.md','INPUT_STOP_SUMMARY.json'}
seen=set()
for line in source.read_text(encoding='utf-8').splitlines():
    if not line.startswith('STOP_EVIDENCE '):continue
    row=json.loads(line[len('STOP_EVIDENCE '):]);assert row['name'] in allowed and row['name'] not in seen
    data=base64.b64decode(row['base64']);assert hashlib.sha256(data).hexdigest()==row['sha256']
    with (out/row['name']).open('xb') as f:f.write(data)
    seen.add(row['name'])
assert seen==allowed
print('Verified exact-byte stop artifacts:',len(seen))
