from context5 import *
from decimal import Decimal
from collections import Counter
from pathlib import Path
prior=readtsv(identify('ZA03'))
assert len(prior)==68
checks=0
for r in prior:
    p=P/r['member']
    assert p==Path(r['absolute_path']) and p.stat().st_size==int(r['bytes']) and sha(p)==r['sha256']
    if p.name.startswith('CLAIMS_'):
        z=p.with_name(p.name[7:-4]+'.md')
        assert lines(p)[1].endswith(sha(z)) and lines(p)[-1]=='RESULT: PASS'
        checks+=1
assert checks==12
assert sha(identify('WW59'))==sha(identify('WT10'))
v=readtsv(identify('PP02'))
assert len([x for x in v if x['scope_CL1304']=='mainline'])==8
def val(num):return Decimal(row('PP03',num).split(chr(9))[2])
x=Decimal(v[1]['z=S−C'])-val(13)
assert abs(x-Decimal('-0.752136313149747'))<Decimal('0.000000000000001')
assert abs(sum(val(i) for i in (10,11,12))/3-val(13))<Decimal('0.000000000000002')
q=[('check','result','scope'),('CL1304 files',68,'name size sha256'),('CL1304 receipts',checks,'adjacent bytes and PASS'),('active sites',8,'PP02 mainline'),('heldout S minus C-med',v[1]['z=S−C'],'PP02 L3'),('heldout S minus A-S',val(13),'PP03 L10-13'),('A-S minus C-med mm',x,'post-hoc arithmetic only, no band'),('S minus W-S system',val(5),'PP03 L5'),('S minus W-S recording',val(9),'PP03 L9'),('S minus N6',val(17),'PP03 L17')]
assert Decimal(v[1]['x=S−N6'])==val(17)
for k in ('WT11','AX13','NY11','NY12'):
    p=identify(k);a=p.with_name('CLAIMS_'+p.stem+'.txt')
    assert lines(a)[-1]=='RESULT: PASS' and lines(a)[1].endswith(sha(p))
    q.append((k,p.name,sha(p)))
tab('CHECKS_CL1305.tsv',q)
print(x,checks)
