"""28K. PC administrative records, no follow-through of links or filesystem discovery."""
from pathlib import Path
import hashlib,sys,json,html,re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C3604": [
  "cl_mainline_coord_resume_20261226/takeover/records/issue_28k.json",
  "b5a5fa9224faef4abdaf686057e36e6feb562512d39886487dd89ddc7b3ee5a1"
 ],
 "C3620": [
  "cl_mainline_coord_resume_20261226/takeover/records/aux_nm28.json",
  "78d04120ad11a60ecb40e70fdb7dfb6822e6d26b01582fcae785ffd4e06416bb"
 ],
 "C3680": [
  "cl_mainline_coord_resume_20261226/takeover/records/checkpoint_28k.json",
  "7a0de96a5d31e645942852b3f84e1f847357d40b1b33c05834edce2e0c6a1bf6"
 ],
 "C3681": [
  "cl_mainline_coord_resume_20261226/takeover/records/later_dispatch_28k.json",
  "47e0a625d3f63b3ed95b2d8a92c7b1774b99a01b1e8e80e49ee7fb9274afd838"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/scope_supp_k.txt').open('x',encoding='utf-8') as out:
    def log(*a):print(*a,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def read(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b.decode('utf-8-sig')
    def self_check():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    self_check()

    def scope(v,key=''):
        if isinstance(v,dict):
            for k,z in v.items():
                if not re.search("thread|raw|private|log|sha|receipt|path|seal|held",k,re.I):scope(z,k)
        elif isinstance(v,list):
            for z in v:scope(z,key)
        elif isinstance(v,str) and len(v)<2000 and re.search('N10|零幅|N2 两|N1b|CL152|正幅',v,re.I) and not re.search(r'[\\/]|[a-f0-9]{32}|受限|留出|原日志|重复判定。请将',v,re.I):
            log(c,'NM premise text',v[:320])
    for c in pins:
        a=json.loads(read(c))
        log(c,'administrative fields only',list(a)[:18] if isinstance(a,dict) else type(a).__name__)
        scope(a)
    self_check()
    log('Receipt index only. No conversation source opened.')
print('28K continuation administrative records confirmed')
