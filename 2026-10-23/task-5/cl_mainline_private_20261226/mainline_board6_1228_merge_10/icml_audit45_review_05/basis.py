from pathlib import Path
from hashlib import sha256
root=Path(__file__).resolve().parent.parents[2]
refs=[["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_FUTURES_PAIRED_ARMS_20261229.md","799b44cb63f8c12d538efe66d2e0643704bbe405debde7e495a4510fdcda25b9"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_PAIRED_FUTURES.md","6eebddec317da4e93e16edc61ce9fc9c290352b4b4c5021f279eb1dfe669c314"]]
receipts=["cl_mainline_private_20261226\\cl_dg_1227\\CLAIMS_JUDGEMENT_FUTURES_PAIRED_ARMS_20261229.txt","cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_PAIRED_FUTURES_2.txt"]
def check(name,a,b):
    print(name,'observed',a,'expected',b)
    if a!=b:raise ValueError(name)
for (r,h),c in zip(refs,receipts):
    t=(root/c).read_text('utf-8-sig').splitlines()
    check(c,t[-1],'RESULT: PASS')
    check('receipt',t[1].split()[-1],h)
    print('receipt sha',sha256((root/c).read_bytes()).hexdigest())
    check(r,sha256((root/r).read_bytes()).hexdigest(),h)
    check('non-pass claims',sum(1 for line in t if line.startswith('C') and ' expected ' in line and not line.endswith('MATCH')),0)
print('RESULT: PASS')