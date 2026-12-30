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
for c,d in (('XR','XD'), ('CR','C5806'), ('NR','C5862'), ('C5924','C5923')):
    compare(c+' tail',lines(c)[-1],'RESULT: PASS')
    compare(c+' document',lines(c)[1],'draft sha256 after fill: '+pins[d][1])
for k,(file,h) in pins.items():
    compare(k,sha256(content(k)).hexdigest(),h)
compare('admin status','ADMIN 12820 ten code and one close, twelve metadata only, no product opens' in lines('localadmin'),True)
compare('only local','禁止开启保护件' in content('XD').decode('utf-8-sig'), True)
compare('new work',(D/'records/accept.post').exists(),False)
print('JOINT STEP ZERO PASS')
