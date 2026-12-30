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

pins={"501":["cl_mainline_coord_resume_20261226\\takeover\\MTR_NUPLAN_EXISTING_A_29P.md","bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0"],"502":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt","f5924e2157363952b2d8d7532379c6e13bb9c0bba1fb47d76f360145de7b0e8d"]}
self_check()
rec=read(502).decode("utf-8-sig").splitlines()
eq("last",rec[-1],"RESULT: PASS")
eq("fill",[x for x in rec if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+pins['501'][1]])
doc=read(501).decode("utf-8-sig")
for line in doc.splitlines():
    print(line)
self_check()
