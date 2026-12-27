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
for a,b in [["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_MTR_ORDER_ANALYSIS_AND_PROGRESS_20261226.md","228f0e139482e2be7fdce8dd3022fc77dcd3845766aaaa880586a59539390c6a"],["cl_mainline_threeway_20261226/PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md","1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82"]]: verify(a,b)