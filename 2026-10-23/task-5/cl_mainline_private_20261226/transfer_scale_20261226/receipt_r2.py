from pathlib import Path
from hashlib import sha256
import sys,json
def cmp(k,x,y):
    print(k,'observed',x,'expected',y)
    if x!=y:raise ValueError(k)
print(sys.version)
for (file,h),verdict in [(["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_TRANSFER_AND_SIGNAL_20261226.md","f711bb574d2b102bb47cdcdf3430b850da7c5d06d8b5de0630353606306fc529"],'PASS'),(["cl_mainline_private_20261226/menu_signal_20261226/TRANSFER_AND_SIGNAL_20261226.md","cb543db6b19bc885c0340547551e233ccdd6227ae09547e40e0bc15c677036cc"],'REFUSE')]:
    f=Path(file)
    c=f.with_name('CLAIMS_'+f.stem+('_2' if verdict=='PASS' else '')+'.txt')
    cmp(str(c),c.is_file(),True)
    b=c.read_bytes()
    print('claims sha256',sha256(b).hexdigest())
    lines=b.decode('utf-8-sig').splitlines()
    cmp('last',lines[-1],'RESULT: '+verdict)
    cmp('bound',[s for s in lines if s.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+h])
    if verdict=='REFUSE':
        cmp('original receipt',[s for s in lines if s.startswith('flags: ') or s.startswith('claim C')],['flags: 1','claim C25 failed'])
        cmp('guard as reported',any('C25 REFUSED protected-looking path' in s for s in lines),True)
    cmp(str(f),sha256(f.read_bytes()).hexdigest(),h)
for name in ['research-core','research-analysis']:
    f=Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'
    print(name,'sha',sha256(f.read_bytes()).hexdigest())
print('RESULT: PASS')