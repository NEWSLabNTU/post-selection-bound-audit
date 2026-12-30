"""29N Dense. Ordinary software and control records only."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
T=D.parents[3]
pins=json.loads((D/'premises.json').read_bytes())
def compare(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want:
        raise ValueError(name)
def content(k):
    return (T/pins[k][0]).read_bytes()
def lines(k):
    return content(k).decode('utf-8-sig').splitlines()
for c,d in [('KR','KD'),('C6018','C6017')]:
    compare(c+' tail',lines(c)[-1],'RESULT: PASS')
    compare(c+' document',lines(c)[1],'draft sha256 after fill: '+pins[d][1])
for k,(file,h) in pins.items():
    compare(k,sha256(content(k)).hexdigest(),h)
compare('admin record', 'n observed 12820 expected 12820' in lines('C5917'),True)
compare('new origin work', (D/'records/source.post').exists(),False)
print('ORIGIN STEP ZERO PASS')
