from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "4987": [
  "cl_mainline_coord_resume_20261226\\takeover\\scan_coord29k.py",
  "2a394adf6118559756775de3474185371d629110a317f2c06532cffae5da1d0b"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in []:pair(j)
raw=v[4987]
for ln in raw.splitlines():
 if ln.startswith('ops='):print(ln)
pin=raw.split('pins=',1)[1].split('\nv={}',1)[0]
for k,(f,_) in json.loads(pin).items():print(k,f)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
