from pathlib import Path
from hashlib import sha256
import sys
print('Python',sys.version)
def check(label,a,b):
    print(label,'observed',a,'expected',b)
    if a!=b: raise ValueError(label)
def verify(p,h):
    p=Path(p)
    c=p.with_name('CLAIMS_'+p.stem+'.txt')
    check('adjacent receipt '+str(c),c.is_file(),True)
    raw=c.read_bytes()
    print('receipt sha',sha256(raw).hexdigest())
    x=raw.decode('utf-8-sig').splitlines()
    check('last',x[-1],'RESULT: PASS')
    check('after fill',[z for z in x if z.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+h])
    check(str(p),sha256(p.read_bytes()).hexdigest(),h)
    print('lines',len(p.read_bytes().splitlines()))
for a,b in [["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_HQ_BOUND_AND_LOWSPEED_20261226.md","e43fa40481e89e5298ed1e93558ce5333bb497cdad9b2420053e57539dd0fe1a"],["cl_mainline_private_20261226/science_order_speed_20261226/MTR_ORDER_STATIONARY_REVIEW_20261226.md","346df6cf301c7296eb7a8542c5d7b98c4db3dff5bf1a1afcdcb318ed7d539fd1"]]: verify(a,b)
for s in ['research-core','research-analysis']:
    p=Path(r'C:\Users\12254\.codex\skills')/s/'SKILL.md'
    print('skill',s,str(p),sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')