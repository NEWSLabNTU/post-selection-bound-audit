from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys
print(datetime.now().astimezone().isoformat(), sys.argv)
base=Path('cl_mainline_coord_resume_20261226/takeover')
doc=base/'DISPATCH_MTR_SPEED_CUSTODIAN_20261227.md'
receipt=base/('CLAIMS_'+doc.stem+'.txt')
def compare(name,actual,expected):
    print(name,actual,'expected',expected,flush=True)
    if actual!=expected: raise RuntimeError(name)
compare(str(receipt),receipt.is_file(),True)
raw=receipt.read_bytes()
compare('claims sha',sha256(raw).hexdigest(),'2a846b383e13b65916ed417eaeb3f74d8a68f5e6babafb44682c49aa1276e9d0')
lines=raw.decode('utf-8-sig').strip().splitlines()
compare('last',lines[-1],'RESULT: PASS')
key=next(x for x in lines[:4] if 'sha256 after fill:' in x).split('sha256 after fill:')[-1].strip()
compare('dispatch binding',key,'45476a605ba6ea40b04c933d66c50d63fca56c656768f16cc55a780c6a03d20d')
compare('dispatch sha',sha256(doc.read_bytes()).hexdigest(),key)
print('RESULT: PASS')