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
for a,b in [["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_HQ_EVIDENCE_R2_20261226.md","8906ea903a626debc289cd80dc3d9025830d007de9005e695d2d6bdfa37d3247"],["cl_mainline_private_20261226/hq_low_20261226/HQ_EVIDENCE_20261226_r2.md","2babf6ed9d9bc124bc7a29e61c0330caebb998c9ae810c714adb12579036f754"]]: verify(a,b)
for s in ['research-core','research-analysis']:
    p=Path(r'C:\Users\12254\.codex\skills')/s/'SKILL.md'
    print('skill',s,str(p),sha256(p.read_bytes()).hexdigest())
print('RESULT: PASS')