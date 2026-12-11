"""Build expected immutable copy-receipt bytes from step-1 inventory, not a completion claim."""
from hashlib import sha256
import json
from pathlib import Path

task=Path(__file__).resolve().parents[1]
lines=(task/'records/CL807_NAS_INPUT_INVENTORY_RAW.txt').read_text(encoding='utf-8-sig').splitlines()
inventory=json.loads(next(s.split(' ',1)[1] for s in lines if s.startswith('CL807_NAS_ACCEPTED_INVENTORY ')))
expected='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
assert inventory['index_sha256']==expected
receipt=dict(schema='cl807-nas-copy-v1',
    mount=dict(target='/home/thsxw/labdrive_home',source='thsxw@140.112.28.100:/home',fstype='fuse.sshfs'),
    source='/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive',
    cache_path='/home/thsxw/labdrive_home/wayformer_cl807/history_'+expected,
    index_sha256=expected,windows=inventory['windows'],total_bytes=inventory['total_bytes'],
    files=sorted(inventory['files'],key=lambda r:r['name']))
raw=(json.dumps(receipt,sort_keys=True,indent=2)+'\n').encode()
out=task/'records/EXPECTED_NAS_COPY_RECEIPT_S06.json'
with out.open('xb') as f:f.write(raw)
print('CL807_NAS_EXPECTED_RECEIPT_SHA',sha256(raw).hexdigest())
print('EXPECTATION_ONLY; actual copy completion still requires target receipt and full comparison')
