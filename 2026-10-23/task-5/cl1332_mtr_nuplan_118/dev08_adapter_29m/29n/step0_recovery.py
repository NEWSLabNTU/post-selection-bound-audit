"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C7650": [
  "cl_mainline_coord_resume_20261226/takeover/RECOVERY_PC_PRIMARY_29N_r2.md",
  "a1e442faeb173709c03271498c959402cef184be2061e57e0845ea0d8f841709"
 ],
 "C7651": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECOVERY_PC_PRIMARY_29N_r2.txt",
  "01124a9729cec8600023bcb78bfa121727f6a9e81e735121eda0c2d60850c288"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_recovery.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    doc=pair('C7650','C7651')
    for i,line in enumerate(doc,1):log(i,line)
    me()
    log('RESULT: PASS')
