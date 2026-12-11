"""Read only the pinned current CL812 wrapper calls and recreate the scoring receipt bytes locally."""
import hashlib
import json
from pathlib import Path
import re

task = Path(__file__).resolve().parents[1]
records = task/'records'
ssh = task.parent/'cl131_post_seed2_tools/phase_b/ssh_log'
calls = {3576:'records/candidate_01_241.sh',3593:'exec/s05_run_pair_241.sh',3601:'exec/s05_pair_status_241.sh',
         3605:'records/S05_AUDIT_241.sh',3616:'exec/s05_pair_status_241.sh',3618:'exec/s05_pair_audit_241.sh',
         3619:'exec/s05_read_pair_evidence_241.sh'}
digest = lambda b: hashlib.sha256(b).hexdigest()
for n, source in calls.items():
    root = ssh/f'{n}_10.4.42.241'
    meta = json.loads((root/'meta.json').read_bytes())
    print('CALL', n, meta['start'], meta['end'], 'expected rc 0 observed', meta['rc'])
    assert meta['rc'] == 0
    for field in ['request','stdout','stderr']:
        data = (root/(field+'.txt')).read_bytes()
        if field == 'request':
            data = data.replace(b'\r\n',b'\n')
            assert data == (task/source).read_bytes()
            forms = re.compile(rb'\b(?:sudo|rm|rmdir|mv|kill|pkill|scp|rsync|mkdir|write|open)\b')
            print('request line/token scan', [(i,sorted(set(map(bytes.decode,forms.findall(row))))) 
                   for i,row in enumerate(data.splitlines(),1) if forms.search(row)])
        print(field,'lines',len(data.splitlines()),'expected',meta[field+'_sha256'],'observed',digest(data))
        assert digest(data) == meta[field+'_sha256']

out = (ssh/'3619_10.4.42.241/stdout.txt').read_bytes()
header = re.search(rb'^FILE PAIR_ACCEPTANCE.json (\d+) ([0-9a-f]{64})$',out,re.M)
payload = re.search(rb'^VALUE PAIR_ACCEPTANCE.json (.+)$',out,re.M)[1]+b'\n'
print('PAIR bytes expected',int(header[1]),'observed',len(payload),'SHA expected',header[2].decode(),'observed',digest(payload))
assert len(payload) == int(header[1]) and digest(payload) == header[2].decode()
with (records/'PAIR_ACCEPTANCE_241.json').open('xb') as f:
    f.write(payload)
