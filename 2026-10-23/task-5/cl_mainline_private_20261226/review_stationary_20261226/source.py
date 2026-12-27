from pathlib import Path
from hashlib import sha256
import json,re
ROOT=Path(__file__).resolve().parents[2]
B=ROOT/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
C=B/'first_read_two_kept/code'
cand=B/'first_read_pre06/RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json'
candsha='73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9'
sha=lambda raw:sha256(raw).hexdigest()
def expect(k,obs,exp):
    print(k,'observed',obs,'expected',exp,flush=True)
    if obs!=exp: raise SystemExit(2)
p=cand.read_bytes()
expect('candidate-r4',sha(p),candsha)
pins=json.loads(p)['code']
names=['check_records42.py','common41.py','prelabel41.py','ledger41.py','fit29/joint.py','fit29/features.py','fit29/cl245_core.py','fit29/cl298_core.py','fit29/cl240_core.py','fit29/fitted24.py','joint41.py','fit29/three.py','fit29/main.py','fit29/dual.py','fit29/cl259_core.py','fit29/cl243_core.py','fit29/cl244_core.py','fit29/independent.py','fit29/statistics_core.py','fit29/cl253_core.py']
for n in names:
    raw=(C/n).read_bytes()
    expect(n,sha(raw),pins[n])
    for i,line in enumerate(raw.decode('utf-8-sig').splitlines(),1):
        if re.search(r'\bspeed\b|\b[Ss]peed_|D\.v\b|\bv0\b|\.v\[|\bcut\b|quantile|searchsorted|\bpassers\b|\bpassing\b|\bpassed\b|\bregistered\(|\bbootstr|baseline.{0,80}F0|\bfold\b.{0,22}!=|\brepl\b|\b[Ww]2\b|\bcalibrat',line):
            print(n,i,line[:380])
print('Candidate bound files checked, no run, records or actual data accessed:',len(names))