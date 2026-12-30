"""29N Dense. Ordinary software and control records only."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
T=D.parents[4]
pins=json.loads((D/'premises.json').read_bytes())
def compare(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want:
        raise ValueError(name)
def content(k):
    return (T/pins[k][0]).read_bytes()
def lines(k):
    return content(k).decode('utf-8-sig').splitlines()
for r,d in [('FR','FD'),('issue1','C5927'),('C5924','C5923')]:
    compare(r+' tail',lines(r)[-1],'RESULT: PASS')
    compare(r+' digest',lines(r)[1],'draft sha256 after fill: '+pins[d][1])
for k,(file,h) in pins.items():
    compare(k,sha256(content(k)).hexdigest(),h)
compare('old first', 'ValueError: context' in lines('C5966'),True)
compare('grid first', "NameError: name 'math' is not defined" in lines('C5965'),True)
compare('teacher delta',[i for i,(a,b) in enumerate(zip(lines('oldFit'),lines('C5960'),strict=True),1) if a!=b],[4,71])
compare('teacher math','math=math' in lines('C5960')[70],True)
compare('recovery','RESULT: PASS' in lines('C5961'),True)
compare('one new case', (D/'records/accept.post').exists(),False)
print('FIT STEP ZERO PASS')