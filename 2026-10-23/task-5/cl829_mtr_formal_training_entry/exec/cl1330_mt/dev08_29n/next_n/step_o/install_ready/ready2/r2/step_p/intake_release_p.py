from pathlib import Path
from hashlib import sha256
import sys, json
here=Path(__file__).resolve().parent
def eq(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want: raise SystemExit(1)
def sha(raw):return sha256(raw).hexdigest()
def read(i):
    name,pin=pins[str(i)]
    p=Path(name)
    eq('C%s file'%i,p.is_file(),True)
    b=p.read_bytes()
    eq('C%s SHA'%i,sha(b),pin)
    return b
def self_check():
    eq('script',sha(Path(__file__).read_bytes()),sys.argv[1])

pins={"560":["cl_mainline_coord_resume_20261226\\takeover\\MTR_CL131_A_RELEASE_29P.md","de0f4911799e67446ac6143d9c76421b49ca302d44b14e7ec6ae56d6fb00aa1e"],"561":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_CL131_A_RELEASE_29P.txt","625485d96521c56289be37b3c9da9803e1c02f33dc2dde5bc73bc55d710d0313"]}
self_check()
r=read(561).decode('utf-8-sig').splitlines()
eq('last',r[-1],'RESULT: PASS')
eq('fill',[x for x in r if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+pins['560'][1]])
doc=read(560).decode("utf-8-sig")
print(doc)
self_check()
print('STEP ZERO DOCUMENT PASS')
