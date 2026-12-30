"""28K. PC administrative records, no follow-through of links or filesystem discovery."""
from pathlib import Path
import hashlib,sys,json,html,re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C3770": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.md",
  "48bf9338a01895eaa76919d51a688041c62e47113d912d174bc5ee71090e13ed"
 ],
 "C3771": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_ONE_PASS_AND_SEPARATE_RECEIPTS_28K.txt",
  "ea3e3c3fe5ab5655b29f939c20b1d88bd60d96900e46bd08a0167f55235f800c"
 ],
 "C3700": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_TO_EXECUTION_28K.md",
  "68965e22036ef95dd59f14bcb2d71d5ada4c5a29821b99f2dde7792032fee433"
 ],
 "C3701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_TO_EXECUTION_28K.txt",
  "ea3f11576b1ba08cc3ba825a4c79c79fdac76dad94534a85896c306bcd11f446"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/supp_k.txt').open('x',encoding='utf-8') as out:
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

    def pair(d,c):
        r=read(c).splitlines()
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return read(d)

    new=pair('C3770','C3771')
    orig=pair('C3700','C3701')
    for i,s in enumerate(new.splitlines(),1):
        if s.startswith(chr(96)*3+'claims'):break
        if s.strip() and (i<=6 or re.search(r'第二项|^2[\.、． ]|MTR|噪声|其余|共同|其他.*原|[七各]岗|原分工|既有|范围|权限',s)):
            log(i,s[:700])
    self_check()
    log("Two pairs. Original checks and 28J P5 not repeated.")
print("28K supplement verified")
