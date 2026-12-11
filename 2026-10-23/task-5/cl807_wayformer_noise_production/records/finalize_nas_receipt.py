"""Accept the actual completed remote receipt only after byte equality with inventory expectation."""
from hashlib import sha256
import json
from pathlib import Path

task=Path(__file__).resolve().parents[1]
lines=(task/'records/CL807_NAS_COPY_RAW.txt').read_text(encoding='utf-8-sig').splitlines()
assert '[ssh_log] #1969 host=10.2.15.142 rc=0' in lines
receipt=json.loads(next(s.split(' ',1)[1] for s in lines if s.startswith('CL807_NAS_COPY_RECEIPT ')))
raw=(json.dumps(receipt,sort_keys=True,indent=2)+'\n').encode()
assert raw==(task/'records/EXPECTED_NAS_COPY_RECEIPT_S06.json').read_bytes()
assert sha256(raw).hexdigest()=='0d68a41a337585908ce22614c5cee58d853effb636d8053fab0b3cf5a7953671'
assert receipt['windows']==2915 and len(receipt['files'])==2916 and receipt['total_bytes']==4559505374
with (task/'NAS_COPY_RECEIPT_S06.json').open('xb') as f:f.write(raw)
print('CL807_NAS_ACTUAL_COPY_RECEIPT_ACCEPTED',json.dumps(dict(files=len(receipt['files']),windows=receipt['windows'],
    bytes=receipt['total_bytes'],sha256=sha256(raw).hexdigest(),expectation_byte_equal=True)))
