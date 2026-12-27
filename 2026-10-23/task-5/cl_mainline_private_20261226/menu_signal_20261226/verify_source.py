from pathlib import Path
from hashlib import sha256
import sys
print('Python',sys.version)
def check(l,a,b):
    print(l,'observed',a,'expected',b)
    if a!=b:raise ValueError(l)
for p,h in [["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_MENU_POLICY_20261226.md","3f285f195971b0fec72cb6ccd873b282f16448de2c5a6984dac23bd4b4014b6d"],["cl_mainline_private_20261226/hq_policy_20261226/REVIEW_MENU_POLICY_20261226.md","d1c1eeb95d4e3286759543e8e77b4f735733316f60e958df4cb509c0b5c08fbc"]]:
    f=Path(p)
    c=f.with_name('CLAIMS_'+f.stem+'.txt')
    check('receipt '+str(c),c.is_file(),True)
    raw=c.read_bytes()
    print('receipt sha',sha256(raw).hexdigest())
    x=raw.decode('utf-8-sig').splitlines()
    check('last',x[-1],'RESULT: PASS')
    check('after fill',[z for z in x if z.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+h])
    check(p,sha256(f.read_bytes()).hexdigest(),h)
    print('lines',len(f.read_bytes().splitlines()))
for skill in ['research-core','research-analysis']:
    s=Path(r'C:\Users\12254\.codex\skills')/skill/'SKILL.md'
    print(skill,sha256(s.read_bytes()).hexdigest())
print('RESULT: PASS')