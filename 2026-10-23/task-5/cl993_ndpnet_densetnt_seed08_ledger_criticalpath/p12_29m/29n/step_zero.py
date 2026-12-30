"""29N Dense. Ordinary software and control records only."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
T=D.parents[2]
pins=json.loads((D/'premises.json').read_bytes())
def compare(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want:
        raise ValueError(name)
def content(k):
    return (T/pins[k][0]).read_bytes()
def lines(k):
    return content(k).decode('utf-8-sig').splitlines()
for c,d in (('CR','CD'),('C5804','C5803'),('C5557','C5556'),('stop-receipt','STOP')):
    compare(c+' tail',lines(c)[-1],'RESULT: PASS')
    compare(c+' document',lines(c)[1],'draft sha256 after fill: '+pins[d][1])
for k,(file,h) in pins.items():
    compare(k,sha256(content(k)).hexdigest(),h)
compare('local declaration',lines('C5745')[24],'def start():')
compare('local call',lines('C5745')[50].strip(),'start()')
compare('refusal kept',lines('C5801')[39],'exit observed=1 expected=0')
compare('acceptance kept',lines('C5747')[129],'exit observed=0 expected=0')
compare('B reader', "real_stream(cfg,seed)" in lines('M16')[92], True)
compare('T1 close', "ledgers=close['ledgers']" in lines('pair24.py')[137], True)
compare('no prior work in this directory',any((D/i).exists() for i in ('REQUEST_DENSE_29N_01.sh','records/accept.post','records/finish_scan.post')),False)
print('29N STEP ZERO PASS')
