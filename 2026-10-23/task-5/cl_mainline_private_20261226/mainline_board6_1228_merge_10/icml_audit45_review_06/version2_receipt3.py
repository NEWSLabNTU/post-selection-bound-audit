from pathlib import Path
from hashlib import sha256
import difflib
p=Path(r'cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r2_PAIRED_FUTURES.md')
c=Path(r'cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r2_PAIRED_FUTURES_3.txt')
expected='1fd5cb7565f5f90b4ee1212300aed365ec6cc6982f5557d192ea6700fdb17898'
prior=Path(r'cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_PAIRED_FUTURES.md')
ec=c.read_bytes()
print('claims',c,'sha',sha256(ec).hexdigest())
def check(n,a,b):
    print(n,'observed',a,'expected',b)
    assert a==b
r=ec.decode('utf-8-sig').strip()
check('Status',r.splitlines()[-1],'RESULT: PASS')
check('Supplied hash in claims',expected in r.lower(),True)
check('Document hash',sha256(p.read_bytes()).hexdigest(),expected)
check('prior hash',sha256(prior.read_bytes()).hexdigest(),'6eebddec317da4e93e16edc61ce9fc9c290352b4b4c5021f279eb1dfe669c314')
a=prior.read_text(encoding='utf-8-sig').splitlines()
b=p.read_text(encoding='utf-8-sig').splitlines()
print('Lines old,new',len(a),len(b))
for l in difflib.unified_diff(a,b,n=0):
    if l.startswith('@@'):print(l)
print('PASS')